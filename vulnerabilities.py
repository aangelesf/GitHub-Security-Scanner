# Contains the vulnerability detection logic used by scanner.py

# imports regular expressions
import re


# comment removal 
def remove_comments(line, in_block_comment):
    cleaned_line = ""
    in_string = False
    i = 0

    while i < len(line):

        # If currently inside a block comment, ignore everything until */
        if in_block_comment:
            if line[i:i+2] == "*/":
                in_block_comment = False
                i += 2
            else:
                i += 1
            continue

        # Check for a quote that is not escaped
        if line[i] == '"' and (i == 0 or line[i - 1] != "\\"):
            in_string = not in_string
            cleaned_line += line[i]
            i += 1
            continue

        # Only detect comments when outside a string
        if not in_string:

            # Start of block comment
            if line[i:i+2] == "/*":
                in_block_comment = True
                i += 2
                continue

            # Start of single-line comment
            if line[i:i+2] == "//":
                break

        # Keep normal code and string contents
        cleaned_line += line[i]
        i += 1

    return cleaned_line, in_block_comment







# gets() detection


def remove_strings(line):
    cleaned_line = ""
    in_string = False
    i = 0

    while i < len(line):
        # Toggle string state only if the quote is not escaped
        if line[i] == '"' and (i == 0 or line[i - 1] != "\\"):
            in_string = not in_string
            i += 1
            continue

        # Only keep characters that are outside strings
        if not in_string:
            cleaned_line += line[i]

        i += 1

    return cleaned_line


def check_gets(line, line_number):
    # Remove string contents so gets() inside a string is ignored
    code_line = remove_strings(line)

    # Look for an actual gets() function call
    if re.search(r"\bgets\s*\(", code_line):
        return {
            "type": "Potential buffer overflow",
            "line": line_number,
            "code": line.strip(),
            "reason": "gets() does not limit the amount of input read into the destination buffer."
        }

    return None







# strcpy() detection

def track_char_buffer(line, buffer_sizes):
    # Looks for declarations like:
    # char buffer[10];

    match = re.search(r"\bchar\s+(\w+)\s*\[\s*(\d+)\s*\]", line)

    if match:
        buffer_name = match.group(1)
        buffer_size = int(match.group(2))

        buffer_sizes[buffer_name] = buffer_size

def check_strcpy(line, line_number, buffer_sizes):
    # Looks for strcpy(destination, "literal");
    match = re.search(
        r'\bstrcpy\s*\(\s*(\w+)\s*,\s*"([^"]*)"\s*\)',
        line
    )

    if not match:
        return None

    destination = match.group(1)
    source = match.group(2)

    # If we do not know the destination size, do not make a claim
    if destination not in buffer_sizes:
        return None

    destination_size = buffer_sizes[destination]

    # +1 because C strings require a null terminator
    required_size = len(source) + 1

    if required_size > destination_size:
        return {
            "type": "Potential buffer overflow",
            "line": line_number,
            "code": line.strip(),
            "reason": (
                f'strcpy() copies a string requiring {required_size} bytes '
                f'into {destination}[{destination_size}].'
            )
        }

    return None