# Local Development Setup

This guide covers running the Vehicle Parking Management System locally, including the intended Redis, Celery, and MailHog services.

> **Important:** In the current checkout, the Celery, Redis cache, and MailHog integration code and package entries are commented out. The basic Flask/Vue app runs without them. To run the complete stack, uncomment the existing integration code and dependencies listed below first. This guide documents that setup; it does not change or automatically enable source code.

## Requirements

- Ubuntu or WSL (recommended; use Linux/WSL for Celery workers rather than native Windows)
- Python 3.12 or later and `venv`
- Node.js and npm
- Redis server
- MailHog
- Git

No Docker is required.

## 1. Get the project

```bash
git clone <your-repository-url>
cd MAD-2-VEHICLE-PARKING-APP
```

If you already have the project, open a terminal at its root directory.

## 2. Re-enable the complete stack

Uncomment the existing code in these files before starting the associated services:

- `backend/main.py` — Celery application initialization and periodic scheduling
- `backend/app/config/celeryConfig.py` and `backend/app/utils/celery_worker.py` — Celery and Redis worker configuration
- `backend/app/utils/task.py` and `backend/app/utils/mail_service.py` — reminder task and local SMTP sender
- `backend/app/app.py`, `backend/app/cache.py`, `backend/app/config/config.py`, and `backend/app/resources/parkinglot/user_operations.py` — Redis-backed cache setup and use
- `backend/requirements.txt` — uncomment the `celery`, `Flask-Caching`, and `redis` package entries

Uncomment the complete related blocks, including imports and call sites. Re-enabling only the terminal commands is not enough: for example, the Celery CLI needs `celery_app` to be initialized in `backend/main.py`.

## 3. Configure the backend environment

Copy the example environment file:

```bash
cp backend/.env.example backend/.env
```

Edit `backend/.env`:

- For the default SQLite database, comment out or remove the example `DATABASE_URL` line. The sample PostgreSQL URL is a placeholder and will not work unchanged.
- For PostgreSQL, replace `DATABASE_URL` with a valid connection string.
- Replace `SECRET_KEY` and `JWT_SECRET_KEY` with different random values.
- Set both `ADMIN_EMAIL` and `ADMIN_PASSWORD` to create or update a local administrator on startup, or leave both unset.

Keep `.env` private and never commit it. The app creates missing tables at startup; it does not migrate or copy data from another database.

## 4. Set up Python

From the project root:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If you installed dependencies before re-enabling the integrations, run `pip install -r requirements.txt` again. Keep the virtual environment activated in each backend terminal.

## 5. Start Redis

For Ubuntu/WSL, install and start Redis:

```bash
sudo apt update
sudo apt install redis-server
sudo service redis-server start
redis-cli ping
```

Redis should respond with `PONG`. The local configuration connects to Redis on `localhost:6379`, using separate Redis database numbers for caching and the Celery broker/result backend.

## 6. Start MailHog

Download a MailHog release for your operating system from the [MailHog releases page](https://github.com/mailhog/MailHog/releases), then run the executable in a separate terminal:

```bash
MailHog
```

The development mail sender uses SMTP at `localhost:1025`. View captured messages at `http://localhost:8025`. MailHog catches messages for inspection; it does not deliver them to real inboxes.

## 7. Run the Flask API

In a new terminal at the project root:

```bash
cd backend
source .venv/bin/activate
python main.py
```

The API listens at `http://127.0.0.1:5000`.

## 8. Run the Celery worker and scheduler

Keep the API running. In another terminal, start the worker:

```bash
cd backend
source .venv/bin/activate
celery -A main.celery_app worker --loglevel=info
```

In a separate terminal, start Celery Beat:

```bash
cd backend
source .venv/bin/activate
celery -A main.celery_app beat --loglevel=info
```

The worker executes background tasks; Beat schedules the reminder task. The current schedule runs every 30 seconds, so it can send repeated reminders during testing. Change the schedule before using real email or leaving these services running. Keep Redis, MailHog, Flask, the Celery worker, and Beat running together.

## 9. Run the Vue frontend

In another terminal at the project root:

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

The example frontend environment points to the local API at `http://127.0.0.1:5000`. Open the Vite URL printed in the terminal, normally `http://localhost:5173`.

## Try the app

- Register a driver account, browse lots, and create a booking.
- Use the driver dashboard and booking details to view history, check in/out, and see the calculated charge.
- Sign in with an administrator account configured through `ADMIN_EMAIL` and `ADMIN_PASSWORD` to manage lots, users, and summaries.
- When the full integrations are enabled, check the reminder email in the MailHog web interface.

## Troubleshooting

- **Database connection error:** Remove the sample `DATABASE_URL` to use SQLite, or replace it with a valid PostgreSQL connection string.
- **Celery cannot find `celery_app`:** Re-enable the Celery initialization in `backend/main.py` and reinstall the requirements.
- **Redis connection refused:** Start Redis and confirm `redis-cli ping` returns `PONG`.
- **Email connection refused:** Start MailHog and confirm it is listening on SMTP port `1025`.
- **Frontend cannot reach Flask:** Check `frontend/.env` has the correct `VITE_API_BASE_URL`, then restart Vite.
