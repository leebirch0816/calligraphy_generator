import os
import sys
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV = Path.home() / "calligraphy_generator_venv"
PY = VENV / "Scripts" / "python.exe"
STREAMLIT = VENV / "Scripts" / "streamlit.exe"

def run(cmd):
    print("\n> " + " ".join(str(x) for x in cmd))
    subprocess.check_call([str(x) for x in cmd], cwd=ROOT)

def main():
    print("Calligraphy Generator v1")
    print("Project:", ROOT)
    if not VENV.exists():
        print("[1/3] Creating virtual environment:", VENV)
        subprocess.check_call([sys.executable, "-m", "venv", str(VENV)])
    else:
        print("[1/3] Virtual environment already exists:", VENV)

    print("[2/3] Installing packages")
    run([PY, "-m", "pip", "install", "--upgrade", "pip"])
    run([PY, "-m", "pip", "install", "-r", ROOT / "requirements.txt"])

    print("[3/3] Starting app")
    run([STREAMLIT, "run", ROOT / "app.py"])

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("\nERROR:", repr(e))
        print("Please screenshot this window and send it back.")
        input("Press Enter to close...")
