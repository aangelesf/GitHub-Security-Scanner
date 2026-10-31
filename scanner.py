# os is used for working with file/folder paths and checking files/directories
import os
# sys is used to read command-line arguments passed to scanner.py
import sys

path = sys.argv[1]

if not os.path.exists(path):
    print("ERROR: File or folder not found.")

if os.path.isfile(path):
    # scan one file
    if path.endswith(".c"): #later if have more time add more supported files like py, cpp, or java
        print("Supported C file")
    else:
        print("ERROR: Unsupported file type")

elif os.path.isdir(path):
    files = os.listdir(path)

    if len(files) == 0:
        print("ERROR: No supported source files found.")
    else:
        for filename in files:
            file_path = os.path.join(path, filename)

            if os.path.isfile(file_path):
                print(f"Found file: {file_path}")