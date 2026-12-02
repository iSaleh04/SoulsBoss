# -*- coding: utf-8 -*-
"""Record M1 character animation review videos live from PIE using ffmpeg window capture."""
import os, sys, time, subprocess, json, threading, ctypes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import remote_exec
from m1_animation_config import CHARS

ROOT = r"C:\Users\lolsa\myGame\new-project\SoulsBoss"
OUTDIR = os.path.join(ROOT, "reviews", "M1")
RECORDER = os.path.join(ROOT, "tools", "record_editor_video.py")
PYEXE = r"C:\Users\lolsa\AppData\Local\Programs\Python\Python314\python.exe"
START_PAD = 1.0
END_PAD = 0.6


def keep_awake(stop_event):
    # F15 is a harmless synthetic key used only to reset the Windows idle timer while unlocked.
    while not stop_event.is_set():
        try:
            ctypes.windll.user32.keybd_event(0x7E, 0, 0, 0)
            ctypes.windll.user32.keybd_event(0x7E, 0, 2, 0)
        except Exception:
            pass
        stop_event.wait(20.0)


def send(session, code):
    return remote_exec.run(session, code, raise_on_failure=True)


def create_scene(session):
    probe = send(session, "import unreal; print('pie' if unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world() else 'editor')")
    text = "".join((x.get("output", "") if isinstance(x, dict) else str(x)) for x in (probe.get("output") or []))
    if "pie" in text:
        print("PIE already active; reusing existing review scene", flush=True)
        return
    mesh = CHARS["Greystone"]["mesh"]
    code = '''import unreal, time
# Clean prior temporary review actors if present.
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
for a in list(unreal.EditorLevelLibrary.get_all_level_actors()):
    if a.get_actor_label().startswith('M1Review'):
        unreal.EditorLevelLibrary.destroy_actor(a)
mesh=unreal.load_asset(%s)
base=unreal.Vector(-200,300,92)
actor=unreal.EditorLevelLibrary.spawn_actor_from_object(mesh,base,unreal.Rotator(pitch=0,yaw=0,roll=0),transient=True)
actor.set_actor_label('M1ReviewCharacter')
cam=unreal.EditorLevelLibrary.spawn_actor_from_class(unreal.CameraActor,unreal.Vector(base.x-470,base.y-50,base.z+135),unreal.Rotator(pitch=-7,yaw=6,roll=0),transient=True)
cam.set_actor_label('M1ReviewCamera')
print('review scene spawned')''' % json.dumps(mesh)
    send(session, code)


def start_pie(session):
    code = '''import unreal
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
if not unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world():
    les.editor_request_begin_play()
print('begin play requested')'''
    send(session, code)
    deadline = time.time() + 30
    while time.time() < deadline:
        r = send(session, "import unreal; print('yes' if unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world() else 'no')")
        text = "".join((x.get("output", "") if isinstance(x, dict) else str(x)) for x in (r.get("output") or []))
        if "yes" in text:
            return
        time.sleep(0.5)
    raise TimeoutError("PIE did not start")


def prepare_pie(session):
    code = '''import unreal
sub=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
w=sub.get_game_world()
pc=unreal.GameplayStatics.get_player_controller(w,0)
pawn=unreal.GameplayStatics.get_player_pawn(w,0)
try:
    pawn.set_actor_hidden_in_game(True)
    pawn.set_actor_enable_collision(False)
except Exception: pass
cam=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.CameraActor)[0]
pc.set_view_target_with_blend(cam,0.0,unreal.ViewTargetBlendFunction.VT_BLEND_LINEAR,0.0,False)
print('pie ready')'''
    send(session, code)


def set_character(session, mesh_path):
    code = '''import unreal
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
a=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.SkeletalMeshActor)[0]
a.set_actor_location(unreal.Vector(-200,300,92),False,False)
a.set_actor_rotation(unreal.Rotator(pitch=0,yaw=0,roll=0),False)
comp=a.get_components_by_class(unreal.SkeletalMeshComponent)[0]
comp.set_skeletal_mesh_asset(unreal.load_asset(%s))
print('character set')''' % json.dumps(mesh_path)
    send(session, code)


def play_clip(session, anim_path):
    code = '''import unreal
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
a=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.SkeletalMeshActor)[0]
comp=a.get_components_by_class(unreal.SkeletalMeshComponent)[0]
anim=unreal.load_asset(%s)
if not anim: raise RuntimeError('missing animation')
comp.set_animation_mode(unreal.AnimationMode.ANIMATION_SINGLE_NODE)
comp.play_animation(anim,False)
comp.set_play_rate(1.0)
print('playing')''' % json.dumps(anim_path)
    send(session, code)


def clip_lengths(cfg):
    return [max(0.2, end-start) for label, rel, start, end in cfg["clips"]]


def record_character(session, name, cfg):
    lengths = clip_lengths(cfg)
    total = START_PAD + sum(lengths) + END_PAD
    mp4 = os.path.join(OUTDIR, name.lower() + "_animations.mp4")
    cmd = [PYEXE, RECORDER, mp4, "--duration", "%.2f" % total, "--fps", "30", "--title", "SoulsBoss Preview", "--substring"]
    print("[%s] recording %.1fs" % (name, total), flush=True)
    set_character(session, cfg["mesh"])
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    time.sleep(START_PAD)
    notes=[]; t=START_PAD
    for (label, rel, start, end), dur in zip(cfg["clips"], lengths):
        print("[%s] %s" % (name, label), flush=True)
        play_clip(session, cfg["base"] + rel)
        notes.append((label,t,t+dur,rel))
        time.sleep(dur)
        t += dur
    rc = proc.wait(timeout=15)
    out = proc.stdout.read() if proc.stdout else ""
    if rc != 0:
        raise RuntimeError("recorder failed: " + out[-1000:])
    print("[%s] wrote %s" % (name, mp4), flush=True)
    return notes,t


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    stop_awake = threading.Event()
    awake_thread = threading.Thread(target=keep_awake, args=(stop_awake,), daemon=True)
    awake_thread.start()
    session = remote_exec.connect(60)
    all_notes=[]
    try:
        create_scene(session)
        start_pie(session)
        prepare_pie(session)
        for name,cfg in CHARS.items():
            all_notes.append((name,)+record_character(session,name,cfg))
    finally:
        stop_awake.set()
        session.stop()
    lines=["M1 animation review videos","","Recorded live from PIE at 30 fps using original unmodified Paragon animation assets.","Each video starts with about 1 second of setup padding.",""]
    for name,notes,total in all_notes:
        lines.append(name)
        for label,a,b,rel in notes:
            lines.append("  %05.1f-%05.1f  %-24s  %s" % (a,b,label,rel))
        lines.append("")
    with open(os.path.join(OUTDIR,"README.txt"),"w",encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("done", flush=True)

if __name__ == "__main__":
    main()
