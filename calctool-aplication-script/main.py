import os
import subprocess

env = os.environ.copy()
env["PATH"] = "/opt/homebrew/bin:/usr/local/bin:" + os.path.expanduser("~/.local/bin:") + env.get("PATH", "")

subprocess.run(
    [
        "/Applications/Ghostty.app/Contents/MacOS/ghostty",
        "--quit-after-last-window-closed=true",
        "-e", "/bin/zsh", "-lc", "exec calctool"
    ],
    env=env
)

os._exit(0)
