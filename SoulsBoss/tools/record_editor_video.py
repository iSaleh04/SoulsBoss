import argparse
import ctypes
import subprocess
import sys
import time
from ctypes import wintypes
from pathlib import Path

SW_MINIMIZE = 6
SW_RESTORE = 9
SWP_NOMOVE = 0x0002
SWP_NOSIZE = 0x0001
SWP_SHOWWINDOW = 0x0040


def setup_user32():
    user32 = ctypes.windll.user32
    try:
        user32.SetProcessDPIAware()
    except Exception:
        pass
    user32.SetWindowPos.restype = wintypes.BOOL
    user32.SetWindowPos.argtypes = [
        wintypes.HWND, wintypes.HWND,
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        wintypes.UINT,
    ]
    return user32


def enum_windows():
    user32 = setup_user32()
    rows = []

    @ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
    def enum_proc(hwnd, lparam):
        if user32.IsWindowVisible(hwnd):
            length = user32.GetWindowTextLengthW(hwnd)
            if length:
                buf = ctypes.create_unicode_buffer(length + 1)
                user32.GetWindowTextW(hwnd, buf, length + 1)
                rows.append((hwnd, buf.value))
        return True

    user32.EnumWindows(enum_proc, 0)
    return rows


def find_window(query, substring=False):
    matches = []
    for hwnd, title in enum_windows():
        if (substring and query in title) or (not substring and title == query):
            matches.append((hwnd, title))
    return matches[0] if matches else (None, None)


def minimize_matching(patterns, exclude_hwnd):
    user32 = setup_user32()
    minimized = []
    for hwnd, title in enum_windows():
        if hwnd == exclude_hwnd:
            continue
        if any(pattern in title for pattern in patterns):
            user32.ShowWindow(hwnd, SW_MINIMIZE)
            minimized.append(hwnd)
    return minimized


def restore_windows(handles):
    user32 = setup_user32()
    for hwnd in handles:
        user32.ShowWindow(hwnd, SW_RESTORE)


def focus_window(hwnd):
    user32 = setup_user32()
    kernel32 = ctypes.windll.kernel32

    user32.ShowWindow(hwnd, SW_RESTORE)
    user32.BringWindowToTop(hwnd)
    user32.SetWindowPos(hwnd, wintypes.HWND(-1), 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_SHOWWINDOW)

    foreground = user32.GetForegroundWindow()
    current_thread = kernel32.GetCurrentThreadId()
    foreground_thread = user32.GetWindowThreadProcessId(foreground, None)
    target_thread = user32.GetWindowThreadProcessId(hwnd, None)
    user32.AttachThreadInput(current_thread, foreground_thread, True)
    user32.AttachThreadInput(current_thread, target_thread, True)
    user32.SetForegroundWindow(hwnd)
    user32.SetActiveWindow(hwnd)
    user32.AttachThreadInput(current_thread, target_thread, False)
    user32.AttachThreadInput(current_thread, foreground_thread, False)
    time.sleep(1.0)


def clear_topmost(hwnd):
    setup_user32().SetWindowPos(hwnd, wintypes.HWND(-2), 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_SHOWWINDOW)


def window_rect(hwnd):
    rect = wintypes.RECT()
    if not setup_user32().GetWindowRect(hwnd, ctypes.byref(rect)):
        raise RuntimeError("GetWindowRect failed")
    return rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output")
    parser.add_argument("--duration", type=float, default=10.0)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--title", default="SoulsBoss - Unreal Editor")
    parser.add_argument("--substring", action="store_true")
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--minimize", action="append", default=None)
    parser.add_argument("--no-minimize", action="store_true")
    args = parser.parse_args()

    output = Path(args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    hwnd, exact_title = find_window(args.title, substring=args.substring)
    if hwnd is None:
        raise SystemExit(f"window not found: {args.title}")

    patterns = args.minimize
    if patterns is None:
        patterns = [" - Devin - ", "Message Log", "Content Browser"]
    minimized = [] if args.no_minimize else minimize_matching(patterns, hwnd)

    try:
        focus_window(hwnd)
        left, top, width, height = window_rect(hwnd)
        cmd = [
            args.ffmpeg,
            "-hide_banner",
            "-y",
            "-f", "gdigrab",
            "-framerate", str(args.fps),
            "-offset_x", str(left),
            "-offset_y", str(top),
            "-video_size", f"{width}x{height}",
            "-i", "desktop",
            "-t", str(args.duration),
            "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2",
            "-c:v", "libx264",
            "-preset", "veryfast",
            "-crf", "20",
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
            str(output),
        ]
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    finally:
        clear_topmost(hwnd)
        restore_windows(minimized)

    if proc.returncode != 0:
        sys.stdout.write(proc.stdout)
        raise SystemExit(proc.returncode)
    if not output.exists() or output.stat().st_size == 0:
        sys.stdout.write(proc.stdout)
        raise SystemExit("recording produced an empty file")
    print(str(output))


if __name__ == "__main__":
    main()
