# os is used for working with file/folder paths and checking files/directories
import os

# sys is used to read command-line arguments passed to scanner.py
import sys

from vulnerabilities import remove_comments, check_gets


def scan_file(file_path):
    # Keeps track of whether we are inside a /* */ block comment
    in_block_comment = False

    # Keeps track of whether any vulnerability was found in this file
    vulnerability_found = False

    print(f"Scanning file: {file_path}")

    with open(file_path, "r") as file:
        for line_number, line in enumerate(file, start=1):

            # Remove comments before checking for vulnerabilities
            clean_line, in_block_comment = remove_comments(
                line,
                in_block_comment
            )

            # Check for unsafe gets() usage
            result = check_gets(clean_line, line_number)

            if result:
                vulnerability_found = True

                print(f"WARNING: {result['type']}")
                print(f"Line: {result['line']}")
                print(f"Code: {result['code']}")
                print(f"Reason: {result['reason']}")

    # If the entire file was scanned and nothing was found
    if not vulnerability_found:
        print("No vulnerabilities detected.")

path = sys.argv[1]

if not os.path.exists(path):
    print("ERROR: File or folder not found.")

elif os.path.isfile(path):
    if path.endswith(".c"):
        scan_file(path)
    else:
        print("ERROR: Unsupported file type")

elif os.path.isdir(path):
    files = os.listdir(path)

    if len(files) == 0:
        print("ERROR: No supported source files found.")
    else:
        for filename in files:
            file_path = os.path.join(path, filename)

            if os.path.isfile(file_path) and file_path.endswith(".c"):
                scan_file(file_path)