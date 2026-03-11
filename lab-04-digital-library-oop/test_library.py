## Import libraries
import pandas as pd
from digital_library import Book, Library


## Read in data (this code reads data directly from GitHub)
url = 'https://github.com/esnt/Data/raw/main/CleanData/library_books.csv'
data = pd.read_csv(url)

book1 = Book(1310, 'The Great Gatsby', 'F. Scott Fitzgerald', 'Classics', 180, 1925)
book2 = Book(0,'The Hunger Games','Suzanne Collins','Young Adult',374,2008)

# Initialize a Library using library_books.csv
library = Library(data)

# Test adding books to the library
library.add_book(book1)
library.add_book(book2)

# Test removing a book from the library
removed_book = library.remove_book(1)
if removed_book is not None:
    print(f"Removed Book: {removed_book}")

# Test getting books by author
author_books = library.get_books_by_author("F. Scott Fitzgerald")
print(f"Books by F. Scott Fitzgerald:\n{author_books}")

# Test getting genre counts
genre_counts = library.get_genre_count()
print(f"Genre Counts:\n{genre_counts}")

# Test getting book summary
book_summary = library.get_book_summary(2)
print(f"Book Summary for Book ID 2:\n{book_summary}")

# Test string representation of the library
print(library)
