import subprocess
import sys


def test_cli_output():
    cmd = [sys.executable, "-m", "qweshare", "CLI", "-t", "team"]
    out = subprocess.check_output(cmd, text=True).strip()
    assert out == "Shared 'CLI' to team"