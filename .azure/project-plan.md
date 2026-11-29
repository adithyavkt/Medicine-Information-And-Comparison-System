# Project Plan

**Status**: Integrated
**Created**: 2026-11-28
**Mode**: NEW

---

## 1. Project Overview

**Goal**: Build a local Medicine Information & Comparison System for educational medicine lookup, side-by-side comparison, and administration of a seeded catalog. The project is designed so that every module is independently testable.

**App Type**: Full-stack SSR

**API Login**: Yes

**Mode**: NEW

**Deployment Plan**: No deployment plan found; local-only Flask and SQLite, with no Azure resources or deployment.

---

## 2. Backend - Flask

| Component | Technology |
|-----------|-----------|
| **Language** | Python |
| **Runtime** | CPython |
| **Framework** | Flask |
| **Package Manager** | pip |
| **Test Runner** | unittest |
| **Mocking Library** | unittest.mock |
| **Test Command** | `venv\\Scripts\\python -m unittest discover -s tests` |
| **Orchestration** | docker-compose |

The Flask app serves HTML templates and static assets directly. Create SQLite tables and seed the medicine catalog plus a configurable local admin account on first startup. Hash passwords, use parameterized SQL, validate forms, protect authenticated/admin routes, use safe session-cookie defaults, and show clear validation and not-found errors. Medicine use and dosage content is educational label information only; never calculate or recommend an individual's dose.

## 3. Frontend - Web App

| Component | Technology |
|-----------|-----------|
| **Language** | JavaScript |
| **Framework** | Server-rendered HTML templates, CSS, JavaScript, and Bootstrap 5 |
| **Package Manager** | None; assets are served by Flask |
| **Test Runner** | unittest via Flask test client |
| **Mocking Library** | unittest.mock |
| **Test Command** | `venv\\Scripts\\python -m unittest discover -s tests` |

## 4. Services Required

| Azure Service | Role in App | Environment Variable | Default Value (Local) | Classification |
|---------------|------------|---------------------|----------------------|----------------|
| None (local-only) | Flask runs on the developer machine and SQLite stores data in a local file; no Azure service is required or planned. | — | `sqlite:///instance/medicines.db` | Not applicable |

## 5. Prerequisites

### Run

| Tool | Service(s) | Installed | Version |
|------|------------|-----------|---------|
| Python | backend | ✅ | 3.15.2 (existing `venv`) |
| pip | backend | ✅ | 26.2.2 (existing `venv`) |

### Debug

| Tool | Service(s) | Installed | Version |
|------|------------|-----------|---------|
| Microsoft Edge | frontend | ✅ | Installed at `C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe` |
| `ms-python.python` | backend | ✅ | 2026.10.0 |
| `ms-python.debugpy` | backend | ✅ | 2026.6.0 |

## 6. Design System & UI

**Component Library**: Bootstrap 5
**Style Direction**: A responsive, professional medical reference with clear white surfaces, confident clinical blue navigation, restrained teal comparison accents, and amber educational cautions. Dense catalog information stays scannable without making the interface feel clinical or alarmist.
**Typography**: Source Sans 3, Segoe UI, sans-serif

### Color Palette

| Token | Hex | Usage |
|-------|-----|-------|
| `primary` | `#185F8C` | Medicine navigation, primary actions, and selected comparison controls |
| `accent` | `#1D8A78` | Comparison highlights and positive informational accents |
| `surface` | `#F4F8FA` | Main page background behind white catalog panels |
| `text` | `#1D2D36` | Medicine names, labels, and body copy |
| `muted` | `#637681` | Manufacturer, price context, and supporting details |
| `border` | `#D8E3E8` | Table rules, form fields, and panel outlines |

### Pages

| Page | Route | Purpose | Layout |
|------|-------|---------|--------|
| Medicine Dashboard | `/dashboard` | Search entry point, recent searches, and saved comparison shortcut. | `header, nav, main, form, card-list, footer` |
| Account Access | `/login` | Sign in and move to registration; the registration form is available at `/register`. | `header, main, split(form|main), footer` |
| Medicine Search | `/medicines` | Search by medicine or manufacturer and scan matching catalog records. | `header, nav, main, form, table, footer` |
| Medicine Detail | `/medicines/1` | Review uses, educational dosage label information, side effects, manufacturer, and example price. | `header, nav, main, two-column(main+sidebar), action-bar, footer` |
| Medicine Comparison | `/compare` | Select and compare two medicines across the same information fields. | `header, nav, main, form, table, footer` |
| Search History | `/history` | Review searches associated with the signed-in user and repeat a search. | `header, nav, main, table, empty, footer` |
| Admin Console | `/admin` | Manage medicine records and open the registered-user list. | `header, nav, main, tabs, table, actions, footer` |

### Sample Content

Medicine Dashboard — recent medicines:
| Medicine | Form / strength | Manufacturer | Example price |
|---|---|---|---|
| Acetaminophen | Tablet, 500 mg | Kenvue | $6.49 |
| Ibuprofen | Tablet, 200 mg | Pfizer | $7.29 |
| Cetirizine | Tablet, 10 mg | Bayer | $8.99 |

Medicine Search — catalog records:
| Medicine | Common use | Educational label note | Example price |
|---|---|---|---|
| Acetaminophen | Temporary pain and fever relief | Follow the package label; this example is not an individual dose recommendation. | $6.49 |
| Ibuprofen | Temporary pain, fever, and inflammation relief | Follow the package label and warnings; this example is not an individual dose recommendation. | $7.29 |
| Cetirizine | Allergy symptom relief | Follow the package label; consult a clinician or pharmacist with questions. | $8.99 |
| Metformin | Type 2 diabetes management | Prescription medicine; use only as directed by the prescriber. | $12.50 |

Medicine Detail — Acetaminophen: uses: temporary pain and fever relief · form: 500 mg tablet · manufacturer: Kenvue · example price: $6.49 · side effects: nausea or stomach discomfort may occur; severe reactions require prompt professional attention · dosage information: package-label education only, not personalized advice.

Medicine Comparison — Acetaminophen 500 mg tablet (Kenvue, $6.49) vs Ibuprofen 200 mg tablet (Pfizer, $7.29); compare common uses, educational label notes, side effects, manufacturer, and example price.

Search History — `acetaminophen` (4 results, Nov 28, 2026) · `allergy relief` (2 results, Nov 27, 2026) · `ibuprofen` (3 results, Nov 26, 2026).

Admin Console — Acetaminophen (Kenvue, $6.49) · Ibuprofen (Pfizer, $7.29) · Cetirizine (Bayer, $8.99) · Metformin (Teva, $12.50); users: Maya Chen (user), Jordan Lee (user), Admin (administrator).

## 7. Project Structure

```text
medison/
├── .azure/
│   ├── project-plan.md
│   └── .preview-temp/
├── app.py
├── config.py
├── database.py
├── auth.py
├── medicines.py
├── admin.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── instance/
│   └── .gitkeep
├── static/
│   ├── css/app.css
│   └── js/app.js
├── templates/
│   ├── base.html
│   ├── auth/
│   ├── medicines/
│   └── admin/
└── tests/
    ├── test_auth.py
    ├── test_medicines.py
    └── test_admin.py
```

## 8. Route Definitions

| # | Method | Path | Description | Request Body | Response Body | Status Codes |
|---|--------|------|-------------|-------------|--------------|--------------|
| 1 | GET | `/` | Redirect signed-in users to dashboard; otherwise show account access. | — | HTML redirect/page | 200, 302 |
| 2 | GET, POST | `/register` | Validate and create a user with a hashed password. | email, password, confirmation | HTML form/result | 200, 302, 400, 409 |
| 3 | GET, POST | `/login` | Authenticate a user and start a session. | email, password | HTML form/result | 200, 302, 401 |
| 4 | POST | `/logout` | End the current user session. | CSRF token | HTML redirect | 302 |
| 5 | GET | `/dashboard` | Show recent searches and medicine lookup entry point. | — | HTML page | 200, 302 |
| 6 | GET | `/medicines` | Search medicine names and manufacturers; record per-user search history. | `q` query parameter | HTML results | 200, 302, 400 |
| 7 | GET | `/medicines/<id>` | Show medicine information and educational dosage details. | — | HTML detail page | 200, 302, 404 |
| 8 | GET, POST | `/compare` | Select exactly two catalog medicines and compare their fields. | `medicine_a`, `medicine_b` | HTML comparison | 200, 302, 400, 404 |
| 9 | GET | `/history` | Show only the signed-in user's search history. | — | HTML history page | 200, 302 |
| 10 | GET, POST | `/admin/login` | Authenticate an administrator separately from standard users. | email, password | HTML form/result | 200, 302, 401 |
| 11 | POST | `/admin/logout` | End the administrator session. | CSRF token | HTML redirect | 302 |
| 12 | GET | `/admin` | Show medicine-management overview. | — | HTML dashboard | 200, 302, 403 |
| 13 | GET, POST | `/admin/medicines/new` | Validate and create a medicine record. | medicine fields | HTML form/result | 200, 302, 400 |
| 14 | GET, POST | `/admin/medicines/<id>/edit` | Validate and update a medicine record. | medicine fields | HTML form/result | 200, 302, 400, 404 |
| 15 | POST | `/admin/medicines/<id>/delete` | Delete a medicine record with confirmation and CSRF protection. | CSRF token | HTML redirect | 302, 404 |
| 16 | GET | `/admin/users` | Show registered users without password hashes. | — | HTML user list | 200, 302, 403 |

## 9. Next Steps

1. After explicit plan approval, run **azure-project-scaffold** to create the local Flask/SQLite application described here; do not provision Azure resources.
2. Verify database initialization, seed data, authentication, user/admin authorization, search, comparison, and CRUD using the test suite.
3. Document virtual-environment setup, dependency installation, local startup, demo admin configuration, and the educational disclaimer in `README.md`.
4. Run the Flask app locally and confirm every navigation link and route resolves; Azure deployment is out of scope.