import os
import subprocess
import sys


def main() -> int:
    requirements = os.path.join(os.path.dirname(os.path.abspath(__file__)), "requirements.txt")
    print(f"Installing dependencies from {requirements}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "-r", requirements])
        print("\nInstallation completed successfully.")
        return 0
    except subprocess.CalledProcessError as exc:
        print(f"\nInstallation failed with exit code {exc.returncode}.")
        return exc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
