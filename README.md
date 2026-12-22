# Vehicle Parking Management App

Vehicle Parking Management App is a full-stack parking reservation system built for the IITM MAD-II project. Drivers can find parking lots and manage bookings, while administrators manage lots, parking spots, and users.

## Features

- Register and sign in as a driver; update profile details.
- Browse and search parking lots and check spot availability.
- Book parking spots, view booking history, and check in or out.
- Calculate parking charges from check-in and check-out times.
- Administer parking lots and spots, view registered users, and review occupancy summaries.
- Optional scheduled booking reminders by email when Celery, Redis, and MailHog are enabled.

## Technology

- **Frontend:** Vue 3, Vite, Bootstrap, Axios
- **Backend:** Python, Flask, Flask-SQLAlchemy, Flask-JWT-Extended
- **Database:** SQLite by default; PostgreSQL when `DATABASE_URL` is configured
- **Background jobs and cache:** Celery, Celery Beat, and Redis
- **Local email testing:** MailHog

> **Current checkout:** The Celery, Redis, caching, and MailHog integration code and dependency entries are retained but commented out. The basic Flask/Vue app can run without those services. To run the complete stack, first uncomment the integration code and dependency entries listed in [Enabling the complete local stack](#enabling-the-complete-local-stack).

## Run the app locally

The commands below are for Ubuntu or WSL. Use separate terminals for the backend and frontend.

### 1. Configure the backend

From the project directory:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The app uses SQLite by default. To use PostgreSQL, copy `backend/.env.example` to `backend/.env` and set `DATABASE_URL` to a valid PostgreSQL connection string. Do not leave the example placeholder URL in place. You can also set both `ADMIN_EMAIL` and `ADMIN_PASSWORD` in this file to create or update the administrator account at app startup. Keep `.env` private and never commit it.

Start the Flask development server:

```bash
python main.py
```

### 2. Start the frontend

In another terminal, from the project directory:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL printed by Vite (normally `http://localhost:5173`).

## Enabling the complete local stack

The integrations below will **not** start from this checkout until their commented-out code and package entries are uncommented:

- Celery setup and periodic scheduling: `backend/main.py`, `backend/app/config/celeryConfig.py`, and `backend/app/utils/celery_worker.py`
- Reminder task and email sender: `backend/app/utils/task.py` and `backend/app/utils/mail_service.py`
- Redis caching: `backend/app/app.py`, `backend/app/cache.py`, `backend/app/config/config.py`, and `backend/app/resources/parkinglot/user_operations.py`
- Celery, Redis, and Flask-Caching dependencies: `backend/requirements.txt`

After re-enabling those sections, reinstall the backend requirements, then run each service in its own terminal:

1. **Redis** — install Redis for your OS, then start it. In WSL/Ubuntu:

   ```bash
   sudo service redis-server start
   redis-cli ping
   ```

   Redis should respond with `PONG`.

2. **MailHog** — install and start MailHog:

   ```bash
   MailHog
   ```

   The app sends development email through SMTP at `localhost:1025`. View captured messages at `http://localhost:8025`.

3. **Celery worker** — from `backend`, with the backend virtual environment activated:

   ```bash
   celery -A main.celery_app worker --loglevel=info
   ```

4. **Celery Beat scheduler** — in another `backend` terminal:

   ```bash
   celery -A main.celery_app beat --loglevel=info
   ```

5. Start the Flask backend and Vue frontend using the steps above. Keep Redis, MailHog, the worker, the scheduler, and both app servers running while using the complete stack.
