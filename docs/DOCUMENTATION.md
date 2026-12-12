# Technical Documentation: Bookstore REST API

Purpose: Provides the architecture, setup guide, URL map, API reference, concept map, and troubleshooting guide for the Bookstore project.

## Overview

Bookstore is a Django 5.2 web application and REST API. It lets visitors browse books on a Bootstrap 5 website, lets logged-in users manage books and view a stock dashboard, and exposes a JWT-protected REST API with Swagger UI.

## Architecture

### Browser Request Flow

```mermaid
flowchart LR
    B[Browser] --> U[urls.py]
    U --> V[View / CBV]
    V --> M[Book Model / DB]
    M --> V
    V --> T[Django Template]
    T --> B
```

### API Request Flow

```mermaid
flowchart LR
    C[API Client] --> R[DefaultRouter / api_urls.py]
    R --> VS[BookViewSet]
    VS --> S[BookSerializer]
    S --> M[Book Model / DB]
    M --> S
    S --> C[JSON Response]
```

### JWT Login and Authorised Request

```mermaid
sequenceDiagram
    participant Client
    participant API as Bookstore API
    Client->>API: POST /api/token/ (username, password)
    API-->>Client: 200 OK (access, refresh)
    Client->>API: POST /api/books/ (Authorization: Bearer access)
    API-->>Client: 201 Created (book JSON)
```

## Project Structure

- `manage.py`: Django CLI entry point.
- `requirements.txt`: Frozen list of installed Python packages.
- `.env.example`: Template for environment variables (safe to commit).
- `.gitignore`: Excludes `venv/`, `.env`, `db.sqlite3`, `media/`, `__pycache__/`.
- `bookstore/settings.py`: Project settings, `.env` loading, DB switch, DRF, SimpleJWT, and Spectacular config.
- `bookstore/urls.py`: Root URL routing for admin, auth, JWT, Swagger, API, website, and media files.
- `books/models.py`: `Book` model (`title`, `author`, `price`, `stock`, `cover`, `created`).
- `books/admin.py`: `BookAdmin` configuration (`list_display`, `list_filter`, `search_fields`).
- `books/forms.py`: `BookForm` with Bootstrap classes and `clean_title` / `clean_price` validation.
- `books/views.py`: Website views (`home`, `BookListView`, `BookDetailView`, `BookCreateView`, `BookUpdateView`, `BookDeleteView`, `dashboard`).
- `books/urls.py`: Website URL routes.
- `books/serializers.py`: `BookSerializer` and `UserSerializer`.
- `books/viewsets.py`: `BookViewSet` and `MeView`.
- `books/api_urls.py`: DRF `DefaultRouter` and `/api/me/` route.
- `books/tests.py`: Automated `TestCase` and `APITestCase` suite.
- `books/fixtures/sample_books.json`: 6 sample books for quick loading.
- `books/static/css/style.css` & `books/static/images/logo.svg`: Custom styling and logo.
- `accounts/views.py` & `accounts/urls.py`: User signup view and route.
- `templates/`: `base.html`, `dashboard.html`, `registration/`, and `books/` templates.
- `postman/Bookstore_API.postman_collection.json`: Postman v2.1 test collection.
- `docs/`: Project documentation (`PRD.md`, `DOCUMENTATION.md`, `API_TESTING.md`, `table_sketch.md`, `orm_shell_practice.md`).

## Setup from a Clean Clone

### Windows (PowerShell)

```powershell
git clone https://github.com/IbrahimNaveed12/django-week3-bookstore-api.git
cd django-week3-bookstore-api
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env with your PostgreSQL password and a SECRET_KEY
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
# Edit .env with your PostgreSQL password and a SECRET_KEY
python manage.py migrate
python manage.py loaddata sample_books
python manage.py createsuperuser
python manage.py runserver
```

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `SECRET_KEY` | required in `.env` | Django cryptographic signing key |
| `DEBUG` | `False` when unset | Enables debug mode (`True` or `False`); keep it `False` in production |
| `DATABASE_URL` | unset | Optional PostgreSQL connection URL; takes precedence over `DB_*` values unless SQLite mode is explicitly enabled |
| `DB_NAME` | `bookstore` | PostgreSQL database name |
| `DB_USER` | `postgres` | PostgreSQL username |
| `DB_PASSWORD` | empty | PostgreSQL user password (never commit) |
| `DB_HOST` | `localhost` | Database host |
| `DB_PORT` | `5432` | Database port |
| `DB_SSLMODE` | unset | Optional PostgreSQL SSL mode for `DB_*` configuration |
| `USE_SQLITE` | `False` | Set `True` only as a local fallback without PostgreSQL |
| `ALLOWED_HOSTS` | `127.0.0.1,localhost` | Optional comma-separated Django hostnames; Vercel deployment hostnames are added automatically |
| `CSRF_TRUSTED_ORIGINS` | unset | Optional comma-separated origins including scheme, e.g. `https://books.example.com` |

## Database

1. Install PostgreSQL 14+ and ensure the service is running on port `5432`.
2. Create the database:
   ```sql
   CREATE DATABASE bookstore;
   ```
3. Set `USE_SQLITE=False` and fill `DB_PASSWORD` in `.env`.
4. Run `python manage.py migrate` and optionally `python manage.py loaddata sample_books`.

## Vercel deployment

Vercel detects `manage.py` and uses `bookstore.wsgi.application`, configured by `WSGI_APPLICATION`. The `.python-version` file pins Python 3.12. Set `SECRET_KEY`, `DEBUG=False`, and `USE_SQLITE=False` in the Vercel Production environment. Configure either `DATABASE_URL` for the managed PostgreSQL URL or the individual `DB_*` variables; the database must accept connections from Vercel and use the SSL settings required by its provider. Add any custom domain to `ALLOWED_HOSTS` and its HTTPS origin to `CSRF_TRUSTED_ORIGINS`. The Vercel-provided deployment hostname is handled automatically.

`STATIC_ROOT` is configured so Vercel can collect and serve static assets. Run migrations against the production database before deploying requests. The function filesystem is ephemeral; uploaded media needs external object storage for persistence.

## Data Model

`Book` (`books_book` table):
- `id`: BigAutoField (PK)
- `title`: CharField(200)
- `author`: CharField(100)
- `price`: DecimalField(8, 2)
- `stock`: PositiveIntegerField(default=0)
- `cover`: ImageField(upload_to='covers/', blank=True)
- `created`: DateTimeField(auto_now_add=True)

## URL Map

| URL | Name | Purpose |
|---|---|---|
| `/` | `home` | Redirects to `/books/` |
| `/books/` | `book_list` | Public book list with `?q=` search |
| `/books/new/` | `book_create` | Create book (login required) |
| `/books/<id>/` | `book_detail` | Public book detail |
| `/books/<id>/edit/` | `book_update` | Edit book (login required) |
| `/books/<id>/delete/` | `book_delete` | Delete book (login required) |
| `/dashboard/` | `dashboard` | Stock summary (login required) |
| `/accounts/signup/` | `signup` | Register a new user |
| `/accounts/login/` | `login` | Session login |
| `/accounts/logout/` | `logout` | Session logout (POST only) |
| `/admin/` | `admin:index` | Django admin |
| `/api/token/` | `token_obtain_pair` | Obtain JWT access & refresh pair |
| `/api/token/refresh/` | `token_refresh` | Refresh JWT access token |
| `/api/books/` | `book-list` | API list / create books |
| `/api/books/<id>/` | `book-detail` | API retrieve / update / delete book |
| `/api/me/` | `api_me` | Current authenticated user |
| `/api/schema/` | `schema` | OpenAPI 3 JSON/YAML schema |
| `/api/docs/` | `swagger-ui` | Interactive Swagger UI |

## Authentication

- **Website**: Uses Django session authentication (`django.contrib.auth.urls` + `accounts/signup/`). Logout is a POST form with CSRF protection.
- **API**: Uses `JWTAuthentication` (first) and `SessionAuthentication` (second). Access tokens expire in 30 minutes; refresh tokens expire in 1 day.

## Permissions

| Endpoint | Anonymous | Authenticated |
|---|---|---|
| `GET /api/books/`, `GET /api/books/{id}/` | 200 OK | 200 OK |
| `POST /api/books/`, `PUT/PATCH/DELETE /api/books/{id}/` | 401 Unauthorized | 200 / 201 / 204 |
| `GET /api/me/` | 401 Unauthorized | 200 OK |

## API Reference

### Obtain Token (`POST /api/token/`)
Request:
```json
{
  "username": "alice",
  "password": "YOUR_PASSWORD"
}
```
Response (`200 OK`):
```json
{
  "refresh": "<refresh-token>",
  "access": "<access-token>"
}
```
Invalid credentials return `401 Unauthorized`:
```json
{
  "detail": "No active account found with the given credentials"
}
```

### Create Book (`POST /api/books/`)
Header: `Authorization: Bearer <access-token>`
Request:
```json
{
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "price": "39.99",
  "stock": 12
}
```
Response (`201 Created`): returns the created book JSON with `id` and `created`.
Invalid price returns `400 Bad Request`:
```json
{
  "price": ["Price must be greater than zero."]
}
```
Missing book returns `404 Not Found`:
```json
{
  "detail": "No Book matches the given query."
}
```

## Swagger and Postman Usage

See `docs/API_TESTING.md` for step-by-step instructions on importing `postman/Bookstore_API.postman_collection.json` and authorizing in `/api/docs/`.

## Testing

```powershell
python manage.py test
```

## Week-by-Week Concept Map

- **Week 1**: `venv`, `requirements.txt`, `.gitignore`, project vs app, URLs/views/templates, template inheritance, static files.
- **Week 2**: `Book` model, migrations, ORM queries, `BookAdmin`, `BookForm` validation, CRUD, Pillow media files, Bootstrap 5.
- **Week 3**: `UserCreationForm`, `@login_required`, `LoginRequiredMixin`, class-based views, DRF `ModelSerializer`, `ModelViewSet`, `DefaultRouter`, JWT auth, permission classes, PostgreSQL, Postman, Swagger.

## Troubleshooting

| Symptom | Cause and Fix |
|---|---|
| Logout returns 405 | Django 5 requires POST for logout; use the navbar form. |
| API write returns 403 instead of 401 | Ensure `JWTAuthentication` is first in `DEFAULT_AUTHENTICATION_CLASSES`. |
| Swagger lacks Authorize button | Ensure `'rest_framework_simplejwt'` is in `INSTALLED_APPS`. |
| `loaddata` fails on `created` | Include explicit `"created"` timestamps in fixture JSON. |
| DB connection refused | Start PostgreSQL service and verify `.env` values. |

## Glossary

- **API**: Application Programming Interface for software-to-software communication.
- **REST**: Architectural style using HTTP methods (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) on resource URLs.
- **JSON**: Lightweight text format for structured data exchange.
- **Serializer**: DRF class that converts Django models to/from JSON and validates input.
- **ViewSet**: DRF class combining list, create, retrieve, update, and delete actions.
- **Router**: DRF helper that automatically generates URL patterns for a ViewSet.
- **JWT**: JSON Web Token; signed token carrying user identity claims.
- **Access / Refresh token**: Short-lived token for API requests; longer-lived token to obtain a new access token.
- **Permission class**: DRF rule deciding whether a request is allowed (`IsAuthenticatedOrReadOnly`, `IsAuthenticated`).
- **Migration**: Versioned file describing database schema changes.
- **ORM**: Object-Relational Mapper; lets Python code query and modify database tables as objects.
