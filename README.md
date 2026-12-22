# Vehicle Parking App - V2 
Vehicle Parking App for the IITM MAD-II Project.

This is a full-stack Vehicle Parking Management System that helps users book parking spots and allows admins to manage bookings, slots, and reports. It’s built using **Flask** for the backend and **Vue.js** for the frontend. Celery, Redis, and MailHog integration code is retained in the repository but currently commented out.

---

##  Tech Stack

- **Frontend:** Vue.js, Bootstrap
- **Backend:** Flask (Python)
- **Database:** SQLite locally; PostgreSQL when `DATABASE_URL` is configured
<!-- - **Task Queue:** Celery + Redis (currently disabled)
- **Email Service (for dev):** MailHog (currently disabled)
- **Others:** Redis for caching, Celery Beat for periodic jobs (currently disabled) -->

---

##  How to Run the Project (WSL Guide)

Follow the steps below to run the project locally in your **WSL (Ubuntu on Windows)** environment.

---

### ✅ Step 1: Backend Setup

For local development, copy `backend/.env.example` to `backend/.env`. Set `DATABASE_URL` to your Neon connection string, plus `ADMIN_EMAIL` and `ADMIN_PASSWORD` for the administrator account. When both admin values are set, the app creates or updates that admin account at startup, including updating the legacy `admin@gmail.com` account. The configured password is reapplied at every startup. Keep `backend/.env` private and do not commit it. If `DATABASE_URL` is unset, the app continues to use its local SQLite database.

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install required Python packages
pip install -r requirements.txt



# Move into the frontend directory if needed
cd frontend

# Install dependencies
npm install

# Start the frontend development server
npm run dev



# Make sure you're inside the backend directory
python3 main.py



# DISABLED: Start Redis in background (make sure it's installed)
# redis-server
#
# DISABLED: Celery Worker (for background tasks)
# celery -A main.celery_app worker --loglevel=info
#
# DISABLED: Celery Beat (for scheduled tasks)
# celery -A main.celery_app beat --loglevel=info
#
# DISABLED: Start MailHog (make sure it's installed)
# MailHog
#
# DISABLED: MailHog Web Interface
# http://localhost:8025
