# Book Table Sketch

Purpose: Visualizes how the Django `Book` model maps to the `books_book` database table.

class = table, field = column, object = row

## Columns and Field Types

| Column | Django Field | SQL / Type | Notes |
|---|---|---|---|
| `id` | Auto-created `BigAutoField` | Primary key integer | Auto-incremented by the database |
| `title` | `CharField(max_length=200)` | `VARCHAR(200)` | Book title |
| `author` | `CharField(max_length=100)` | `VARCHAR(100)` | Author name |
| `price` | `DecimalField(max_digits=8, decimal_places=2)` | `DECIMAL(8, 2)` | Price up to 999999.99 |
| `stock` | `PositiveIntegerField(default=0)` | `INTEGER` (>= 0) | Copies in stock |
| `cover` | `ImageField(upload_to='covers/', blank=True)` | `VARCHAR(100)` | Optional path under `media/covers/` |
| `created` | `DateTimeField(auto_now_add=True)` | `TIMESTAMP` | Set automatically on creation |

## Example Rows

| id | title | author | price | stock | cover | created |
|---|---|---|---|---|---|---|
| 1 | Clean Code | Robert C. Martin | 39.99 | 12 | `""` | 2026-01-10 09:00:00 |
| 2 | Fluent Python | Luciano Ramalho | 49.50 | 3 | `""` | 2026-01-10 09:05:00 |
| 3 | Python Crash Course | Eric Matthes | 29.99 | 0 | `""` | 2026-01-10 09:10:00 |
