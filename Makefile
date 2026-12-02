TEST01 = test_samples/01-basic_scanning
TEST02 = test_samples/02-gets_detection
TEST03 = test_samples/03-strcpy_detection
TEST04 = test_samples/04-recursive_scanning
TEST05 = test_samples/05-file_reporting
TEST06 = test_samples/06-scan_summary
TEST07 = test_samples/07-scanf-detection
TEST08 = test_samples/08-strcat-detection
TEST09 = test_samples/09-format-string-detection
TEST10 = test_samples/10-system-command-detection
TEST11 = test_samples/11-header-scanning


run:
	py scanner.py


test01:
	@echo ==============================
	@echo TEST01 - BASIC SCANNING
	@echo ==============================

	@echo.
	@echo [PASS CASE] Single file
	@echo Expected:
	@echo Scanning file: test_samples/01-basic_scanning/pass/single_file/test.c
	@echo.
	@echo Actual:
	@py scanner.py $(TEST01)/pass/single_file/test.c

	@echo.
	@echo [PASS CASE] Multiple files
	@echo Expected:
	@echo Scanning file: test_samples/01-basic_scanning/pass/multiple_files\test1.c
	@echo Scanning file: test_samples/01-basic_scanning/pass/multiple_files\test2.c
	@echo Scanning file: test_samples/01-basic_scanning/pass/multiple_files\test3.c
	@echo.
	@echo Actual:
	@py scanner.py $(TEST01)/pass/multiple_files

	@echo.
	@echo [FAIL CASE] Unsupported file
	@echo Expected:
	@echo ERROR: Unsupported file type
	@echo.
	@echo Actual:
	@py scanner.py $(TEST01)/fail/unsupported_file/text.txt

	@echo.
	@echo [FAIL CASE] Empty folder
	@echo Expected:
	@echo ERROR: No supported source files found.
	@echo.
	@echo Actual:
	@py scanner.py $(TEST01)/fail/empty_folder

	@echo.
	@echo [FAIL CASE] Invalid path
	@echo Expected:
	@echo ERROR: File or folder not found.
	@echo.
	@echo Actual:
	@py scanner.py $(TEST01)/fail/invalid_path/does_not_exist.c

test02:
	@echo ==============================
	@echo TEST02 - GETS DETECTION
	@echo ==============================
	@python runtests.py $(TEST02)

test03:
	@echo ==============================
	@echo TEST03 - STRCPY DETECTION
	@echo ==============================
	@python runtests.py $(TEST03)

test04:
	@echo ==============================
	@echo TEST04 - RECURSIVE SCANNING
	@echo ==============================
	@python runtests.py $(TEST04)

test05:
	@echo ==============================
	@echo TEST05 - FILE REPORTING
	@echo ==============================
	@python runtests.py $(TEST05)

test06:
	@echo ==============================
	@echo TEST06 - SCAN SUMMARY
	@echo ==============================
	@python runtests.py $(TEST06)

test07:
	@echo ==============================
	@echo TEST07 - SCANF DETECTION
	@echo ==============================
	@python runtests.py $(TEST07)

test08:
	@echo ==============================
	@echo TEST08 - STRCAT DETECTION
	@echo ==============================
	@python runtests.py $(TEST08)

test09:
	@echo ==============================
	@echo TEST09 - FORMAT STRING DETECTION
	@echo ==============================
	@python runtests.py $(TEST09)

test10:
	@echo ==============================
	@echo TEST10 - SYSTEM DETECTION
	@echo ==============================
	@python runtests.py $(TEST10)

test11:
	@echo ==============================
	@echo TEST11 - HEADER DETECTION
	@echo ==============================
	@python runtests.py $(TEST11)

test:
	@echo ==============================
	@echo RUNNING ALL AUTOMATED TESTS
	@echo ==============================
	@$(MAKE) test02
	@$(MAKE) test03
	@$(MAKE) test04
	@$(MAKE) test05
	@$(MAKE) test06
	@$(MAKE) test07
	@$(MAKE) test08
	@$(MAKE) test09
	@$(MAKE) test10
	@$(MAKE) test11
