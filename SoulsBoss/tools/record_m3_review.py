# Record the M3 combat review from live PIE.
import os, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pyautogui
import remote_exec
import record_editor_video as rv
from m2_light_shot import start, send

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'reviews' / 'M3' / 'm3_combat_review.mp4'
OUT.parent.mkdir(parents=True, exist_ok=True)

DRIVER = r'''
import unreal
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
p=unreal.GameplayStatics.get_player_character(w,0)
state={'remaining':0.75,'handle':None}
def tick(dt):
    state['remaining']-=dt
    if state['remaining']>0 and p:
        p.add_movement_input(unreal.Vector(0.83205,0.5547,0.0),1.0)
    elif state['handle']:
        unreal.unregister_ticker_callback(state['handle'])
        state['handle']=None
state['handle']=unreal.register_ticker_callback(tick)
print('drive started')
'''

def damage(session, amount):
    code="""import unreal
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
p=unreal.GameplayStatics.get_player_character(w,0)
pc=unreal.GameplayStatics.get_player_controller(w,0)
unreal.GameplayStatics.apply_damage(p,%f,pc,p,unreal.DamageType.static_class())
print('damaged')
""" % amount
    print(send(session, code))

def main():
    pyautogui.FAILSAFE=False
    session=remote_exec.connect(30)
    proc=None
    try:
        start(session)
        time.sleep(2.0)
        send(session,"""import unreal
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
unreal.SystemLibrary.execute_console_command(w,'sg.TextureQuality 1')
unreal.SystemLibrary.execute_console_command(w,'r.Streaming.MipBias 1')
""")
        time.sleep(4.0)
        hwnd,_=rv.find_window('SoulsBoss Preview',substring=True)
        if not hwnd: raise SystemExit('PIE window not found')
        minimized=rv.minimize_matching([' - Devin - ','Message Log','Content Browser','Discord'], hwnd)
        rv.focus_window(hwnd)
        left,top,width,height=rv.window_rect(hwnd)
        cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','gdigrab','-framerate','30',
             '-offset_x',str(left),'-offset_y',str(top),'-video_size',f'{width}x{height}','-i','desktop',
             '-t','18','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT)]
        proc=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        time.sleep(1.0)
        rv.minimize_matching(['Discord'], hwnd)
        cx,cy=left+width//2,top+height//2
        pyautogui.moveTo(cx,cy)
        print('lock-on')
        pyautogui.press('tab')
        time.sleep(.4)
        print('move to dummy')
        print(send(session,DRIVER))
        time.sleep(1.05)
        print('buffered attack chain')
        pyautogui.click(); time.sleep(1.08)
        pyautogui.click(); time.sleep(.98)
        pyautogui.click(); time.sleep(2.05)
        print('dash')
        pyautogui.press('space'); time.sleep(1.0)
        print('hit reaction')
        damage(session,25.0); time.sleep(1.0)
        print('heal')
        pyautogui.press('r'); time.sleep(1.5)
        print('death')
        damage(session,200.0); time.sleep(2.6)
        if proc: proc.wait(timeout=8)
        print('video',OUT)
        try: rv.restore_windows(minimized)
        except Exception: pass
    finally:
        try: send(session,"import unreal; unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_request_end_play()")
        except Exception: pass
        session.stop()
        if proc and proc.poll() is None: proc.kill()

if __name__=='__main__':
    main()
