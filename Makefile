TEST_DIR = test_samples

run:
	py scanner.py

test1:
	echo $(TEST_DIR)/test1.c | py scanner.py

test2:
	echo $(TEST_DIR)/test2.c | py scanner.py