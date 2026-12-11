# ORM Shell Practice

Purpose: Demonstrates basic Django ORM CRUD operations on `Book` and the SQL each call runs.

Start the shell with:

```powershell
python manage.py shell
```

## Commands and SQL Notes

```python
from decimal import Decimal
from books.models import Book

# Create 3 books (runs INSERT INTO books_book ...)
b1 = Book.objects.create(title='Clean Code', author='Robert C. Martin', price=Decimal('39.99'), stock=12)
b2 = Book.objects.create(title='Fluent Python', author='Luciano Ramalho', price=Decimal('49.50'), stock=3)
b3 = Book.objects.create(title='Python Crash Course', author='Eric Matthes', price=Decimal('29.99'), stock=0)

# List all books (runs SELECT * FROM books_book)
Book.objects.all()

# Filter low-stock books (runs SELECT * FROM books_book WHERE stock < 5)
Book.objects.filter(stock__lt=5)

# Fetch one book by id (runs SELECT * FROM books_book WHERE id = 1)
book = Book.objects.get(id=b1.id)

# Update and save (runs UPDATE books_book SET stock = ... WHERE id = ...)
book.stock = 15
book.save()

# Delete a book (runs DELETE FROM books_book WHERE id = ...)
b3.delete()
```
