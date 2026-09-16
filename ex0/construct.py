from sys import base_prefix, prefix
import os
import site

if base_prefix == prefix:
    print("MATRIX STATUS: You're still plugged in")
    print(f"Current Python: {base_prefix}")
    print("Virtual Environment: None detected")
    print("\nWARNING: You're in the global environment!")
    print("The machines can see everything you install.\n")
    print("To enter the construct, run:\n"
            "python -m venv matrix_env\n"
            "source matrix_env/bin/activate # On Unix\n"
            "matrix_env\Scripts\activate # On Windows\n")
