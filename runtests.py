import os
import sys
import subprocess
import difflib


def run_test(test_file, expected_file):
    # Show which test is running
    print(f"Running test {test_file}", end="  ")

    # Run scanner.py on the test file/folder
    result = subprocess.run(
        [sys.executable, "scanner.py", test_file],
        capture_output=True,
        text=True
    )

    # Check whether scanner.py ran successfully
    if result.returncode != 0:
        print("RUN FAIL")
        print(result.stderr)
        return False

    print("RUN OK", end="  ")

    # Actual scanner output
    actual_output = result.stdout.strip()

    # Expected scanner output
    with open(expected_file, "r") as file:
        expected_output = file.read().strip()

    # Compare expected vs actual
    if actual_output == expected_output:
        print("DIFF OK")
        return True

    print("DIFF FAIL")

    # Show the exact difference
    diff = difflib.unified_diff(
        expected_output.splitlines(),
        actual_output.splitlines(),
        fromfile="expected",
        tofile="actual",
        lineterm=""
    )

    for line in diff:
        print(line)

    return False


def run_folder(test_folder):
    tests_run = 0
    tests_passed = 0

    expected_folder = os.path.join(test_folder, "expected")

    # We only want to run tests from pass/ and fail/
    test_directories = [
        os.path.join(test_folder, "pass"),
        os.path.join(test_folder, "fail")
    ]

    for directory in test_directories:

        if not os.path.isdir(directory):
            continue

        for name in sorted(os.listdir(directory)):
            test_path = os.path.join(directory, name)

            # Test02/Test03 style:
            # individual .c files
            if os.path.isfile(test_path) and name.endswith((".c", ".h")):
                expected_name = os.path.splitext(name)[0] + ".txt"

            # Test04 style:
            # whole directory is the test case
            elif os.path.isdir(test_path):
                expected_name = name + ".txt"

            else:
                continue

            expected_file = os.path.join(
                expected_folder,
                expected_name
            )

            if not os.path.exists(expected_file):
                print(
                    f"Running test {test_path}  "
                    f"EXPECTED FILE MISSING"
                )
                tests_run += 1
                continue

            tests_run += 1

            if run_test(test_path, expected_file):
                tests_passed += 1

    print()
    print("==============================")
    print(f"Tests passed: {tests_passed}/{tests_run}")
    print("==============================")

    return tests_passed == tests_run


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Usage: python runtests.py <test-folder>")
        sys.exit(1)

    test_folder = sys.argv[1]

    if not os.path.isdir(test_folder):
        print("ERROR: Test folder not found.")
        sys.exit(1)

    success = run_folder(test_folder)

    if success:
        sys.exit(0)
    else:
        sys.exit(1)