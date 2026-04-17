# FestivalOS — Dynamic Event Scheduling & Conflict Resolution

A web application for **large-scale festival operations**: event and venue management, participant registration, **constraint-aware scheduling**, **conflict detection**, and **machine-learning–assisted** priority scoring and slot recommendations. The interface is split into a **public landing page**, an **admin console** (sidebar layout), and a **user portal** for attendees and staff roles.

**Stack:** Python 3.10+, Flask, SQLAlchemy (SQLite), Flask-Login, Flask-WTF (CSRF), scikit-learn (ML), ReportLab (PDF exports), Bootstrap 5.

---

## Table of contents

- [Features — Admin](#features--admin)
- [Features — User](#features--user)
- [Features — Authentication & public](#features--authentication--public)
- [How to run](#how-to-run)
- [Demo accounts (after seeding)](#demo-accounts-after-seeding)
- [Project layout](#project-layout)
- [Notes](#notes)

---

## Features — Admin

Administrators (`admin`, `super_admin`) sign in and use the console under **`/admin`** (professional sidebar navigation).

| Area | Functionality |
|------|----------------|
| **Dashboard** | Counts for users, events, venues, resources; today’s events; pending registrations; open vs resolved conflicts; high-priority events; recent schedule versions. |
| **Profile** | View/edit name, phone, bio; upload profile picture. |
| **Users** | List/search (name, email, festival role); add user manually; edit roles (`attendee`, `volunteer`, `performer`, `coordinator`, `admin`), festival role, permissions (schedule access, resource requests), active flag; delete user; view participation history (registrations). |
| **Venues** | CRUD; capacity, type (indoor/outdoor/mixed), sound limit, equipment notes, daily availability window, maintenance notes, active flag. |
| **Resources** | CRUD by category; total/available quantity; reusable vs blocked; ties to events via allocations (seed/data model). |
| **Events** | CRUD with category, venue, coordinator, date/time, duration, participant limit, priority, status (draft/published/pending/active/completed/cancelled), age hints, buffer, manual approval, lock editing; search/filter; **clone** event; **participants** list; approve/reject registrations when pending. |
| **Schedules** | Schedule **versions** (name, state: draft/final/published); **manual slots** (event, venue, date, time); **auto-generate** slots using ML recommendations; **detect conflicts** on a version; **lock** version; remove individual slots. |
| **Conflicts** | List conflict records (type, severity, events, resolved); mark resolved. |
| **ML Studio** | Train/retrain RandomForest model on event data; view training logs; **rank events** by learned priority score with confidence-style output. |
| **Notifications** | Broadcast to all users or attendees-only; view recent notification history; templates stored in DB (seed includes samples). |
| **Feedback** | Review user feedback (rating, complaint flag); mark resolved. |
| **Attendance** | Filter by event; set present/absent per registration; optional lock (via posted fields). |
| **Reports** | Export **events CSV**; **events PDF**; **SQLite database backup** (copy of `festival.db`). |
| **Super admin** (role `super_admin` only) | Create additional admin accounts; list admins; toggle admin active state; **system settings** key/value; view **admin activity log**. |

**Security & ops:** CSRF on forms; login attempt lockout after repeated failures; role-based access to admin routes; optional admin activity logging on key actions.

---

## Features — User

Non-admin roles (e.g. `attendee`, `volunteer`, `performer`, `coordinator`) use the portal under **`/user`** after login.

| Area | Functionality |
|------|----------------|
| **Dashboard** | Summary of registrations, upcoming registered events, recent notifications. |
| **Browse events** | Search published/active/pending events; open **event detail** (description, venue, timings). |
| **Registration** | Register for an event; auto **waiting list** when full; **cancel** registration. |
| **My registrations** | List all registrations with status and links to events. |
| **Personal schedule** | Time slots for events you registered for (from schedule slots). |
| **Festival schedule** | Public timetable (prefers a **published** schedule version, else latest). |
| **My conflicts** | Conflicts whose events match your registrations. |
| **Scheduling preferences** | Free-text notes applied across your registrations (for scheduling input). |
| **Resource requests** | Request resources (quantity, optional linked event) if your account allows; view request status/history. |
| **Notifications** | In-app list; mark read; delete. |
| **Notification preferences** | Toggles for event updates, schedule changes, reminders (stored per user). |
| **Feedback** | Submit rating/comment per event or general; optional complaint flag; view history. |
| **Attendance** | View attendance status for your registrations (when recorded by admin). |
| **Profile & account** | Edit profile; profile picture; **change password**; **request account deletion** (notification to self for follow-up). |
| **Export** | Download **personal registrations CSV** (`/user/reports/me.csv`). |

---

## Features — Authentication & public

| Area | Functionality |
|------|----------------|
| **Landing page** (`/`) | Marketing-style hero, feature highlights, calls to action. |
| **Register** | Name, email, username, phone, password, festival role selection; account active after registration (verification flag set in seed flow). |
| **Login** | Email **or** username + password; redirects to `/admin` or `/user` by role. |
| **Logout** | Ends session. |
| **Change password** | `/auth/password` (for any logged-in user). |
| **Forgot password** | Request code by email; **reset** with code + new password (demo shows code in flash message). |

---

## How to run

### Prerequisites

- **Python 3.10+** (3.12 recommended)
- **pip**

### 1. Clone or open the project folder

```bash
cd "path/to/AI-Based Dynamic Event Scheduling and Conflict Resolution System for Large-Scale Festivals"
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
```

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize data (optional but recommended)

The first import of `run.py` creates database tables. To load **demo users, venues, events, resources, registrations, and a draft schedule**, run:

```bash
python seed.py
```

> **Warning:** `seed.py` runs `drop_all()` then recreates tables and inserts sample data. **Do not run this on a production database** you care about.

### 5. Start the development server

```bash
python run.py
```

Open a browser at **http://127.0.0.1:5000/** (or **http://localhost:5000/**).

---

## Demo accounts (after seeding)

| Role | Email | Password |
|------|--------|----------|
| Super admin | `super@fest.local` | `Super123!` |
| Admin | `admin@fest.local` | `Admin123!` |
| Coordinator | `coord@fest.local` | `Coord123!` |
| Performer | `performer@fest.local` | `User12345!` |
| Volunteer | `volunteer@fest.local` | `User12345!` |
| Attendees | `guest1@fest.local`, `guest2@fest.local`, `guest3@fest.local` | `User12345!` |

- After login, **admins** are sent to **`/admin`**.
- **Non-admin** users are sent to **`/user`**.

---

## Project layout

```
├── run.py              # App entry; creates tables on import; runs dev server when executed
├── seed.py             # Resets DB and inserts sample data (8 users, 8 venues, 8 events, etc.)
├── config.py           # Configuration (SQLite path, uploads, session)
├── requirements.txt    # Python dependencies
├── festival.db         # SQLite file (created after first run / seed)
├── app/
│   ├── __init__.py     # Flask app factory, extensions (db, CSRF, login)
│   ├── models.py       # SQLAlchemy models
│   ├── forms.py        # WTForms definitions
│   ├── decorators.py   # @admin_required, @super_admin_required, @user_required
│   ├── conflicts.py    # Schedule conflict detection
│   ├── blueprints/     # main, auth, admin, user_portal
│   ├── ml/scheduling.py # ML training, scoring, slot recommendation
│   ├── services/notifications.py
│   ├── templates/      # Jinja2 HTML (landing, auth, admin, user)
│   └── static/         # CSS, uploads
```

---

## Notes

- **Database:** Default SQLite URL is `sqlite:///.../festival.db` (see `config.py`). Override with environment variable `DATABASE_URL` if needed.
- **Secret key:** Set `SECRET_KEY` in production; the repo default is for development only.
- **Uploads:** Profile images are stored under `app/static/uploads/` (created automatically).
- **Production:** Use a production WSGI server (e.g. Gunicorn) and HTTPS; review CSRF, sessions, and password policies for your deployment.

---

© FestivalOS — Dynamic scheduling and conflict intelligence for large-scale festivals.
