import pytest

from src.library.library import Library
from src.models.book import Book


def test_library_init():
    library = Library()
    assert len(library.books) == 0
    assert len(library.indexes) == 0


def test_library_add_book():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    assert len(library.books) == 1
    assert len(library.indexes) == 1
    assert book in library.books
    assert book.isbn in library.indexes


def test_library_add_duplicate_isbn():
    library = Library()
    book1 = Book("Книга 1", "Автор", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор", 2001, "Жанр", "978-1")
    library.add_book(book1)

    with pytest.raises(ValueError, match="уже существует"):
        library.add_book(book2)


def test_library_remove_book_by_isbn():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    removed = library.remove_book_by_isbn(book.isbn)
    assert removed == book
    assert len(library.books) == 0
    assert len(library.indexes) == 0


def test_library_find_by_isbn():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    found = library.find_by_isbn(book.isbn)
    assert found == book


def test_library_find_by_isbn_key_error():
    library = Library()
    with pytest.raises(KeyError):
        library.find_by_isbn("978-5-17-999999-9")


def test_library_find_by_author():
    library = Library()
    book1 = Book("Книга 1", "Автор", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор", 2001, "Жанр", "978-2")
    book3 = Book("Книга 3", "Другой", 2002, "Жанр", "978-3")
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)

    result = library.find_by_author("Автор")
    assert len(result) == 2
    assert book1 in result
    assert book2 in result
    assert book3 not in result


def test_library_find_by_year():
    library = Library()
    book1 = Book("Книга 1", "Автор 1", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор 2", 2000, "Жанр", "978-2")
    book3 = Book("Книга 3", "Автор 3", 2001, "Жанр", "978-3")
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)

    result = library.find_by_year(2000)
    assert len(result) == 2
    assert book1 in result
    assert book2 in result
    assert book3 not in result


def test_library_find_by_genre():
    library = Library()
    book1 = Book("Книга 1", "Автор 1", 2000, "Роман", "978-1")
    book2 = Book("Книга 2", "Автор 2", 2001, "Роман", "978-2")
    book3 = Book("Книга 3", "Автор 3", 2002, "Детектив", "978-3")
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)

    result = library.find_by_genre("Роман")
    assert len(result) == 2
    assert book1 in result
    assert book2 in result
    assert book3 not in result


def test_library_get_book_by_isbn():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    result = library.get_book(isbn=book.isbn)
    assert result == book


def test_library_get_book_by_params():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    result = library.get_book(author="Лев Толстой", title="Война и мир", year=1869)
    assert result == book


def test_library_get_book_invalid_args():
    library = Library()
    with pytest.raises(ValueError, match="Неверная комбинация"):
        library.get_book()


def test_library_get_book_not_found():
    library = Library()
    with pytest.raises(ValueError, match="не найдена"):
        library.get_book(author="Несуществующий", title="Книга"
                                                        "", year=2000)


def test_library_magic_call():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    result = library(book.isbn)
    assert result == book


def test_library_magic_contains():
    library = Library()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    library.add_book(book)
    assert book.isbn in library
    assert "978-5-17-999999-9" not in library


def test_library_update_index():
    library = Library()
    book1 = Book("Книга 1", "Автор", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор", 2001, "Жанр", "978-2")
    library.add_book(book1)
    library.add_book(book2)

    library.indexes._isbn_index.clear()
    library.indexes._author_index.clear()
    library.indexes._year_index.clear()

    library.update_index()

    assert len(library.indexes) == 2
    assert book1.isbn in library.indexes._isbn_index
    assert book2.isbn in library.indexes._isbn_index


def test_library_find_by_author_empty():
    library = Library()
    result = library.find_by_author("Несуществующий")
    assert len(result) == 0


def test_library_find_by_year_empty():
    library = Library()
    result = library.find_by_year(9999)
    assert len(result) == 0


def test_library_find_by_genre_empty():
    library = Library()
    result = library.find_by_genre("Несуществующий")
    assert len(result) == 0
