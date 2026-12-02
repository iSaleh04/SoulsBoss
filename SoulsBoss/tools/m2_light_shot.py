# -*- coding: utf-8 -*-
"""Capture lighting stills from live PIE in L_M2_BeautySlice at several player view yaws.

Usage: python tools/m2_light_shot.py <out_prefix> [--yaws 45,135,225,315] [--settle 8]
Writes <out_prefix>_<i>.jpg per yaw and <out_prefix>_sheet.jpg (2x2 tile).
Camera rig and animation are untouched; only the controller yaw is set, as a mouse would.
"""
import argparse, os, subprocess, sys, time, threading, ctypes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import remote_exec
import record_editor_video as rv
import mcp_call

MAP = '/Game/SoulsBoss/Maps/L_M2_BeautySlice'


def send(session, code):
    r = remote_exec.run(session, code, raise_on_failure=True)
    return "".join((x.get("output", "") if isinstance(x, dict) else str(x)) for x in (r.get("output") or []))


def pie_running(session):
    return 'yes' in send(session, "import unreal; print('yes' if unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world() else 'no')")


def start(session):
    if pie_running(session):
        send(session, "import unreal; unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_request_end_play()")
        time.sleep(3)
    send(session, """import unreal
les=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
if not w.get_path_name().startswith('%s.'):
    les.load_level('%s')
""" % (MAP, MAP))
    # Floating window so the capture shows the game view only; play mode is not reachable from Python.
    res = mcp_call.Client().tool('call_tool', {'toolset_name': 'EditorToolset.EditorAppToolset', 'tool_name': 'StartPIE',
                                                'arguments': {'options': {'playMode': 'PlayMode_InEditorFloating'}}})
    if res and res.get('isError'):
        raise RuntimeError(res)
    deadline = time.time() + 40
    while time.time() < deadline:
        if pie_running(session):
            return
        time.sleep(0.5)
    raise TimeoutError('PIE did not start')


def set_yaw(session, yaw, pitch):
    send(session, """import unreal
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
pc=unreal.GameplayStatics.get_player_controller(w,0)
pc.set_control_rotation(unreal.Rotator(pitch=%f,yaw=%f,roll=0.0))
""" % (pitch, yaw))


def grab(path):
    hwnd, _ = rv.find_window('SoulsBoss Preview', substring=True)
    if hwnd is None:
        raise SystemExit('PIE window not found')
    rv.focus_window(hwnd)
    left, top, width, height = rv.window_rect(hwnd)
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'gdigrab', '-offset_x', str(left), '-offset_y', str(top),
           '-video_size', f'{width}x{height}', '-i', 'desktop', '-frames:v', '1', '-q:v', '3', path]
    subprocess.run(cmd, check=True)
    rv.clear_topmost(hwnd)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('prefix')
    ap.add_argument('--yaws', default='45,135,225,315')
    ap.add_argument('--pitch', type=float, default=-10.0)
    ap.add_argument('--settle', type=float, default=8.0)
    ap.add_argument('--keep', action='store_true', help='leave PIE running')
    a = ap.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(a.prefix)), exist_ok=True)
    session = remote_exec.connect(30)
    shots = []
    try:
        start(session)
        time.sleep(a.settle)
        for i, y in enumerate(float(v) for v in a.yaws.split(',')):
            set_yaw(session, y, a.pitch)
            time.sleep(2.5)
            p = os.path.abspath(f'{a.prefix}_{i}.jpg')
            grab(p)
            shots.append(p)
            print('shot', p)
        if not a.keep:
            send(session, "import unreal; unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_request_end_play()")
    finally:
        session.stop()
    if len(shots) == 4:
        sheet = os.path.abspath(a.prefix + '_sheet.jpg')
        inputs = sum((['-i', s] for s in shots), [])
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y'] + inputs + ['-filter_complex',
                        '[0]scale=800:-2[a];[1]scale=800:-2[b];[2]scale=800:-2[c];[3]scale=800:-2[d];[a][b]hstack[t];[c][d]hstack[u];[t][u]vstack',
                        '-q:v', '3', sheet], check=True)
        print('sheet', sheet)


if __name__ == '__main__':
    main()
