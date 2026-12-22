# Vehicle Parking Management System

**Live Demo:** [https://vehicleparkingapp.vercel.app/](https://vehicleparkingapp.vercel.app/)

**Data Note:** Parking lot and booking information shown on the deployed site is dummy/sample data.

This full-stack project provides a platform for drivers to find parking and manage reservations, and for administrators to manage parking lots, spaces, and users. The Vue frontend communicates with a Flask JSON API, which stores application data in a relational database.

## Demo Login Credentials

You can use the following credentials to explore the deployed application.

### Administrator Login

| Field | Credentials |
|---|---|
| Email | `admin@gmail.com` |
| Password | `admin` |
| Role | Administrator |

Use these credentials on the Login page to access the administrator dashboard and test administrative features.

### User Login

There is no predefined demo user account.

To test the driver/user features:

1. Open the live application.
2. Click **Sign Up**.
3. Register a new user account.
4. Log in using your registered email and password.
5. Explore the driver dashboard and other available features.

**Note:** These administrator credentials are published for demonstration and testing purposes only. Change the default password before using the application in a production environment.

## What You Can Do

### Driver Experience

- Register and sign in.
- Browse and search parking lots, review rates, and check spot availability.
- Book parking spaces and view booking details and history.
- Check in and check out of a booking; the app calculates the charge using the lot's hourly rate and parking duration.
- Update profile details, view a dashboard and summary, and download booking history.
- Use a simulated payment screen; no real payment gateway is connected.

### Administrator Experience

- View an administration dashboard and parking summaries.
- Create, update, and delete parking lots and their spaces.
- Inspect parking spots and their occupancy.
- View registered users and summary charts.
- Download report summaries.

Admin access is configured using the backend's `ADMIN_EMAIL` and `ADMIN_PASSWORD` environment variables.

## Technology

| Area | Technology | Purpose |
|---|---|---|
| Frontend | Vue 3, Vite, Bootstrap | Builds the responsive single-page app and its driver and administrator views. |
| API calls and reports | Axios, Fetch, Chart.js, jsPDF | Calls the backend, displays summary charts, and creates PDF downloads. |
| Backend | Python, Flask, Flask-CORS | Serves the JSON API and allows the separate frontend origin to call it. |
| Database | Flask-SQLAlchemy, SQLite, PostgreSQL | SQLAlchemy models users, lots, spots, bookings, and reserved spots. SQLite is the local default; PostgreSQL is selected through `DATABASE_URL`. |
| Authentication | Flask-JWT-Extended, Werkzeug password hashing | Login returns a signed JWT; password hashes are stored instead of plain-text passwords. |
| Background jobs | Celery and Celery Beat | Intended to run scheduled reminder work outside a web request. |
| Broker, results, and cache | Redis and Flask-Caching | Redis is configured as Celery's broker/result backend and as the cache store for repeat reads. |
| Local email testing | MailHog | Captures development email sent over local SMTP instead of delivering it to real inboxes. |
| Hosting | Vercel and Render | Vercel serves the Vue frontend; Render runs the Flask API. The API uses a PostgreSQL connection configured by environment variable. |

### Authentication and Data

The database models are `User`, `ParkingLot`, `ParkingSpot`, `Booking`, and `ReserveParkingSpot`.

A successful login returns a JWT that expires after one hour. The frontend stores the token for protected requests and checks the user's role when navigating to protected screens; the backend verifies JWTs on protected API routes.

### Celery, Redis, and MailHog Status

These integrations are included in the project to demonstrate background work and local email testing:

- **Celery** runs reminder tasks in a worker process, while **Celery Beat** schedules them so a web request does not need to wait for the background job.
- **Redis** provides the Celery message broker/result backend and the Flask-Caching store. The cache is intended to reduce repeated database reads.
- **MailHog** accepts local SMTP messages so reminder emails can be inspected without sending real email.

In the current repository, the Celery, Redis cache, and MailHog code and dependency entries are commented out. They are not active in the standard deployment unless deliberately re-enabled.

See [README_LOCAL_SETUP.md](./README_LOCAL_SETUP.md) for the full-stack local setup.

## Backend API

The backend currently defines **24 active Flask API routes**:

- 2 authentication routes
- 14 driver/parking routes
- 8 administrator routes

## Deployment

The frontend is deployed on Vercel, and the Flask API is hosted separately on Render.

- **Frontend:** [https://vehicleparkingapp.vercel.app/](https://vehicleparkingapp.vercel.app/)
- **Backend:** Render-hosted Flask REST API
- **Database:** PostgreSQL hosted on Neon

## Local Development

For prerequisites and step-by-step instructions for the Vue app, Flask API, PostgreSQL/SQLite, Redis, Celery, and MailHog, see [README_LOCAL_SETUP.md](./README_LOCAL_SETUP.md).