# Study Task Tracker

A small Flask app to list, create and view study tasks. Tasks are saved in SQLite.

**Assessment route:** standard (Parts 1–7).

## Setup
Run these from the `study-tracker` folder:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the app
```bash
python app.py
```
Open http://127.0.0.1:5001

## Database
The database (`tasks.db`) is created automatically from `setup.sql` when the app starts.

Optional sample data:
```bash
sqlite3 tasks.db < sample_data.sql
```

## Run the tests
```bash
python -m pytest -v
```