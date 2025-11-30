"""..."""
# TODO: Copy your first assignment to this file, commit, then refactor it to use Book and BookCollection classes

from book import Book
from bookcollection import BookCollection


def main():
    """Main program for Assignment 1 (before refactoring)."""
    print("Books To Read 1.0 - A1 Program")
    books = BookCollection()
    books.load_books("books.json")

    MENU = "Menu:\nR - List required books\nC - List completed books\nA - Add new book\nM - Mark a book as completed\nQ - Quit"

    choice = ""
    while choice != "Q":
        print(MENU)
        choice = input(">>> ").upper()

        if choice == "R":
            list_required(books)

        elif choice == "C":
            list_completed(books)

        elif choice == "A":
            add_book(books)

        elif choice == "M":
            mark_completed(books)

        elif choice == "Q":
            books.save_books("books.json")
            print("Goodbye!")

        else:
            print("Invalid menu choice")


def list_required(books: BookCollection):
    """List required (uncompleted) books."""
    required = [book for book in books.books if not book.is_completed]
    if not required:
        print("No required books")
        return

    total_pages = sum(book.number_of_pages for book in required)
    for i, book in enumerate(required, 1):
        print(f"{i}. {book.title} by {book.author}, {book.number_of_pages} pages")
    print(f"Total pages for {len(required)} books: {total_pages}")


def list_completed(books: BookCollection):
    """List completed books."""
    completed = [book for book in books.books if book.is_completed]
    if not completed:
        print("No completed books")
        return

    total_pages = sum(book.number_of_pages for book in completed)
    for i, book in enumerate(completed, 1):
        print(f"{i}. {book.title} by {book.author}, {book.number_of_pages} pages")
    print(f"Total pages for {len(completed)} completed books: {total_pages}")


def add_book(books: BookCollection):
    """Add a new book."""
    title = input("Title: ")
    author = input("Author: ")

    pages = 0
    while True:
        try:
            pages = int(input("Pages: "))
            if pages <= 0:
                print("Number must be > 0")
            else:
                break
        except ValueError:
            print("Invalid number")

    books.add_book(Book(title, author, pages, False))
    print(f"{title} by {author} added.")


def mark_completed(books: BookCollection):
    """Mark a book as completed."""
    required = [book for book in books.books if not book.is_completed]
    if not required:
        print("No required books")
        return

    list_required(books)

    while True:
        try:
            number = int(input("Enter book number to mark as completed: "))
            if 1 <= number <= len(required):
                selected = required[number - 1]
                selected.mark_completed()
                print(f"{selected.title} marked as completed.")
                break
            else:
                print("Invalid book number")
        except ValueError:
            print("Invalid input")


if __name__ == "__main__":
    main()
