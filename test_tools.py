from agent import (
    list_files,
    read_file,
    write_file,
    run_command,
    WORKSPACE,
)

print("Workspace:", WORKSPACE)

# Test 1: List files
print("\n--- TEST 1: LIST FILES ---")
print(list_files())

# Test 2: Write a file
print("\n--- TEST 2: WRITE FILE ---")
print(write_file("hello.py", 'print("Hello from the agent!")'))

# Test 3: Read a file
print("\n--- TEST 3: READ FILE ---")
print(read_file("hello.py"))

# Test 4: Execute a command
print("\n--- TEST 4: RUN COMMAND ---")
print(run_command("python3 hello.py"))

# Test 5: Security restrictions
print("\n--- TEST 5: SECURITY ---")
try:
    read_file("../.env")
    print("FAILED: Unauthorized access allowed")
except ValueError as error:
    print("PASSED:", error)