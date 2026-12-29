# Eventra

Eventra is a Django event marketplace for event discovery, organizer tools, bookings, Stripe Test Mode checkout, digital tickets, QR check-in, and administration. The repository is organized to match the requested project presentation while keeping the existing modular Django application intact.

## Repository layout

```text
Eventra/
+-- README.md
+-- docs/
¦   +-- 01-INTRODUCTION.md through 14-CONCLUSION-AND-FUTURE-SCOPE.md
¦   +-- openapi.yaml
¦   +-- diagrams/
¦   +-- screens/                 # GUI reference images
¦   +-- PRD.md, TRD.md, FLOW.md, DESIGN.md, SCHEMA.md, RULES.md, PLAN.md, TRACKER.md
+-- backend/
¦   +-- manage.py
¦   +-- requirements.txt
¦   +-- .env.example
¦   +-- src/
¦       +-- apps/                # Django apps and their routes, views, models, tests
¦       +-- config/              # Django settings, URLs, ASGI, and WSGI
+-- frontend/web/src/
¦   +-- pages/                   # Django templates
¦   +-- components/static/       # CSS, JavaScript, and image assets
+-- ml/                          # Reserved for future ML work, currently unused
```

The implementation is a server-rendered Django monolith. There is no separate TypeScript backend, React frontend, or machine-learning feature in the current project. The `ml/` folders are placeholders to preserve the requested presentation layout.

## Requirements

- Python 3.12 or newer
- PostgreSQL 16 or newer for the primary database
- Git
- Optional for local Stripe webhooks: [Stripe CLI](https://docs.stripe.com/stripe-cli)

## Local setup

From the repository root, create an environment and install the pinned backend dependencies.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
Copy-Item backend/.env.example .env
```

Set `DJANGO_SECRET_KEY` and the PostgreSQL credentials in `.env`. Generate a secret with:

```powershell
.\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Create a database role and database in PostgreSQL if needed.

```sql
CREATE ROLE eventra WITH LOGIN PASSWORD 'replace-with-a-strong-password';
CREATE DATABASE eventra OWNER eventra;
```

Apply migrations and start the application.

```powershell
.\.venv\Scripts\python.exe backend/manage.py check
.\.venv\Scripts\python.exe backend/manage.py migrate
.\.venv\Scripts\python.exe backend/manage.py runserver 127.0.0.1:8000
```

Open <http://127.0.0.1:8000/>. The Django admin is at `/admin/` and Eventra's role-aware admin dashboard is at `/admin/dashboard/`.

For a local demo using the included SQLite database, start the server with `DJANGO_SETTINGS_MODULE=config.demo_settings` set in the shell environment. Never commit the local `.env`, database, uploaded media, or production secrets.

## Stripe Test Mode

Configure `STRIPE_PUBLIC_KEY`, `STRIPE_SECRET_KEY`, and `STRIPE_WEBHOOK_SECRET` with Stripe test credentials in `.env`. For local webhook delivery, run `stripe listen --forward-to localhost:8000/payments/stripe/webhook/` in a second terminal and use its printed signing secret. See [Stripe Test Mode setup](docs/STRIPE_TEST_MODE.md). Live payment credentials are outside the project scope.

## Deployment

`render.yaml` describes the existing Render deployment. It installs `backend/requirements.txt`, runs Django static collection and migrations, and starts `config.wsgi:application` from `backend/src`. Configure the database, exact hostnames, HTTPS, Stripe test keys, and other secrets in the hosting provider's environment. User-uploaded media needs durable storage in production.

## Verification

```powershell
.\.venv\Scripts\python.exe backend/manage.py check
.\.venv\Scripts\python.exe backend/manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe backend/manage.py test --settings=config.test_settings
```
