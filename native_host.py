import json
import struct
import sys
import tempfile

from repository_scanner import (
    parse_github_url,
    download_repository,
    scan_repository
)


def read_message():
    raw_length = sys.stdin.buffer.read(4)

    if len(raw_length) == 0:
        return None

    if len(raw_length) != 4:
        raise RuntimeError("Invalid native message header.")

    message_length = struct.unpack(
        "=I",
        raw_length
    )[0]

    message_data = sys.stdin.buffer.read(
        message_length
    )

    if len(message_data) != message_length:
        raise RuntimeError("Incomplete native message.")

    return json.loads(
        message_data.decode("utf-8")
    )


def send_message(message):
    encoded_message = json.dumps(
        message
    ).encode("utf-8")

    sys.stdout.buffer.write(
        struct.pack(
            "=I",
            len(encoded_message)
        )
    )

    sys.stdout.buffer.write(
        encoded_message
    )

    sys.stdout.buffer.flush()


def handle_scan(message):
    repository_url = message.get(
        "repository"
    )

    if not repository_url:
        return {
            "error": "Repository URL is required."
        }

    repository_info = parse_github_url(
        repository_url
    )

    if not repository_info:
        return {
            "error": "Invalid GitHub repository URL."
        }

    owner, repository = repository_info

    with tempfile.TemporaryDirectory() as temp_directory:

        repository_path = download_repository(
            owner,
            repository,
            temp_directory
        )

        scan_result = scan_repository(
            repository_path
        )

    return {
        "repository": f"{owner}/{repository}",
        **scan_result
    }


def main():
    try:
        message = read_message()

        if message is None:
            return

        response = handle_scan(
            message
        )

    except Exception as error:
        response = {
            "error": str(error)
        }

    send_message(
        response
    )


if __name__ == "__main__":
    main()