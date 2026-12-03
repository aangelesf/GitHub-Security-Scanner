# Contains the vulnerability detection logic used by scanner.py

# imports regular expressions
import re

#helper 
def is_function_definition(line):
    return re.search(
        r'^\s*(?:static\s+)?'
        r'(?:void|int|char|long|short|float|double)\s+'
        r'\w+\s*\([^;]*\)\s*$',
        line
    ) is not None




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



# scanf() detection

def parse_scanf(line):
    # Looks for calls like:
    # scanf("%s", name);
    # scanf("%d %s", &age, name);

    match = re.search(
        r'\bscanf\s*\(\s*"([^"]*)"\s*,\s*(.*?)\s*\)\s*;?',
        line
    )

    if not match:
        return None

    format_string = match.group(1)
    arguments_text = match.group(2)

    arguments = [
        argument.strip()
        for argument in arguments_text.split(",")
    ]

    return format_string, arguments


def get_scanf_string_arguments(format_string, arguments):
    string_arguments = []
    argument_index = 0

    # Finds scanf format conversions such as:
    # %d
    # %s
    # %9s
    # %20s
    conversions = re.finditer(
        r'%(?!%)(\*)?(\d*)([a-zA-Z])',
        format_string
    )

    for conversion in conversions:
        suppressed = conversion.group(1)
        width_text = conversion.group(2)
        conversion_type = conversion.group(3)

        # scanf formats using * do not consume an argument
        if suppressed:
            continue

        if argument_index >= len(arguments):
            break

        argument = arguments[argument_index]

        if conversion_type == "s":
            if width_text == "":
                width = None
            else:
                width = int(width_text)

            string_arguments.append((argument, width))

        argument_index += 1

    return string_arguments

def check_scanf(line, line_number, buffer_sizes):
    parsed = parse_scanf(line)

    if not parsed:
        return None

    format_string, arguments = parsed

    string_arguments = get_scanf_string_arguments(
        format_string,
        arguments
    )

    for destination, width in string_arguments:
        # We only make a claim if we know the buffer size
        if destination not in buffer_sizes:
            continue

        destination_size = buffer_sizes[destination]
        safe_maximum = destination_size - 1

        # %s with no width limit
        if width is None:
            return {
                "type": "Potential buffer overflow",
                "line": line_number,
                "code": line.strip(),
                "reason": (
                    f"scanf() uses %s without a width limit for "
                    f"{destination}[{destination_size}], which may overflow "
                    f"the destination buffer."
                )
            }

        # %Ns where N is too large for the destination
        if width > safe_maximum:
            return {
                "type": "Potential buffer overflow",
                "line": line_number,
                "code": line.strip(),
                "reason": (
                    f"scanf() allows up to {width} characters for "
                    f"{destination}[{destination_size}], which exceeds "
                    f"the safe maximum of {safe_maximum}."
                )
            }

    return None



#strcat implementation
def track_char_buffer_length(line, buffer_lengths):
    # Looks for declarations like:
    # char buffer[10] = "hi";

    match = re.search(
        r'\bchar\s+(\w+)\s*\[\s*\d+\s*\]\s*=\s*"([^"]*)"',
        line
    )

    if not match:
        return

    buffer_name = match.group(1)
    initial_value = match.group(2)

    buffer_lengths[buffer_name] = len(initial_value)

def parse_strcat(line):
    # Looks for:
    # strcat(buffer, "hello");

    match = re.search(
        r'\bstrcat\s*\(\s*(\w+)\s*,\s*"([^"]*)"\s*\)',
        line
    )

    if not match:
        return None

    destination = match.group(1)
    source = match.group(2)

    return destination, source


def check_strcat(
    line,
    line_number,
    buffer_sizes,
    buffer_lengths
):
    parsed = parse_strcat(line)

    if not parsed:
        return None

    destination, source = parsed

    # Avoid false positives:
    # only make a claim when both capacity and current length are known.
    if destination not in buffer_sizes:
        return None

    if destination not in buffer_lengths:
        return None

    destination_size = buffer_sizes[destination]
    current_length = buffer_lengths[destination]
    appended_length = len(source)

    required_size = (
        current_length
        + appended_length
        + 1
    )

    if required_size > destination_size:
        return {
            "type": "Potential buffer overflow",
            "line": line_number,
            "code": line.strip(),
            "reason": (
                f"strcat() requires {required_size} bytes for "
                f"{destination}[{destination_size}], which exceeds "
                f"the destination buffer."
            )
        }

    # Safe append, so we still know the new string length
    buffer_lengths[destination] = (
        current_length + appended_length
    )

    return None


# format string detection

def track_user_controlled_input(line, user_controlled):
    # Tracks input read from stdin using fgets()
    # Example:
    # fgets(input, sizeof(input), stdin);

    match = re.search(
        r'\bfgets\s*\(\s*(\w+)(?:\s*\+\s*[^,]+)?\s*,.*?,\s*stdin\s*\)',
        line
    )

    if not match:
        return

    variable = match.group(1)
    user_controlled.add(variable)

def check_printf_format_string(
    line,
    line_number,
    user_controlled
):
    # Detect printf(variable);
    variable_match = re.search(
        r'\bprintf\s*\(\s*(\w+)\s*\)\s*;',
        line
    )

    if variable_match:
        variable = variable_match.group(1)

        if variable in user_controlled:
            return {
                "type": "Potential format string vulnerability",
                "line": line_number,
                "code": line.strip(),
                "reason": (
                    "printf() uses user-controlled data directly "
                    "as the format string."
                )
            }

    # Detect printf(argv[index]);
    argv_match = re.search(
        r'\bprintf\s*\(\s*argv\s*\[\s*\d+\s*\]\s*\)\s*;',
        line
    )

    if argv_match:
        return {
            "type": "Potential format string vulnerability",
            "line": line_number,
            "code": line.strip(),
            "reason": (
                "printf() uses user-controlled data directly "
                "as the format string."
            )
        }

    return None



# system() command injection detection

def check_system_command(
    line,
    line_number,
    user_controlled
):
    # Detect system(variable);
    variable_match = re.search(
        r'\b(?:system|SYSTEM)\s*\(\s*(\w+)\s*\)',
        line
    )

    if variable_match:
        variable = variable_match.group(1)

        if variable in user_controlled:
            return {
                "type": "Potential command injection",
                "line": line_number,
                "code": line.strip(),
                "reason": (
                    "system() executes user-controlled data "
                    "as a shell command."
                )
            }

    # Detect system(argv[index]);
    argv_match = re.search(
        r'\b(?:system|SYSTEM)\s*\(\s*argv\s*\[\s*\d+\s*\]\s*\)',
        line
    )

    if argv_match:
        return {
            "type": "Potential command injection",
            "line": line_number,
            "code": line.strip(),
            "reason": (
                "system() executes user-controlled data "
                "as a shell command."
            )
        }

    return None