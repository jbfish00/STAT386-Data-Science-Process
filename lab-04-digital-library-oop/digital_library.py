## Import necessary libraries
import pandas as pd
import datetime
import sys

print(sys.path)

## Book Class
class Book:
    def __init__(self, book_id, title, author, genre, pages, published_year):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre
        self.pages = pages
        self.published_year = published_year

    def get_age(self):
        current_year = datetime.datetime.now().year
        return current_year - self.published_year

    def is_long(self):
        return self.pages > 300

    def summary(self):
        return f"Book ID {self.book_id}: {self.title} by {self.author} has {self.pages} pages. It was first published in {self.published_year} and belongs to the genre {self.genre}"

    

class Library:
    def __init__(self, lib_data):
        self.data = lib_data
        self.size = len(self.data)
        self.authors = len(self.data['author'].unique())
    
    def add_book(self, book: Book):
        if book.book_id in self.data['book_id'].values:
            return f"Error: book_id {book.book_id} is already in the library."

        new_book_data = pd.DataFrame({
            'book_id': [book.book_id],
            'title': [book.title],
            'author': [book.author],
            'genre': [book.genre],
            'pages': [book.pages],
            'published_year': [book.published_year]
        })
        self.data = pd.concat([self.data, new_book_data], ignore_index=True)

        self.size +=1
        self.authors = len(self.data['author'].unique())

    def remove_book(self, book_id: str):
        if book_id not in self.data['book_id'].values:
            return f"Error: {book_id} is not in the library."
        
        self.data = self.data[self.data['book_id'] != book_id]

        self.size -=1
        self.authors = len(self.data['author'].unique())

    def get_books_by_author(self, author: str):
        author_books = self.data[self.data['author'] == author]
        if author_books.empty:
            return f"No books by {author} in library"
        return author_books

    def get_genre_count(self):
        genre_count = self.data['genre'].value_counts()
        return genre_count

    def get_book_summary(self, book_id: str):
        book = self.data[self.data['book_id'] == book_id]

        if book.empty:
            return "No matching book in the library."
        book = book.iloc[0]
        return f"Book ID {book.book_id}: {book.title} by {book.author} has {book.pages} pages. It was first published in {book.published_year} and belongs to the {book.genre} genre."
    

    def __str__(self):
        oldest_book = self.data[self.data['published_year'] == self.data['published_year'].min()]
        oldest_book = oldest_book.iloc[0]  # Select the first row if multiple books have the same published_year
        return f"There are {self.size} books in the library by {self.authors} unique authors. The oldest book in the library is {oldest_book.title} by {oldest_book.author} published in {oldest_book.published_year}."


        

