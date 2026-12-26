import os
import subprocess

env = os.environ.copy()
env["PATH"] = "/opt/homebrew/bin:/usr/local/bin:" + os.path.expanduser("~/.local/bin:") + env.get("PATH", "")

# Start Ghostty en wacht totdat Ghostty wordt gesloten (Cmd+Q of kruisje)
subprocess.run(
    [
        "/Applications/Ghostty.app/Contents/MacOS/ghostty",
        "--quit-after-last-window-closed=true",
        "-e", "/bin/zsh", "-lc", "exec calctool"
    ],
    env=env
)

# Forceer het direct afsluiten van deze Platypus-app zodra Ghostty stopt
os._exit(0)
