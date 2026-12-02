import io
import os
import shutil
import urllib.request
import zipfile

from contextlib import redirect_stdout
from urllib.parse import urlparse

from scanner import scan_file


def parse_github_url(repository_url):
    parsed = urlparse(repository_url)

    if parsed.hostname != "github.com":
        return None

    parts = [
        part
        for part in parsed.path.split("/")
        if part
    ]

    if len(parts) < 2:
        return None

    owner = parts[0]
    repository = parts[1]

    if repository.endswith(".git"):
        repository = repository[:-4]

    return owner, repository


def download_repository(
    owner,
    repository,
    destination
):
    api_url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repository}/zipball"
    )

    request = urllib.request.Request(
        api_url,
        headers={
            "User-Agent":
                "GitHub-Security-Scanner",

            "Accept":
                "application/vnd.github+json"
        }
    )

    zip_path = os.path.join(
        destination,
        "repository.zip"
    )

    with urllib.request.urlopen(
        request
    ) as response:

        with open(
            zip_path,
            "wb"
        ) as zip_file:

            shutil.copyfileobj(
                response,
                zip_file
            )

    extract_path = os.path.join(
        destination,
        "repository"
    )

    os.makedirs(
        extract_path,
        exist_ok=True
    )

    with zipfile.ZipFile(
        zip_path,
        "r"
    ) as zip_file:

        zip_file.extractall(
            extract_path
        )

    return extract_path


def scan_repository(repository_path):
    files_scanned = 0
    vulnerability_count = 0

    output_capture = io.StringIO()

    with redirect_stdout(
        output_capture
    ):

        for root, dirs, files in os.walk(
            repository_path
        ):
            dirs.sort()
            files.sort()

            for filename in files:

                if not filename.endswith(
                    (".c", ".h")
                ):
                    continue

                files_scanned += 1

                file_path = os.path.join(
                    root,
                    filename
                )

                display_path = os.path.relpath(
                    file_path,
                    repository_path
                ).replace("\\", "/")

                vulnerability_count += scan_file(
                    file_path,
                    display_path
                )

    return {
        "files_scanned":
            files_scanned,

        "vulnerabilities_found":
            vulnerability_count,

        "output":
            output_capture.getvalue()
    }