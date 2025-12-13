import pytest

from src.collections.book_collection import BookCollection
from src.models.book import Book


def test_book_collection_init():
    collection = BookCollection()
    assert len(collection) == 0


def test_book_collection_add():
    collection = BookCollection()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    collection.add(book)
    assert len(collection) == 1
    assert book in collection


def test_book_collection_add_wrong_type():
    collection = BookCollection()
    with pytest.raises(TypeError):
        collection.add("not a book")


def test_book_collection_remove_by_book():
    collection = BookCollection()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    collection.add(book)
    removed = collection.remove(book)
    assert removed == book
    assert len(collection) == 0


def test_book_collection_remove_by_isbn():
    collection = BookCollection()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    collection.add(book)
    removed = collection.remove("978-5-17-001234-5")
    assert removed == book
    assert len(collection) == 0


def test_book_collection_remove_nonexistent():
    collection = BookCollection()
    result = collection.remove("978-5-17-999999-9")
    assert result is None


def test_book_collection_len():
    collection = BookCollection()
    collection.add(Book("Книга 1", "Автор 1", 2000, "Жанр", "978-1"))
    collection.add(Book("Книга 2", "Автор 2", 2001, "Жанр", "978-2"))
    assert len(collection) == 2


def test_book_collection_iter():
    collection = BookCollection()
    book1 = Book("Книга 1", "Автор 1", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор 2", 2001, "Жанр", "978-2")
    collection.add(book1)
    collection.add(book2)
    
    books = list(collection)
    assert len(books) == 2
    assert book1 in books
    assert book2 in books


def test_book_collection_getitem_index():
    collection = BookCollection()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    collection.add(book)
    assert collection[0] == book


def test_book_collection_getitem_slice():
    collection = BookCollection()
    book1 = Book("Книга 1", "Автор 1", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор 2", 2001, "Жанр", "978-2")
    book3 = Book("Книга 3", "Автор 3", 2002, "Жанр", "978-3")
    collection.add(book1)
    collection.add(book2)
    collection.add(book3)
    
    slice_result = collection[1:3]
    assert isinstance(slice_result, BookCollection)
    assert len(slice_result) == 2


def test_book_collection_contains_by_book():
    collection = BookCollection()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    collection.add(book)
    assert book in collection


def test_book_collection_contains_by_isbn():
    collection = BookCollection()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    collection.add(book)
    assert "978-5-17-001234-5" in collection
    assert "978-5-17-999999-9" not in collection


def test_book_collection_remove_wrong_type():
    collection = BookCollection()
    with pytest.raises(TypeError):
        collection.remove(123)



def test_book_collection_repr():
    collection = BookCollection()
    book1 = Book("Книга 1", "Автор 1", 2000, "Жанр", "978-1")
    collection.add(book1)
    repr_str = repr(collection)
    assert "Книга 1" in repr_str
