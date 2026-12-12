# PushToPod To Do

A small Flask To Do API and web page built to demonstrate the PushToPod CI/CD pipeline.

## Requirements

- Python 3.12
- pip

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
# On Windows PowerShell: .venv\\Scripts\\Activate.ps1

pip install -r requirements.txt
python app.py
```

Open http://localhost:5000.

The app listens on `0.0.0.0:5000`. The application version comes from `APP_VERSION` and defaults to `v1`.

To run locally with a different version:

```bash
APP_VERSION=v2 python app.py
```

On Windows PowerShell:

```powershell
$env:APP_VERSION = "v2"
python app.py
```

## API

- `GET /health` — `{"status": "ok"}`
- `GET /version` — `{"version": "v1"}` by default
- `GET /todos` — returns the in-memory To Do list
- `POST /todos` — accepts `{"title": "Buy milk"}` and creates an item

## Run tests

From the project root:

```bash
pytest
```

## Build and run with Docker

```bash
docker build -t pushtopod-todo:v1 .
docker run --rm -p 5000:5000 pushtopod-todo:v1
```

Open http://localhost:5000.

To override the version in Docker:

```bash
docker run --rm -p 5000:5000 -e APP_VERSION=v2 pushtopod-todo:v1
```

The To Do list is stored in memory and is reset when the application restarts.
