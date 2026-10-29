def remove_single_line_comment(line):
    in_string = False

    for i in range(len(line) - 1):
        if line[i] == '"':
            in_string = not in_string

        if line[i:i+2] == "//" and not in_string:
            return line[:i]

    return line


filename = input("Enter the file to scan: ")

with open(filename, "r") as file:
    for line_number, line in enumerate(file, start=1):
        print(f"{line_number}: {line.rstrip()}")

        code_line = remove_single_line_comment(line).strip()

        if "gets(" in code_line:
            print(f"WARNING: possible unsafe function gets() on line {line_number}")