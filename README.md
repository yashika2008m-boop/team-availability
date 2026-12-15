# Team Availability Tracker

A small web app that shows a team's members as cards and lets you switch each one between available and unavailable. The change is shown only after the server confirms it. Built with Flask, SQLite and plain JavaScript as part of the VirtualWorks Full Stack internship (Task 5).

<!-- Add desktop and phone screenshots to the repository, then link them here, e.g. ![Desktop](desktop.png) ![Phone](phone.png) -->

## Features
- Cards for 8 team members with name, role and an Available switch
- Live count at the top: how many are available
- A toggle is disabled and the card dimmed while saving, so a second click cannot send a second request
- If saving fails (server error or no connection), the switch goes back and an error message is shown
- Layout works on phones: one column on small screens, more on wider screens

## Built with
Python, Flask, SQLite, HTML, CSS, JavaScript (fetch)

## Run it on your computer
Requirements: Python 3.10 or newer.

Windows (PowerShell):
```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python app.py
```
macOS / Linux:
```
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```
Open http://127.0.0.1:5000

## API
| Method | Path | What it does |
|---|---|---|
| GET | `/members` | All members, ordered by name |
| PATCH | `/members/<id>` | Change availability: `{"available": true}` |

PATCH replies: `200` with the updated member, `400` if the body is not `{"available": true/false}`, `404` if the member does not exist.

## How I tested it
Start the server, then run `python check_members.py` in another terminal.

```
Paste the result here
```

I also tested failures on purpose: starting the server with `FAIL_PATCH=1`, using DevTools "Offline", and "Slow 3G". After each test the page showed only saved valu
