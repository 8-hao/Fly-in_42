PYTHON = python3
MAIN = src/main.py
FILE = maps/easy/text.txt

run:
	@$(PYTHON) $(MAIN) $(FILE)

clean:
	rm -rf  src/__pycache__
	rm -rf  src/models/__pycache__
	rm -rf .mypy_cache
	rm -rf __pycache__