"""Day 2: check the tools used for beginner software development."""

import platform
import shutil
import sys

print("CAPGEMINI SPARKATHON - DEVELOPMENT ENVIRONMENT")
print("-----------------------------------------------")
print("Python version:", sys.version.split()[0])
print("Python executable:", sys.executable)
print("Operating system:", platform.platform())

git = shutil.which("git")
print("Git:", git if git else "Not found on PATH")

code = shutil.which("code")
print("VS Code command:", code if code else "Not found on PATH (the editor may still be installed)")

print("\nThis script checks availability only; it does not install or configure tools.")
