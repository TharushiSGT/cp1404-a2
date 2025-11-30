"""..."""


# TODO: Create your Book class in this file

"""Book class for Books To Read 2.0 assignment."""

class Book:
    def __init__(self, title="", author="", number_of_pages=0, is_completed=False):
        self.title = title
        self.author = author
        self.number_of_pages = number_of_pages
        self.is_completed = is_completed

    def mark_completed(self):
        self.is_completed = True

    def mark_uncompleted(self):
        self.is_completed = False

    def is_long(self):
        return self.number_of_pages > 500

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "number_of_pages": self.number_of_pages,
            "is_completed": self.is_completed
        }
