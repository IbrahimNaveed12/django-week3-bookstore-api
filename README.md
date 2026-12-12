# Bookstore REST API

A Django 5.2 bookstore application featuring a Bootstrap 5 website for browsing and managing books alongside a Django REST Framework (DRF) API with JWT authentication, PostgreSQL support, Swagger documentation, and Postman tests.

## Features

- Public book catalogue with title search (`?q=`) and detail pages
- User signup, login, and POST-only logout
- Login-protected book creation, editing, deletion (class-based views), and stock dashboard
- Optional book cover image uploads
- DRF `ModelViewSet` API (`/api/books/`) with `IsAuthenticatedOrReadOnly` permissions
- JWT login and token refresh (`/api/token/`, `/api/token/refresh/`) plus `/api/me/`
- Interactive Swagger UI (`/api/docs/`) and OpenAPI schema (`/api/schema/`)
- Automated unit/API tests and a Postman v2.1 collection

## Tech Stack

- Requires Python 3.12+
- Django 5.2 (LTS)
- Django REST Framework & `djangorestframework-simplejwt`
- `drf-spectacular` (OpenAPI 3 / Swagger UI)
- PostgreSQL (`psycopg2-binary`)
- Pillow & `python-dotenv`
- Bootstrap 5.3

## Quick Start

### Windows (PowerShell)

```powershell
git clone https://github.com/IbrahimNaveed12/django-week3-bookstore-api.git
cd django-week3-bookstore-api
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env with your PostgreSQL password and SECRET_KEY
# Create the 'bookstore' database in PostgreSQL
python manage.py migrate
python manage.py loaddata sample_books
python manage.py createsuperuser
python manage.py runserver
```

### Mac / Linux

```bash
git clone https://github.com/IbrahimNaveed12/django-week3-bookstore-api.git
cd django-week3-bookstore-api
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your PostgreSQL password and SECRET_KEY
# Create the 'bookstore' database in PostgreSQL
python manage.py migrate
python manage.py loaddata sample_books
python manage.py createsuperuser
python manage.py runserver
```

## Deploy on Vercel

Vercel detects Django from `manage.py` and uses `bookstore.wsgi.application`, configured by `WSGI_APPLICATION`. The `.python-version` file pins Python 3.12, and Vercel collects static files during the build because `STATIC_ROOT` is configured.

In the Vercel project's Production environment, set:

- `SECRET_KEY` to a unique Django secret; do not commit it.
- `DEBUG=False`
- `USE_SQLITE=False`
- `DATABASE_URL` to the connection URL for a PostgreSQL database reachable from Vercel. Include the SSL mode required by the database provider, commonly `sslmode=require`. Alternatively, configure the `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` variables; use `DB_SSLMODE` if required.

Vercel's `VERCEL_URL` is added to Django's allowed hosts and CSRF trusted origins automatically. For a custom domain, set `ALLOWED_HOSTS` to its hostname and `CSRF_TRUSTED_ORIGINS` to its full HTTPS origin, for example `https://books.example.com`.

Run `python manage.py migrate` against the production database before serving requests. Vercel function storage is ephemeral, so uploaded media files are not durable; use external object storage before relying on cover uploads in production.

## URLs

| Area | URL | Description |
|---|---|---|
| Website | `/` | Redirects to `/books/` |
| Website | `/books/` | Public book list and search |
| Website | `/books/new/` | Add a book (login required) |
| Website | `/dashboard/` | Stock summary (login required) |
| Auth | `/accounts/signup/` | Create an account |
| Auth | `/accounts/login/` | Log in |
| API | `/api/token/` | Obtain JWT access & refresh tokens |
| API | `/api/token/refresh/` | Refresh access token |
| API | `/api/books/` | List or create books |
| API | `/api/me/` | Current authenticated user |
| Docs | `/api/docs/` | Swagger UI |

## Quick API Example

```bash
# 1. Obtain a JWT access token
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "YOUR_USERNAME", "password": "YOUR_PASSWORD"}'

# 2. Create a book using the access token
curl -X POST http://127.0.0.1:8000/api/books/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{"title": "Clean Code", "author": "Robert C. Martin", "price": "39.99", "stock": 12}'
```

## Documentation

- [Product Requirements Document](docs/PRD.md)
- [Technical Documentation](docs/DOCUMENTATION.md)
- [API Testing Guide](docs/API_TESTING.md)

## Screenshots

- [Book List (Desktop)](screenshots/book_list.png)
- [Book List (Mobile)](screenshots/mobile_list.png)
- [Book Detail](screenshots/book_detail.png)
- [Add / Edit Book Form](screenshots/book_form.png)
- [Dashboard](screenshots/dashboard.png)
- [Login](screenshots/login.png)
- [Sign Up](screenshots/signup.png)
- [Django Admin](screenshots/admin.png)
- [DRF Browsable API](screenshots/browsable_api.png)
- [Swagger UI](screenshots/swagger_docs.png)

Built during the Jamwah Studios Django Remote Internship, instructor: Jamshed Ali.
