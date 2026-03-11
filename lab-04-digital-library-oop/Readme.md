# Lab 4: Digital Library – Object-Oriented Programming with Pandas

**Course:** STAT 386 – Data Science Process

## Overview

Design and implement a digital library management system using Python object-oriented programming. The system integrates two custom classes (`Book` and `Library`) that interact with Pandas DataFrames.

## Classes

### `Book`
Represents a single book with attributes: `book_id`, `title`, `author`, `genre`, `pages`, `published_year`.

Key methods:
- `get_age()` – Returns how many years ago the book was published
- `is_long()` – Returns `True` if the book has more than 300 pages
- `summary()` – Returns a formatted description string

### `Library`
Manages a collection of books backed by a Pandas DataFrame.

Key methods:
- `add_book(book)` – Adds a `Book` instance; raises error if duplicate ID
- `remove_book(book_id)` – Removes a book by ID; raises error if not found
- `get_books_by_author(author)` – Returns a DataFrame of all books by a given author
- `get_genre_count()` – Returns a Series with counts per genre
- `get_book_summary(book_id)` – Returns a formatted summary string for a book
- `__str__()` – Prints library size, unique authors, and oldest book

## Files

- `digital_library.py` – `Book` and `Library` class definitions
- `test_library.py` – Unit tests for all class methods
- `library_books.csv` – Book dataset (subset of Zenodo library data)
- `Readme.md` – This file

## Skills Practiced

- Object-oriented programming (classes, attributes, methods)
- Integrating OOP with Pandas DataFrames
- Writing unit tests in Python
- Error handling with informative messages
