TEST01 = test_samples/01-basic_scanning

run:
	py scanner.py

test01:
	@echo ==============================
	@echo TEST01 - BASIC SCANNING
	@echo ==============================

	@echo.
	@echo [PASS CASE] Single file
	@py scanner.py $(TEST01)/pass/single_file/test.c

	@echo.
	@echo [PASS CASE] Multiple files
	@py scanner.py $(TEST01)/pass/multiple_files

	@echo.
	@echo [FAIL CASE] Unsupported file
	@py scanner.py $(TEST01)/fail/unsupported_file/text.txt

	@echo.
	@echo [FAIL CASE] Empty folder
	@py scanner.py $(TEST01)/fail/empty_folder

	@echo.
	@echo [FAIL CASE] Invalid path
	@py scanner.py $(TEST01)/fail/invalid_path/does_not_exist.c

