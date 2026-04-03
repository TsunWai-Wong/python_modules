import sys
import os
import site


def construct() -> None:
    try:
        print("\nMATRIX STATUS: You're still plugged in")
        print(f"\nCurrent Python: {sys.executable}")
        in_virtual_env = (sys.prefix != sys.base_prefix or
                          hasattr(sys, 'real_prefix'))

        if not in_virtual_env:
            print("Virtual Environment: None detected")
            print("""
WARNING: You're in the global environment!
The machines can see everything you install.

To enter the construct, run:
python -m venv matrix_env
source matrix_env/bin/activate  # On Unix
matrix_env
Scripts
activate   # On Windows

Then run this program again.
""")
        else:
            venv_path = os.environ.get("VIRTUAL_ENV")
            if venv_path:
                venv_name = os.path.basename(venv_path)
            site_packages = site.getsitepackages()[0]

            print(f"Virtual Environment: {venv_name}")
            print(f"Environment Path: {venv_path}")
            print(f"""
SUCCESS: You're in an isolated environment!
Safe to install packages without affecting the global system.

Package installation path:
{site_packages}
""")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    construct()
