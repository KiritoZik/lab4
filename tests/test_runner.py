import pytest
from unittest.mock import patch

from src.simulation.runner import (
    create_initial_books,
    event_add_random_book,
    event_remove_random_book,
    event_update_tittle_book,
    event_search,
    event_get_book,
    event_update_index
)
from src.library.library import Library
from src.models.book import Book


def test_create_initial_books():
    library = Library()
    create_initial_books(library, count=5)
    assert len(library.books) == 5
    assert len(library.indexes) == 5


def test_create_initial_books_unique_isbns():
    library = Library()
    create_initial_books(library, count=10)
    isbns = [book.isbn for book in library.books]
    assert len(isbns) == len(set(isbns))


def test_event_add_random_book():
    library = Library()
    initial_count = len(library.books)
    event_add_random_book(library)
    assert len(library.books) == initial_count + 1


def test_event_remove_random_book_empty():
    library = Library()
    event_remove_random_book(library)
    assert len(library.books) == 0


def test_event_remove_random_book():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    initial_count = len(library.books)
    event_remove_random_book(library)
    assert len(library.books) == initial_count - 1


def test_event_update_tittle_book_empty():
    library = Library()
    event_update_tittle_book(library)
    assert len(library.books) == 0


def test_event_update_tittle_book():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    event_update_tittle_book(library)
    assert len(library.books) == 1


def test_event_search_by_author():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    
    with patch('src.simulation.runner.random.choice', return_value="author"):
        with patch('src.simulation.runner.AUTHORS', ["Лев Толстой"]):
            event_search(library)


def test_event_search_by_genre():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    
    with patch('src.simulation.runner.random.choice', return_value="genre"):
        with patch('src.simulation.runner.GENRES', ["Роман"]):
            event_search(library)


def test_event_search_by_year():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    
    with patch('src.simulation.runner.random.choice', return_value="year"):
        with patch('src.simulation.runner.YEARS', [1869]):
            event_search(library)


def test_event_search_combined_with_existing_book():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    
    with patch('src.simulation.runner.random.choice', side_effect=["combined", book]):
        with patch('src.simulation.runner.random.random', return_value=0.3):
            event_search(library)


def test_event_search_combined_with_random_combination():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    
    with patch('src.simulation.runner.random.choice', side_effect=["combined", "Несуществующий", "Несуществующая книга", 2000]):
        with patch('src.simulation.runner.random.random', return_value=0.7):
            event_search(library)


def test_event_get_book_empty():
    library = Library()
    event_get_book(library)
    assert len(library.books) == 0


def test_event_get_book_by_existing_isbn():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    
    with patch('src.simulation.runner.random.random', return_value=0.3):
        with patch('src.simulation.runner.random.choice', return_value=book):
            event_get_book(library)


def test_event_get_book_by_fake_isbn():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    
    with patch('src.simulation.runner.random.random', return_value=0.7):
        with patch('src.simulation.runner.random.randint', return_value=999999):
            event_get_book(library)


def test_event_update_index():
    library = Library()
    book1 = Book("Книга 1", "Автор", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор", 2001, "Жанр", "978-2")
    library.add_book(book1)
    library.add_book(book2)
    
    initial_index_count = len(library.indexes)
    event_update_index(library)
    assert len(library.indexes) == initial_index_count


