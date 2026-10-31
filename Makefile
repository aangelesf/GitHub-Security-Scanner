TEST01 = test_samples/01-basic_scanning
TEST02 = test_samples/02-gets_detection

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

test02:
	@echo ==============================
	@echo TEST02 - GETS DETECTION
	@echo ==============================

	@echo.
	@echo [PASS CASE] Single gets()
	@py scanner.py $(TEST02)/pass/single_gets.c

	@echo.
	@echo [PASS CASE] Multiple gets()
	@py scanner.py $(TEST02)/pass/multiple_gets.c

	@echo.
	@echo [FAIL CASE] gets() in comment
	@py scanner.py $(TEST02)/fail/gets_in_comment.c

	@echo.
	@echo [FAIL CASE] gets() in inline comment
	@py scanner.py $(TEST02)/fail/gets_in_inline_comment.c

	@echo.
	@echo [FAIL CASE] gets() in block comment
	@py scanner.py $(TEST02)/fail/gets_in_block_comment.c

	@echo.
	@echo [FAIL CASE] gets() in multiline comment
	@py scanner.py $(TEST02)/fail/gets_in_multiline_comment.c

	@echo.
	@echo [FAIL CASE] gets() in string
	@py scanner.py $(TEST02)/fail/gets_in_string.c

	@echo.
	@echo [FAIL CASE] No gets()
	@py scanner.py $(TEST02)/fail/no_gets.c

	@echo.
	@echo [FAIL CASE] gets() in escaped string
	@py scanner.py $(TEST02)/fail/gets_in_escaped_string.c
