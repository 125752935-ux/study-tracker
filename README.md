# Study Task Tracker

My IS2208 Flask app. You can add study tasks, see a list of them and open each one.
Tasks are saved in a SQLite database.

## How to set it up
Open a terminal in the study-tracker folder and run:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## How to run it
```bash
python app.py
```
Then go to http://127.0.0.1:5001 (I used port 5001 because 5000 didn't work on my laptop).

## The database
You don't need to do anything. The app makes tasks.db from setup.sql when it starts.
To add some example tasks:
```bash
sqlite3 tasks.db < sample_data.sql
```

## How to run the tests
```bash
python -m pytest -v
```

## References
- Flask documentation – https://flask.palletsprojects.com/
- pytest documentation – https://docs.pytest.org/
- Python sqlite3 documentation – https://docs.python.org/3/library/sqlite3.html
- IS2208 lecture notes and tutorials
- A friend of mine in final year data science also looked over the project 
for any discrepancy. They pointed out my mistake and I fixed from there. 

- Use of GEN-AI: I used claude for guidance at a few stages throughout this project. It guided me how to setup github,
it helped me with certain commands, and it helped for some errors that I was unable to solve. It guided me in fixing 
them. I did use this as a last resort after copious amounts of trial and error. Other than this guidance, it was all
my own work. 

