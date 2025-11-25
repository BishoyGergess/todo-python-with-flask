# Todo App — Web UI

This project provides a small To‑Do application with both a command-line interface and a simple Flask web UI.

Quick setup (Windows PowerShell):

```powershell
# create virtual env
python -m venv .venv
.\.venv\Scripts\Activate.ps1
# install dependencies
python -m pip install -r .\requirements.txt
# run web UI
python .\main.py --web

# or run the CLI
python .\main.py
```

Open the web UI at http://127.0.0.1:5000 after starting the server.

Tasks are persisted to `tasks.json` in the project directory.
