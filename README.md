# Fantasy Football Manager

A beginner-friendly Flask application with pages for the homepage, roster, players, and weekly reports.

## Requirements

- Python 3.9 or newer
- A terminal and web browser

## Installation

From this project folder, create and activate a virtual environment:

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

Install Flask and the other listed dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the application

```bash
flask --app app run --debug
```

Open <http://127.0.0.1:5000> in a browser. Stop the server with `Ctrl+C`.

You can also run the application directly:

```bash
python app.py
```

## Project structure

```text
CS348 Project/
├── app.py                 # Creates Flask and defines the homepage route
├── requirements.txt       # Lists the Python dependency and version
├── README.md              # Installation, run, and project notes
├── static/
│   └── style.css          # Homepage styles
└── templates/
    └── index.html         # Homepage HTML template
```

Flask looks for HTML files in `templates` and serves CSS from `static`. When a visitor opens `/`, the route in `app.py` renders `index.html`.

## Suggested 1–2 minute demo

1. Briefly show `app.py`, the files in `templates`, and `static/style.css`.
2. Activate the virtual environment and run `flask --app app run --debug`.
3. Open <http://127.0.0.1:5000> and point out the homepage and football-field graphic.
4. Use the navigation to demonstrate the My Roster, Players, and Reports pages.
