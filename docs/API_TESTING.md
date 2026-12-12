# API Testing Guide

Purpose: Explains how to test the Bookstore REST API using Postman, Swagger UI, the DRF Browsable API, and Django's automated test suite.

Note: Postman is run manually by the student on their own machine.

## 1. Postman Collection

### Import and Variables
1. Open Postman and click **Import**.
2. Select `postman/Bookstore_API.postman_collection.json`.
3. Open the collection **Variables** tab:
   - `base_url`: `http://127.0.0.1:8000` (already set)
   - `username`: `YOUR_USERNAME` (set to your local test account)
   - `password`: `YOUR_PASSWORD` (set to your local test account's password)
   - `access`, `refresh`, `book_id`: filled automatically by the test scripts.
4. Set the collection's `username` and `password` variables; the login request uses those variables.

### Run Order and Expected Statuses

| Order | Folder | Request | Expected Status |
|---|---|---|---|
| 1 | Lab 0: public API | Get Sample Post (JSONPlaceholder) | 200 |
| 2 | Auth | Login (Obtain JWT) | 200 |
| 3 | Auth | Refresh Access Token | 200 |
| 4 | Auth | Get Current User (With Token) | 200 |
| 5 | Auth | Get Current User (No Token - Expect 401) | 401 |
| 6 | Books | List Books | 200 |
| 7 | Books | Create Book (With Token) | 201 |
| 8 | Books | Create Book (No Token - Expect 401) | 401 |
| 9 | Books | Retrieve Book | 200 |
| 10 | Books | Update Book (PUT) | 200 |
| 11 | Books | Partial Update Book (PATCH) | 200 |
| 12 | Books | Create Book (Invalid Price - Expect 400) | 400 |
| 13 | Books | Delete Book | 204 |
| 14 | Books | Retrieve Deleted Book (Expect 404) | 404 |

## 2. Testing in Swagger UI

1. Start the server (`python manage.py runserver`) and open `http://127.0.0.1:8000/api/docs/`.
2. Call `POST /api/token/` using **Try it out** with your username and password to get an `access` token.
3. Click the green **Authorize** button at the top right, paste only the raw `access` token (without the word `Bearer`), and click **Authorize**.
4. Test `POST /api/books/` or `GET /api/me/` using **Try it out**.

## 3. Testing in the DRF Browsable API

1. Open `http://127.0.0.1:8000/api/books/` in your browser.
2. Click **Log in** at the top right (`/api-auth/login/`) to start a session, then use the HTML form at the bottom to test `POST /api/books/`.

## 4. Automated Tests

Run the full Django + DRF test suite:

```powershell
.\venv\Scripts\python.exe manage.py test
```

## 5. Verified Run

On 2026-12-12, the collection was run with Newman against the local PostgreSQL-backed app: 14 requests and 24 assertions passed with 0 failures. The JSONPlaceholder request also returned 200.
