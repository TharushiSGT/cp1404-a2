"""(Incomplete) Tests for Book class."""
from book import Book


def run_tests():
    """Test Book class."""

    # Test empty book with defaults
    print("Test empty book:")
    default_book = Book()
    print(repr(default_book))
    assert default_book.title == ""
    assert default_book.author == ""
    assert default_book.number_of_pages == 0
    assert default_book.is_completed is False

    # Test initial-value book
    print("Test initial-value book:")
    new_book = Book("Fish Fingers", "Dory", 501, True)
    print(repr(new_book))
    assert new_book.title == "Fish Fingers"
    assert new_book.author == "Dory"
    assert new_book.number_of_pages == 501
    assert new_book.is_completed is True
    # TODO: Write tests to show this initialisation works


    # Test mark_unread()
    # TODO: Write tests to show the mark_unread() method works
    print("Test mark_unread():")
    new_book.mark_unread()
    assert new_book.is_completed is False

    # Test is_long()
    # TODO: Write tests to show the is_long() method works
    print("Test is_long():")
    long_book = Book("Long Book", "Author", 700, False)
    short_book = Book("Short Book", "Author", 100, False)
    assert long_book.is_long() is True
    assert short_book.is_long() is False

    # TODO: Add more tests, as appropriate
    # Extra tests (recommended but optional)
    print("Extra tests:")
    another = Book("Test", "Someone", 499, False)
    assert another.is_long() is False

    print("All Book tests passed!")

run_tests()
