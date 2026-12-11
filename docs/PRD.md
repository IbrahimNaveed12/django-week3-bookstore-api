# Product Requirements Document (PRD): Bookstore REST API

Purpose: Defines the requirements, scope, API contract, and acceptance criteria for the Week 3 Bookstore website and REST API.

## Overview

The Bookstore project is a single Django 5.2 application that provides two interfaces over a shared book catalogue: a Bootstrap 5 website for staff and visitors, and a Django REST Framework (DRF) API with JWT authentication and Swagger documentation.

## Problem and goals

A small bookstore needs one central catalogue that staff can manage through a browser and external clients can read or update through a documented REST API. The goal is to build a secure, tested, PostgreSQL-backed system demonstrating Week 1, Week 2, and Week 3 Django concepts.

## Users and roles

| Role | Capabilities |
|---|---|
| Anonymous visitor | Browse book list, search by title, view book details, sign up, log in, and call API GET endpoints. |
| Logged-in user | Everything above, plus view the dashboard, add/edit/delete books on the website, and perform API write operations with a JWT. |
| Staff | Access the Django admin panel. |
| Superuser | Full administrative and database permissions. |

## User stories

1. As a visitor, I want to browse all books on the homepage so that I can see what is available.
2. As a visitor, I want to search books by title so that I can find a specific book quickly.
3. As a visitor, I want to view a book's detail page so that I can check its price, stock, and cover image.
4. As a visitor, I want to sign up for an account so that I can manage the bookstore catalogue.
5. As a logged-in user, I want to log in and log out safely so that my session is protected.
6. As a logged-in user, I want to add, edit, and delete books from the website so that the catalogue stays accurate.
7. As a logged-in user, I want to see a dashboard with total books, total stock, and low-stock items so that I know when to restock.
8. As an API consumer, I want to fetch the book list and individual books in JSON format without logging in so that public apps can display the catalogue.
9. As an API consumer, I want to authenticate with JWT (`/api/token/`) and refresh my token (`/api/token/refresh/`) so that I can securely create, update, and delete books.
10. As a developer, I want interactive Swagger documentation at `/api/docs/` so that I can inspect and test every endpoint.

## Functional requirements

- **FR-1**: Visitors can sign up with username and password (`UserCreationForm`), log in, and log out.
- **FR-2**: The navbar shows `Hello, username` and a Logout button when logged in, and Login / Sign up links when anonymous.
- **FR-3**: The book list page with title search (`?q=`) is public.
- **FR-4**: The book detail page is public.
- **FR-5**: Adding, editing, and deleting books on the website requires login; anonymous users are redirected to login with `?next=`.
- **FR-6**: A login-protected dashboard shows total book count, total stock, and books with stock below 5.
- **FR-7**: Book form validation enforces title length >= 3 characters, price > 0, and non-negative stock.
- **FR-8**: Django admin manages books with `list_display`, `list_filter`, and `search_fields`.
- **FR-9**: The API exposes `/api/token/`, `/api/token/refresh/`, `/api/books/`, `/api/books/{id}/`, `/api/me/`, `/api/schema/`, and `/api/docs/`.
- **FR-10**: API reads are public; API writes (`POST`, `PUT`, `PATCH`, `DELETE`) require `Authorization: Bearer <access>` (401 otherwise).
- **FR-11**: `/api/token/` returns `access` and `refresh` tokens for valid credentials (200) and 401 for invalid credentials.
- **FR-12**: `GET /api/me/` requires authentication (401 without token) and returns the current user's `id`, `username`, and `email`.
- **FR-13**: The API validates title and price the same way as the website form and returns 400 with field errors on invalid input.
- **FR-14**: Swagger UI at `/api/docs/` documents all endpoints and supports JWT authorization.
- **FR-15**: PostgreSQL (`bookstore`) is the target database, configured via environment variables in `.env`.
- **FR-16**: Books support an optional cover image uploaded via Pillow (`MEDIA_URL` / `MEDIA_ROOT`).

## API contract

| Method | URL | Auth | Request Body | Success | Errors |
|---|---|---|---|---|---|
| POST | `/api/token/` | None | `username`, `password` | 200 | 400, 401 |
| POST | `/api/token/refresh/` | None | `refresh` | 200 | 400, 401 |
| GET | `/api/me/` | Bearer JWT / Session | None | 200 | 401 |
| GET | `/api/books/` | None | None | 200 | - |
| POST | `/api/books/` | Bearer JWT / Session | `title`, `author`, `price`, `stock`, optional `cover` | 201 | 400, 401 |
| GET | `/api/books/{id}/` | None | None | 200 | 404 |
| PUT | `/api/books/{id}/` | Bearer JWT / Session | `title`, `author`, `price`, `stock` | 200 | 400, 401, 404 |
| PATCH | `/api/books/{id}/` | Bearer JWT / Session | Partial fields | 200 | 400, 401, 404 |
| DELETE | `/api/books/{id}/` | Bearer JWT / Session | None | 204 | 401, 404 |

## Data model (`Book`)

| Field | Type | Constraints |
|---|---|---|
| `id` | BigAutoField | Primary key, auto-generated |
| `title` | CharField(200) | Required, >= 3 chars in form/serializer |
| `author` | CharField(100) | Required |
| `price` | DecimalField(8, 2) | Required, > 0 in form/serializer |
| `stock` | PositiveIntegerField | Default 0, >= 0 |
| `cover` | ImageField | `upload_to='covers/'`, `blank=True` |
| `created` | DateTimeField | `auto_now_add=True` |

## Non-functional requirements

- **Security**: Django password hashing, short-lived JWT access tokens (30 min), secrets excluded from Git via `.env` and `.gitignore`, `DEBUG` controlled by environment variable.
- **Maintainability**: Simple student-style code, clear separation between `books` and `accounts` apps.
- **Portability**: Runs from a clean clone using `requirements.txt`, `.env.example`, and `migrate`.
- **Testability**: Automated tests (`TestCase` + `APITestCase`) and a Postman v2.1 collection.

## Constraints

- Strictly limited to Weeks 1 to 3 concepts and the 7 packages in the project specification.
- Internship Week 3 deliverable.

## Out of scope

Deployment, per-user book ownership, shopping carts, orders, payments, pagination, email verification, and JavaScript frontend frameworks.

## Risks and decisions

1. **Permissions**: `BookViewSet` uses `IsAuthenticatedOrReadOnly` (public reads, authenticated writes), and `MeView` uses `IsAuthenticated` (returns 401 without a token).
2. **Authentication order**: `JWTAuthentication` is listed before `SessionAuthentication` in `DEFAULT_AUTHENTICATION_CLASSES` so unauthenticated API calls return `401 Unauthorized` instead of `403 Forbidden`.
3. **Environment config**: `python-dotenv` is included so database passwords stay in `.env` and never enter Git.
4. **Database fallback**: `USE_SQLITE=True` in `.env` allows local development if PostgreSQL is not installed yet; final verification runs on PostgreSQL.

## Acceptance criteria

Acceptance criteria AC-1 through AC-12 correspond directly to Verification Matrix items V1 through V12 (website routes, signup, login/logout, protected views, CRUD, browsable API, JWT, API CRUD/permissions, Swagger, automated tests, PostgreSQL connection, and repository hygiene).

## Milestones

- P0: Preflight checks, Git initialization, and `PROGRESS.md` setup.
- P1: Virtual environment, package installation, `.gitignore`, `.env.example`, and Django scaffolding.
- P2: Settings configuration and `.env` setup.
- P3: PostgreSQL database creation and migration.
- P4: `Book` model, migrations, admin customization, and ORM/table docs.
- P5: `BookForm` with custom validation.
- P6: User signup, login, and POST-only logout.
- P7: Base template, class-based views, book/dashboard templates, CSS, and SVG logo.
- P8: DRF serializers, `BookViewSet`, `MeView`, and API router.
- P9: JWT token endpoints and permission verification.
- P10: Swagger / OpenAPI schema configuration and validation.
- P11: Sample books fixture and automated website + API tests.
- P12: Postman collection and `docs/API_TESTING.md`.
- P13: `PRD.md`, `DOCUMENTATION.md`, and `README.md`.
- P14: Live browser QA and full-page screenshots.
- P15: PostgreSQL final verification, cleanup, pre-push audit, and push.
