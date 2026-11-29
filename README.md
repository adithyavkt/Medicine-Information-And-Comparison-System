# Medicine Information & Comparison System

A local Flask and SQLite application for educational medicine lookup, side-by-side comparison, search history, and catalog administration.

## Setup

```text
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python migrate.py
venv\Scripts\python app.py
```

Open `http://127.0.0.1:5000`.

The migration creates an empty schema only. The application does not seed sample medicines or a demo administrator account on startup.

## Create the administrator account

No administrator password is stored in the project. Run this command and enter a private email and password:

```text
venv\Scripts\python create_admin.py
```

The password must contain at least 12 characters and is stored only as a bcrypt hash.

## Tests

```text
venv\Scripts\python -m unittest discover -s tests
```

## Docker

```text
docker compose up --build
```

## Educational notice

Medicine dosage and label content is educational only and is never a personalized dose recommendation. Follow product labeling and consult a qualified health professional.
