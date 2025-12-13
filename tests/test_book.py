from datetime import datetime

import pytest

from src.models.book import Book


def test_book_creation():
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    assert book.title == "Война и мир"
    assert book.author == "Лев Толстой"
    assert book.year == 1869
    assert book.genre == "Роман"
    assert book.isbn == "978-5-17-001234-5"


def test_book_repr():
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    repr_str = repr(book)
    assert "Война и мир" in repr_str
    assert "Лев Толстой" in repr_str
    assert "1869" in repr_str


def test_book_validation_title_empty():
    with pytest.raises(ValueError, match="title не может быть пустым"):
        Book("", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")


def test_book_validation_title_not_string():
    with pytest.raises(TypeError, match="title должен быть строкой"):
        Book(123, "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")


def test_book_validation_author_empty():
    with pytest.raises(ValueError, match="author не может быть пустым"):
        Book("Война и мир", "", 1869, "Роман", "978-5-17-001234-5")


def test_book_validation_year_invalid():
    current_year = datetime.now().year
    with pytest.raises(ValueError):
        Book("Война и мир", "Лев Толстой", current_year + 10, "Роман", "978-5-17-001234-5")


def test_book_validation_year_negative():
    with pytest.raises(ValueError):
        Book("Война и мир", "Лев Толстой", -1, "Роман", "978-5-17-001234-5")


def test_book_validation_isbn_empty():
    with pytest.raises(ValueError, match="isbn не может быть пустым"):
        Book("Война и мир", "Лев Толстой", 1869, "Роман", "")


def test_book_validation_genre_empty():
    with pytest.raises(ValueError, match="genre не может быть пустым"):
        Book("Война и мир", "Лев Толстой", 1869, "", "978-5-17-001234-5")


def test_book_validation_title_whitespace():
    with pytest.raises(ValueError):
        Book("   ", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")


def test_book_validation_year_not_int():
    with pytest.raises(TypeError):
        Book("Война и мир", "Лев Толстой", "1869", "Роман", "978-5-17-001234-5")
