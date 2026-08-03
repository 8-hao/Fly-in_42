PYTHON = python3
MAIN = src/__main__.py
FILE = maps/easy/01_linear_path.txt 

run:
	uv run $(PYTHON) $(MAIN) $(FILE)

debug:
	uv run $(PYTHON) -m pdb $(MAIN) $(FILE)

clean:
	rm -rf  src/__pycache__
	rm -rf  src/models/__pycache__
	rm -rf .mypy_cache
	rm -rf __pycache__

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

install:
	uv sync
