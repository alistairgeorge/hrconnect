# HRConnect
A cybersecurity challenge built with Python for TryHackMe.

## Requirements
- Python
- Flask
- SQLite

## Vulnerabilities:
- SQL Injection in login form: Allows multiple statements to be run.
- SQL Injection in dashboard: Insecure listing of data.

## How to run
1. Clone this repository
2. Seed the database by running `python database.py`
3. Run `python app.py`

A web server should be running at `http://localhost:5000`