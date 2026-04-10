PYTHON = python3
MAIN = src/main.py
FILE = maps/easy/test.txt

run:
	@$(PYTHON) $(MAIN) $(FILE)

clean:
	rm -rf  __pycache__
	rm -rf .mypy_cache