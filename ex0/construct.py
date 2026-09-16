from sys import base_prefix, prefix, executable
from os.path import basename
from site import getsitepackages


def is_in_global_env() -> bool:
    if prefix == base_prefix:
        return True
    return False


def jack_in() -> None:
    if is_in_global_env():
        print("\nMATRIX STATUS: You're still plugged in")
        print(f"\nCurrent Python: {executable}")
        print("Virtual Environment: None detected")
        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.\n")
        print("To enter the construct, run:\n"
                "python -m venv matrix_env\n"
                "source matrix_env/bin/activate # On Unix\n"
                r"matrix_env\Scripts\activate # On Windows")
        print("\nThen run this program again.")
    else:
        print("\nMATRIX STATUS: Welcome to the construct")
        print(f"\nCurrent Python: {executable}\n"
               f"Virtual Environment: {basename(prefix)}\n"
               f"Environment Path: {prefix}\n")
        print("\nSUCCESS: You're in an isolated environment!\n"
               "Safe to install packages without affecting\n"
               "the global system.\n")
        print("\nPackage installation path: ",end="")
        try:
            print(f"{getsitepackages()[0]}")
        except IndexError:
            print("unavailable")

if __name__ == "__main__":
    jack_in()
