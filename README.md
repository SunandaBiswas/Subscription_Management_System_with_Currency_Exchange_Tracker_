# Subscription Management System with Currency Exchange Tracker

## Overview

A Django-based application that enables user subscription management with integrated currency exchange tracking. Features include REST APIs (DRF), background exchange rate logging via Celery/Redis, Django Admin, and a Bootstrap-powered public frontend.
Designed to showcase Django MVT, REST, Celery, DB transactions, and API integration.

---

## Features

* **Django REST APIs**: subscribe, list, cancel subscriptions; live exchange rate lookup
* **Celery + Redis**: scheduled background fetch & log of USD/BDT rates
* **Bootstrap Frontend**: public table of all user subscriptions (no login required)
* **Django Admin**: CRUD for plans, subscriptions, exchange logs
* **Token Authentication** for secure API access

---

## Local Setup Steps

### 1. Clone & Enter the Project Directory

```bash
git clone <your-repo-url>
cd <project-directory>
```

### 2. Create & Activate Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser (for Django Admin)

```bash
python manage.py createsuperuser
```

### 6. Start Django Server

```bash
python manage.py runserver 0.0.0.0:8000
```

Now visit:

* Django Admin: [http://localhost:8000/admin/](http://localhost:8000/admin/)
* Public Subscriptions Table: [http://localhost:8000/api/all/](http://localhost:8000/api/all/)

---

## Celery & Redis Setup (Background Exchange Logging)

### 1. Start Redis (using Docker):

```bash
docker run -d -p 6379:6379 redis
```

### 2. Start Celery (worker + beat):

```bash
celery -A subscription_manager worker --beat --loglevel=info
```

Celery will fetch USD/BDT rates every hour and log them to `ExchangeRateLog`.

*You can also trigger a fetch manually in Django shell:*

```python
python manage.py shell
>>> from subscriptions.tasks import fetch_usd_bdt_rate
>>> fetch_usd_bdt_rate()
```

---

## Docker Usage

The project includes full Docker and Docker Compose support.

### 1. Build and Start All Services

```bash
docker-compose up --build
```

This will start:

* Django app (web)
* Celery worker
* Redis (for Celery broker)
* (Optional: add MySQL service in docker-compose for production)

**Note:**

* If you get "port is already allocated" errors, stop any existing containers or processes on port 6379 (Redis) or 8000 (Django).
* You can check running containers with:
  `docker ps`
* Stop all with:
  `docker stop $(docker ps -q)`

---

## How to Run Celery (via Docker Compose)

Celery worker and beat are already included in the Docker Compose setup.
If running locally (not Docker), see [Celery & Redis Setup](#celery--redis-setup-background-exchange-logging).

---

## API Endpoints (Token Authentication Required)

| Endpoint            | Method | Description                        |
| ------------------- | ------ | ---------------------------------- |
| /api/subscribe/     | POST   | Subscribe to a plan (plan\_id)     |
| /api/subscriptions/ | GET    | List subscriptions of user         |
| /api/cancel/        | POST   | Cancel a subscription (id)         |
| /api/exchange-rate/ | GET    | Get latest USD → BDT exchange rate |

### Example: Subscribe to a Plan

```bash
curl -H "Authorization: Token <token>" \
     -X POST http://localhost:8000/api/subscribe/ \
     -d "plan_id=1"
```

### Example: List User Subscriptions

```bash
curl -H "Authorization: Token <token>" \
     http://localhost:8000/api/subscriptions/
```

### Example: Get Live Exchange Rate

```bash
curl -H "Authorization: Token <token>" \
     "http://localhost:8000/api/exchange-rate/?base=USD&target=BDT"
```

---

## Django Admin

* `/admin/` for staff: manage plans, subscriptions, and view logs.
* Add/edit/delete plans
* View user subscriptions
* View all exchange logs

---

## Public Frontend (Bootstrap Table)

* `/api/all/` (public): Table of all users & subscriptions (no login required)

  * Columns: Username, Plan, Start Date, End Date, Status

---

## Known Behavior / FAQ

**Q: Why does the root URL (`/`) show 404?**
A: This is expected! The root path is intentionally left unmapped. All functionality is available at `/admin/`, `/api/`, and `/api/all/` as described above.

---

## Notes

* For Codespaces: Ensure port 8000 is set to **Public**.
* SQLite is used for development; swap for MySQL in production if needed.
* All code, migrations, and templates are included.
* API responses are structured JSON. See above for endpoint details.

---

## Author

Sunanda Biswas

---
