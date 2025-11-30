"""..."""


# TODO: Create your BookCollection class in this file

"""BookCollection class for managing multiple Book objects."""

import json
from book import Book

class BookCollection:

    def __init__(self):
        self.books = []

    def load_books(self, filename):
        with open(filename, "r") as file:
            data = json.load(file)
            for b in data:
                book = Book(
                    b["title"],
                    b["author"],
                    b["number_of_pages"],
                    b["is_completed"]
                )
                self.books.append(book)

    def add_book(self, book):
        self.books.append(book)

    def save_books(self, filename):
        with open(filename, "w") as file:
            json.dump([b.to_dict() for b in self.books], file, indent=4)

    def sort(self, key):
        """Sort by title, author, or number_of_pages safely."""
        self.books.sort(
            key=lambda book:
            getattr(book, key) if isinstance(getattr(book, key), int)
            else getattr(book, key).lower()
        )

    def get_pages_to_read(self):
        return sum(b.number_of_pages for b in self.books if not b.is_completed)


