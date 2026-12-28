# mini-rag

This is a minimal implementation of the RAG model for question answering.

## Requirements

- Python 3.12 or later

#### Set up Python using venv

1) Install the venv package using the following command:
```bash
$ sudo apt install python3.12-venv
```
2) Create a new environment using the following command:
```bash
$ python3 -m venv .venv
```
3) Activate the environment:
```bash
$ source .venv/bin/activate
```

### (Optional) Setup you command line interface for better readability

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```

## Installation

### Install the required packages

```bash
$ cd src
$ pip install -r requirements.txt
```

### Setup the environment variables

```bash
$ cp .env.example .env
```

Set your environment variables in the `.env` file. Like `OPENAI_API_KEY` value.

## Run Docker Compose Services

```bash
$ cd ../docker
$ cp .env.example .env
```
- update .env with credentials

```bash
$ docker compose up -d
```

## Run the FastAPI server

```bash
$ cd ../src
$ uvicorn main:app --reload --host 0.0.0.0 --port 5000
```
