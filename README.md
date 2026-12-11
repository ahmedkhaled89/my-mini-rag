# mini-rag

This is a minimal implementation of the RAG model for question answering.

## Requirements

- Python 3.12

### Set up the Python environment

```bash
sudo apt install python3.12-venv
python3 -m venv .venv
source .venv/bin/activate
```

## Installation

### Install the required packages

```bash
pip install -r requirements.txt
```

### Setup the environment variables

```bash
cp .env.example .env
```

Set your environment variables in the `.env` file, like `OPENAI_API_KEY`.