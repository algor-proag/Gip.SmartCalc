import subprocess
import sys

# Test the multiplication operation
input_data = "5\n3\n*\n10*20=\n"

try:
    process = subprocess.Popen(
        [sys.executable, "main.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    stdout, stderr = process.communicate(input=input_data, timeout=5)
    
    print("=== Output ===")
    print(stdout)
    if stderr:
        print("\n=== Errors ===")
        print(stderr)
    print("\n=== Return Code ===")
    print(process.returncode)
except Exception as e:
    print(f"Error running test: {e}")
