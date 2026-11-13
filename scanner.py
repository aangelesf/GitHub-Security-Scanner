# os is used for working with file/folder paths and checking files/directories
import os

# sys is used to read command-line arguments passed to scanner.py
import sys

# imports vulnerability detection logic from vulnerabilities.py
from vulnerabilities import (
    remove_comments,
    check_gets,
    track_char_buffer,
    check_strcpy
)


def scan_file(file_path, display_path):
    # Keeps track of whether we are inside a /* */ block comment
    in_block_comment = False

    # Keeps track of whether any vulnerability was found in this file
    vulnerability_found = False

    # Stores known char buffer sizes
    # Example: {"buffer": 10}
    buffer_sizes = {}

    with open(file_path, "r") as file:
        for line_number, line in enumerate(file, start=1):

            # Remove comments before checking for vulnerabilities
            clean_line, in_block_comment = remove_comments(
                line,
                in_block_comment
            )

            # Track char array declarations such as:
            # char buffer[10];
            track_char_buffer(clean_line, buffer_sizes)

            # Check for unsafe gets() usage
            gets_result = check_gets(clean_line, line_number)

            if gets_result:
                vulnerability_found = True

                print(f"WARNING: {gets_result['type']}")
                print(f"File: {display_path}")
                print(f"Line: {gets_result['line']}")
                print(f"Code: {gets_result['code']}")
                print(f"Reason: {gets_result['reason']}")

            # Check for possible strcpy() buffer overflow
            strcpy_result = check_strcpy(
                clean_line,
                line_number,
                buffer_sizes
            )

            if strcpy_result:
                vulnerability_found = True

                print(f"WARNING: {strcpy_result['type']}")
                print(f"File: {display_path}")
                print(f"Line: {strcpy_result['line']}")
                print(f"Code: {strcpy_result['code']}")
                print(f"Reason: {strcpy_result['reason']}")

    # Only print this after all vulnerability checks are complete
    return vulnerability_found


path = sys.argv[1]

if not os.path.exists(path):
    print("ERROR: File or folder not found.")

elif os.path.isfile(path):
    if path.endswith(".c"):
        display_path = path.replace("\\", "/")

        if not scan_file(path, display_path):
            print("No vulnerabilities detected.")
    else:
        print("ERROR: Unsupported file type")

elif os.path.isdir(path):
    supported_files_found = False
    vulnerability_found = False

    for root, dirs, files in os.walk(path):
        dirs.sort()
        files.sort()

        for filename in files:
            if filename.endswith(".c"):
                supported_files_found = True

                file_path = os.path.join(root, filename)
                display_path = os.path.relpath(file_path, path).replace("\\", "/")

                if scan_file(file_path, display_path):
                    vulnerability_found = True

    if not supported_files_found:
        print("ERROR: No supported source files found.")

    elif not vulnerability_found:
        print("No vulnerabilities detected.")