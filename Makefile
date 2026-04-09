# Makefile for Auto-Translator

.PHONY: help install run test clean

help:
	@echo "Usage:"
	@echo "  make install  - Install dependencies"
	@echo "  make run      - Run the application"
	@echo "  make test     - Run unit tests"
	@echo "  make clean    - Remove temporary files"

install:
	pip3 install -r requirements.txt

run:
	python3 main.py

test:
	python3 -m pytest tests/ -v

clean:
	rm -rf __pycache__
	rm -rf app/__pycache__
	rm -rf app/core/__pycache__
	rm -rf app/engine/__pycache__
	rm -rf app/ui/__pycache__
	rm -rf tests/__pycache__
	rm -rf .pytest_cache
