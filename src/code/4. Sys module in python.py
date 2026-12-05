import sys
print(sys.argv)

example_argv = ["greet.py", "Alice", "30"]
print(example_argv[0])  # Script name: greet.py
print(example_argv[1])  # First user argument: Alice
print(example_argv[2])  # Second user argument: 30

try:
    sys.exit(0)
except SystemExit as error:
    print(f"Caught SystemExit with status: {error.code}")

print(sys.version)  # Prints the Python version number
print(sys.platform)  # Prints the platform on which Python is running
print(sys.path)  # Prints the list of strings that specifies the search path for modules
sys.stdout.write("This is a test message to standard output.\n")
sys.stderr.write("This is a test message to standard error.\n")