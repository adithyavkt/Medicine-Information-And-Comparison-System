# Integration Plan

## Backend
- Folder: workspace root
- Framework: Flask
- Run: `venv\Scripts\python app.py`
- Test: `venv\Scripts\python -m unittest discover -s tests`
- Port: 5000
- Health: no dedicated health route in scaffold; add `/health` smoke endpoint if required

## Frontend
- Stack: server-rendered Jinja templates, Bootstrap 5 CSS, static JS
- Build: none; Flask serves templates and static assets
- Visual source: approved `.azure/.preview-temp` removed at scaffold wrap-up
- No frontend API seam: all routes are server-rendered

## API routes
- GET `/` — signed-in redirect or login redirect
- GET/POST `/register` — user registration
- GET/POST `/login` — user login
- POST `/logout` — user logout
- GET `/dashboard` — authenticated dashboard
- GET `/medicines?q=` — search and record history
- GET `/medicines/<id>` — medicine detail
- GET/POST `/compare` — exactly-two medicine comparison
- GET `/history` — private search history
- GET/POST `/admin/login` — separate admin login
- POST `/admin/logout` — admin logout
- GET `/admin` — admin dashboard
- GET/POST `/admin/medicines/new` — create medicine
- GET/POST `/admin/medicines/<id>/edit` — edit medicine
- POST `/admin/medicines/<id>/delete` — delete medicine
- GET `/admin/users` — registered users

## Database
- Type: SQLite
- Tool: SQLAlchemy; migrations directory to add if required
- URI: `sqlite:///medicines.db`
- Environment: `DATABASE_URL`
- NO seed data migration: retain first-startup seed in `app.py` for development catalog and configurable admin account

## Authentication
- Passwords: bcrypt
- Sessions: Flask signed session cookie
- CSRF: Flask-WTF protection
- Admin: separate `admin_id` session key
- Environment: `SECRET_KEY`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`

## Services
- Essential: Flask application, SQLite database
- Enhancement: none
- Azure: none

## Integration results
- Status: Integrated
- Schema migration: `migrations/001_initial_schema.sql`
- Migration runner: `migrate.py`
- Seed data: none; startup seeding removed; migration created an empty schema only
- Health endpoint: `GET /health` returns `200` JSON `{"status":"ok"}`
- Backend smoke test: all registered GET routes responded; protected routes returned clean redirects; `/register`, `/login`, and `/admin/login` rendered successfully
- Frontend: server-rendered Jinja templates use live SQLAlchemy models and SQLite; no mock or preview-state layer exists
- Unit tests: 3 unittest tests passed
- End-to-end: Flask ran on port 5000; `/health`, `/`, and `/login` were reached through the live server; no 500 runtime or missing-schema errors observed
