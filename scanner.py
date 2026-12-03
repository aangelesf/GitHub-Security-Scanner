# os is used for working with file/folder paths and checking files/directories
import os

# sys is used to read command-line arguments passed to scanner.py
import sys

# imports vulnerability detection logic from vulnerabilities.py
from vulnerabilities import (
    remove_comments,
    check_gets,
    track_char_buffer,
    check_strcpy,
    check_scanf,
    track_char_buffer_length,
    check_strcat,
    track_user_controlled_input,
    check_printf_format_string,
    check_system_command,
    is_function_definition
)


def scan_file(file_path, display_path):
    # Keeps track of whether we are inside a /* */ block comment
    in_block_comment = False

    # Keeps track of whether any vulnerability was found in this file
    vulnerability_found = 0

    # Stores known char buffer sizes
    # Example: {"buffer": 10}
    buffer_sizes = {}
    buffer_lengths = {}
    user_controlled = set()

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
            track_char_buffer_length(clean_line, buffer_lengths)

            if is_function_definition(clean_line):
                user_controlled.clear()

            track_user_controlled_input(
                clean_line,
                user_controlled
            )

            # Check for unsafe gets() usage
            gets_result = check_gets(clean_line, line_number)

            if gets_result:
                vulnerability_found += 1

                print(f"WARNING: {gets_result['type']}")
                print(f"File: {display_path}")
                print(f"Line: {gets_result['line']}")
                print(f"Code: {gets_result['code']}")
                print(f"Reason: {gets_result['reason']}")
                print()

            # Check for possible strcpy() buffer overflow
            strcpy_result = check_strcpy(
                clean_line,
                line_number,
                buffer_sizes
            )

            if strcpy_result:
                vulnerability_found += 1

                print(f"WARNING: {strcpy_result['type']}")
                print(f"File: {display_path}")
                print(f"Line: {strcpy_result['line']}")
                print(f"Code: {strcpy_result['code']}")
                print(f"Reason: {strcpy_result['reason']}")
                print()


            scanf_result = check_scanf(
                clean_line,
                line_number,
                buffer_sizes
            )

            if scanf_result:
                vulnerability_found += 1
                print(f"WARNING: {scanf_result['type']}")
                print(f"File: {display_path}")
                print(f"Line: {scanf_result['line']}")
                print(f"Code: {scanf_result['code']}")
                print(f"Reason: {scanf_result['reason']}")   
                print() 

            strcat_result = check_strcat(
                clean_line,
                line_number,
                buffer_sizes,
                buffer_lengths
            )

            if strcat_result:
                vulnerability_found += 1

                print(f"WARNING: {strcat_result['type']}")
                print(f"File: {display_path}")
                print(f"Line: {strcat_result['line']}")
                print(f"Code: {strcat_result['code']}")
                print(f"Reason: {strcat_result['reason']}")
                print()

            printf_result = check_printf_format_string(
                clean_line,
                line_number,
                user_controlled
            )

            if printf_result:
                vulnerability_found += 1

                print(f"WARNING: {printf_result['type']}")
                print(f"File: {display_path}")
                print(f"Line: {printf_result['line']}")
                print(f"Code: {printf_result['code']}")
                print(f"Reason: {printf_result['reason']}")
                print()

            system_result = check_system_command(
                clean_line,
                line_number,
                user_controlled
            )

            if system_result:
                vulnerability_found += 1

                print(f"WARNING: {system_result['type']}")
                print(f"File: {display_path}")
                print(f"Line: {system_result['line']}")
                print(f"Code: {system_result['code']}")
                print(f"Reason: {system_result['reason']}")
                print()
 
    # Only print this after all vulnerability checks are complete
    return vulnerability_found


def main():
    
    if len(sys.argv) != 2:
        print("Usage: python scanner.py <file-or-folder>")
        return
    
    path = sys.argv[1]

    if not os.path.exists(path):
        print("ERROR: File or folder not found.")

    elif os.path.isfile(path):
        if path.endswith((".c", ".h")):
            display_path = path.replace("\\", "/")

            vulnerability_found = scan_file(
                path,
                display_path
            )

            if vulnerability_found == 0:
                print("No vulnerabilities detected.")
                print()

            print("==============================")
            print("Scan Summary")
            print("==============================")
            print("Files scanned: 1")
            print(f"Vulnerabilities found: {vulnerability_found}")
            print("==============================")

        else:
            print("ERROR: Unsupported file type")

    elif os.path.isdir(path):
        supported_files_found = 0
        vulnerability_found = 0

        for root, dirs, files in os.walk(path):
            dirs.sort()
            files.sort()

            for filename in files:
                if filename.endswith((".c", ".h")):
                    supported_files_found += 1

                    file_path = os.path.join(
                        root,
                        filename
                    )

                    display_path = os.path.relpath(
                        file_path,
                        path
                    ).replace("\\", "/")

                    vulnerability_found += scan_file(
                        file_path,
                        display_path
                    )

        if supported_files_found == 0:
            print("ERROR: No supported C source or header files found.")

        else:
            if vulnerability_found == 0:
                print("No vulnerabilities detected.")
                print()

            print("==============================")
            print("Scan Summary")
            print("==============================")
            print(f"Files scanned: {supported_files_found}")
            print(
                f"Vulnerabilities found: "
                f"{vulnerability_found}"
            )
            print("==============================")


if __name__ == "__main__":
    main()