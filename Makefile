.PHONY: run clean

PYTHON := python3
SRC_DIR := src

DATE ?= $(shell date +%Y-%m-%d)
run:
	$(PYTHON) $(SRC_DIR)/main.py -f $(SRC_DIR)/test_log.csv -d $(DATE)

test:
	PYTHONPATH=$(SRC_DIR) $(PYTHON) -m pytest -q

clean:
	rm -rf __pycache__
