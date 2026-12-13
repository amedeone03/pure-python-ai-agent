from agent import execute_tool

print("\n--- TEST 1: LIST FILES ---")
print(execute_tool("list_files", '{}'))

print("\n--- TEST 2: READ FILE ---")
print(execute_tool(
    "read_file",
    '{"path": "hello.py"}'
))

print("\n--- TEST 3: UNKNOWN TOOL ---")
print(execute_tool("unknown_tool", '{}'))

print("\n--- TEST 4: MISSING FILE ---")
print(execute_tool(
    "read_file",
    '{"path": "missing.py"}'
))

print("\n--- TEST 5: INVALID JSON ---")
print(execute_tool("read_file", "invalid json"))

print("\n--- TEST 6: UNAUTHORIZED PATH ---")
print(execute_tool(
    "read_file",
    '{"path": "../.env"}'
))

print("\n--- TEST 7: MISSING ARGUMENT ---")
print(execute_tool("read_file", '{}'))