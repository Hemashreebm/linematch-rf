"""Run Python tests, build evidence and save the actual command output."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
commands = (["--version"], ["-m", "unittest", "discover", "-s", "tests", "-v"],
            ["-m", "scripts.demo"])
lines = []
status = 0
for command in commands:
    result = subprocess.run([sys.executable, *command], cwd=ROOT, text=True, encoding="utf8",
                            errors="replace", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    lines.extend(["$ python "+" ".join(command), result.stdout.strip(), f"exit={result.returncode}"])
    if result.returncode:
        status = result.returncode
        break
record = "\n".join(lines)+"\n"
(ROOT/"logs").mkdir(exist_ok=True)
(ROOT/"logs/verification.txt").write_text(record, encoding="utf8")
print(record)
sys.exit(status)
