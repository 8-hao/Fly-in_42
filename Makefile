PYTHON = python3
MAIN = src/main.py
FILE = maps/easy/test.txt

run:
	@$(PYTHON) $(MAIN) $(FILE) $(FILE)

clean:
	rm -rf  src/__pycache__
	rm -rf .mypy_cache
	rm -rf __pycache__