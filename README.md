# Vehicle Parking Management System

**Live demo:** [vehicleparkingapp.vercel.app](https://vehicleparkingapp.vercel.app/)

**Data note:** Parking lot and booking information shown on the deployed site is dummy/sample data.

This full-stack project provides a place for drivers to find parking and manage reservations, and for administrators to manage parking lots, spaces, and users. The Vue frontend communicates with a Flask JSON API, which stores application data in a relational database.

## What you can do

### Driver experience

- Register and sign in.
- Browse and search parking lots, review rates, and check spot availability.
- Book parking spaces and view booking details and history.
- Check in and check out of a booking; the app calculates the charge using the lot's hourly rate and parking duration.
- Update profile details, view a dashboard and summary, and download booking history.
- Use a simulated payment screen; no real payment gateway is connected.

### Administrator experience

- View an administration dashboard and parking summaries.
- Create, update, and delete parking lots and their spaces.
- Inspect parking spots and their occupancy.
- View registered users and summary charts.
- Download report summaries.

Admin access is configured privately using the backend's `ADMIN_EMAIL` and `ADMIN_PASSWORD` environment variables. Admin credentials are intentionally not published in this repository. Change any default or demo password before sharing a public deployment.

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

### Authentication and data

The database models are `User`, `ParkingLot`, `ParkingSpot`, `Booking`, and `ReserveParkingSpot`. A successful login returns a JWT that expires after one hour. The frontend stores the token for protected requests and checks the user's role when navigating to protected screens; the backend verifies JWTs on protected API routes.

### Celery, Redis, and MailHog status

These integrations are included in the project to demonstrate background work and local email testing:

- **Celery** runs reminder tasks in a worker process, while **Celery Beat** schedules them so a web request does not need to wait for the background job.
- **Redis** provides the Celery message broker/result backend and the Flask-Caching store. The cache is intended to reduce repeated database reads.
- **MailHog** accepts local SMTP messages so reminder emails can be inspected without sending real email.

In the current repository, the Celery, Redis cache, and MailHog code and dependency entries are commented out. They are not active in the standard deployment unless deliberately re-enabled. See [README_LOCAL_SETUP.md](./README_LOCAL_SETUP.md) for the full-stack local setup.

## Backend API

The backend currently defines **24 active Flask API routes**: 2 authentication routes, 14 driver/parking routes, and 8 administrator routes. The count excludes a legacy route that is commented out.

<details>
<summary>API endpoint inventory</summary>

**Authentication (2)**

- `POST /register`
- `POST /login`

**Driver and parking (14)**

- `GET /parking_lots`
- `GET /parking_spot/<lot_id>/<spot_id>`
- `GET /view_lot/<lot_id>`
- `POST /book_slot/<lot_id>`
- `PATCH /cancel_booking/<booking_id>`
- `PATCH /booking_status/<booking_id>`
- `GET /user_profile`
- `PATCH /edit_user_profile`
- `GET /user_bookings`
- `GET /user_summary`
- `GET /user/booking-details/<id>`
- `POST /user/check_in/<booking_id>`
- `POST /user/check_out/<booking_id>`
- `GET /user/_cost/<booking_id>`

**Administrator (8)**

- `GET /admin/count_users`
- `POST /admin/create_lots`
- `PUT /admin/update_lots/<lot_id>`
- `DELETE /admin/delete_lots/<lot_id>`
- `GET /admin/users`
- `GET /admin/all_spot/<lot_id>`
- `GET /admin/parking_lots/<lot_id>`
- `GET /admin/stats`

</details>

## Deployment

The frontend is deployed at [Vercel](https://vehicleparkingapp.vercel.app/), and the Flask API is hosted separately on Render. The frontend API origin is supplied through `VITE_API_BASE_URL`; the backend receives database and signing secrets through environment variables. Docker is not required for this setup.

## Local development

For prerequisites and step-by-step instructions for the Vue app, Flask API, PostgreSQL/SQLite, Redis, Celery, and MailHog, see [README_LOCAL_SETUP.md](./README_LOCAL_SETUP.md).
