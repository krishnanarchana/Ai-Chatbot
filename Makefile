# ==============================
# AI HR Chatbot - Makefile
# ==============================

PYTHON=python3
VENV=venv
PIP=$(VENV)/bin/pip
UVICORN=$(VENV)/bin/uvicorn

APP=main:app


# ------------------------------
# Create virtual environment
# ------------------------------
setup:	
	sudo apt install python3.10-venv
	$(PYTHON) -m venv $(VENV)
	@echo "Virtual environment created."


# ------------------------------
# Install dependencies
# ------------------------------
install:
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	@echo "Dependencies installed."


# ------------------------------
# Run FastAPI server
# ------------------------------
run:
	$(UVICORN) $(APP) --reload


# ------------------------------
# Run Ollama LLaMA3 model
# ------------------------------
ollama:
	ollama run llama3


# ------------------------------
# Full project setup
# ------------------------------
init: setup install
	@echo "Project initialized successfully."


# ------------------------------
# Freeze dependencies
# ------------------------------
freeze:
	$(PIP) freeze > requirements.txt
	@echo "requirements.txt updated."


# ------------------------------
# Remove virtual environment
# ------------------------------
clean:
	rm -rf $(VENV)
	rm -rf __pycache__
	find . -type d -name "__pycache__" -exec rm -r {} +
	@echo "Project cleaned."


# ------------------------------
# Restart server quickly
# ------------------------------
restart:
	pkill -f uvicorn || true
	$(UVICORN) $(APP) --reload


# ------------------------------
# Help menu
# ------------------------------
help:
	@echo ""
	@echo "Available commands:"
	@echo ""
	@echo "make setup     -> Create virtual environment"
	@echo "make install   -> Install dependencies"
	@echo "make init      -> Full setup"
	@echo "make run       -> Run FastAPI server"
	@echo "make ollama    -> Run LLaMA3 model"
	@echo "make freeze    -> Update requirements.txt"
	@echo "make clean     -> Remove venv + cache"
	@echo "make restart   -> Restart FastAPI server"
	@echo ""

# ------------------------------
# Complete setup workflow
# ------------------------------
all: setup install
	@echo ""
	@echo "================================="
	@echo " AI HR Chatbot Setup Complete"
	@echo "================================="
	@echo ""
	@echo "Next steps:"
	@echo "1. source venv/bin/activate"
	@echo "2. make ollama"
	@echo "3. make run"
	@echo ""