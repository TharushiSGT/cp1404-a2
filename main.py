"""
Name: Tharushi Nethmi Sikuradhipathi Ganithayalage
Date Started: 22/11/2025
Brief Project Description: Books 2.0
GitHub URL:
"""

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle

from book import Book
from bookcollection import BookCollection


class BooksToReadApp(App):

    def build(self):
        self.title = "Books To Read 2.0"
        self.collection = BookCollection()
        self.collection.load_books("books.json")

        self.current_sort = "title"

        self.root = Builder.load_file("app.kv")
        self.refresh_books()
        return self.root

    # =============================
    # Refresh the list of books
    # =============================
    def refresh_books(self):
        layout = self.root.ids.book_list
        layout.clear_widgets()

        self.collection.sort(self.current_sort)

        for book in self.collection.books:
            text = f"{book.title} by {book.author}, {book.number_of_pages} pages"
            if book.is_completed:
                text += " (completed)"

            bg_color = (0, 0.45, 0.45, 1) if not book.is_completed else (0.2, 0.2, 0.2, 1)

            lbl = Label(
                text=text,
                size_hint_y=None,
                height=60,
                color=(1, 1, 1, 1)
            )

            with lbl.canvas.before:
                Color(*bg_color)
                lbl.rect = Rectangle(pos=lbl.pos, size=lbl.size)

            lbl.bind(pos=lambda inst, val: setattr(inst.rect, "pos", val))
            lbl.bind(size=lambda inst, val: setattr(inst.rect, "size", val))

            layout.add_widget(lbl)

        self.update_pages_to_read()

    # =============================
    # Sorting functions
    # =============================
    def change_sort(self, category):
        self.current_sort = category
        self.refresh_books()

    # =============================
    # Add book
    # =============================
    def add_book(self):
        title = self.root.ids.input_title.text.strip()
        author = self.root.ids.input_author.text.strip()
        pages_text = self.root.ids.input_pages.text.strip()

        if not title or not author or not pages_text.isdigit():
            return

        pages = int(pages_text)

        new_book = Book(title, author, pages, False)
        self.collection.add_book(new_book)
        self.collection.save_books("books.json")

        self.clear_inputs()
        self.refresh_books()

    def clear_inputs(self):
        self.root.ids.input_title.text = ""
        self.root.ids.input_author.text = ""
        self.root.ids.input_pages.text = ""

    # =============================
    # Pages to read
    # =============================
    def update_pages_to_read(self):
        total = self.collection.get_pages_to_read()
        self.root.ids.pages_label.text = f"Pages to read: {total}"


if __name__ == "__main__":
    BooksToReadApp().run()