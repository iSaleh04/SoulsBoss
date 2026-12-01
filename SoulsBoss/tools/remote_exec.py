# -*- coding: utf-8 -*-
"""
Send Python commands to the running Unreal Editor through the
PythonScriptPlugin remote-execution channel (UDP discovery + TCP commands).

Requires the editor running SoulsBoss with bRemoteExecution=True.

Usage:
    python tools/remote_exec.py "<python statement or file>"
    python tools/remote_exec.py --file tools/ue/script.py
    python tools/remote_exec.py --eval "import unreal; print(unreal.Paths.project_dir())"
"""

import argparse
import os
import sys
import time

UE_PYTHON_DIR = os.path.join(
    r"C:\Program Files\Epic Games\UE_5.8\Engine",
    "Plugins", "Experimental", "PythonScriptPlugin", "Content", "Python",
)


def _load_remote_execution():
    if UE_PYTHON_DIR not in sys.path:
        sys.path.insert(0, UE_PYTHON_DIR)
    import remote_execution  # noqa: E402
    return remote_execution


def connect(timeout=30.0):
    re = _load_remote_execution()
    config = re.RemoteExecutionConfig()
    session = re.RemoteExecution(config)
    session.start()
    deadline = time.time() + timeout
    node_id = None
    while time.time() < deadline:
        nodes = session.remote_nodes
        if nodes:
            node_id = nodes[0]["node_id"] if isinstance(nodes[0], dict) else nodes[0].data["node_id"]
            break
        time.sleep(0.5)
    if node_id is None:
        session.stop()
        raise RuntimeError("No Unreal Editor Python node discovered (is SoulsBoss running with bRemoteExecution=True?)")
    session.open_command_connection(node_id)
    return session


def run(session, command, exec_mode=None, raise_on_failure=True):
    re = _load_remote_execution()
    mode = exec_mode or re.MODE_EXEC_FILE
    return session.run_command(command, unattended=True, exec_mode=mode, raise_on_failure=raise_on_failure)


def main():
    parser = argparse.ArgumentParser(description="Run Python inside the running Unreal Editor.")
    parser.add_argument("command", nargs="?", help="Python statement/file to execute remotely")
    parser.add_argument("--file", help="Local .py file to send")
    parser.add_argument("--args", nargs=argparse.REMAINDER, help="Arguments appended to the file command")
    parser.add_argument("--eval", dest="eval_stmt", help="Evaluate a single statement and print result")
    parser.add_argument("--exec-mode", choices=["file", "statement", "eval"], default="file")
    parser.add_argument("--timeout", type=float, default=30.0)
    ns = parser.parse_args()

    session = connect(ns.timeout)
    try:
        re = _load_remote_execution()
        if ns.eval_stmt:
            result = run(session, ns.eval_stmt, exec_mode=re.MODE_EVAL_STATEMENT)
        elif ns.file:
            abspath = os.path.abspath(ns.file)
            if ns.args:
                print("warning: --args is ignored in path mode", file=sys.stderr)
            result = run(session, abspath, exec_mode=re.MODE_EXEC_FILE)
        elif ns.command:
            result = run(session, ns.command, exec_mode=re.MODE_EXEC_FILE)
        else:
            parser.error("provide a command, --file, or --eval")
        out = result.get("result", "")
        if out and out != "None":
            print(out)
        for entry in result.get("output", []) or []:
            text = entry.get("output", "") if isinstance(entry, dict) else str(entry)
            if text:
                print(text, end="")
        if not result.get("success", True):
            print("REMOTE COMMAND FAILED", file=sys.stderr)
            sys.exit(2)
    finally:
        session.stop()


if __name__ == "__main__":
    main()
