.PHONY: setup build test clean

setup:
	@if [ ! -d "venv" ]; then \
		echo "Creating virtual environment..."; \
		python3 -m venv venv; \
	fi
	@echo "Installing dependencies..."
	. venv/bin/activate && pip install --upgrade pip && pip install pytest pyyaml

build: setup
	mkdir -p bin
	go build -o bin/migrator main.go

test: build
	. venv/bin/activate && cd tests && pytest -v

clean:
	rm -rf bin venv
	rm -rf tests/__pycache__ tests/.pytest_cache
	find tests/data -type f -name "*.yaml" ! -name "old_*.yaml" -delete
	@echo "Clean completed"