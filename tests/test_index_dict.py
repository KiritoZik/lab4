import pytest

from src.collections.index_dict import IndexDict
from src.models.book import Book


def test_index_dict_init():
    index = IndexDict()
    assert len(index) == 0


def test_index_dict_add():
    index = IndexDict()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    index.add(book)
    assert len(index) == 1
    assert book.isbn in index._isbn_index
    assert book in index._author_index[book.author]
    assert book in index._year_index[book.year]


def test_index_dict_add_wrong_type():
    index = IndexDict()
    with pytest.raises(TypeError):
        index.add("что-то")


def test_index_dict_remove_by_isbn():
    index = IndexDict()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    index.add(book)
    removed = index.remove(book.isbn)
    assert removed == book
    assert len(index) == 0


def test_index_dict_remove_by_book():
    index = IndexDict()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    index.add(book)
    removed = index.remove(book)
    assert removed == book
    assert len(index) == 0


def test_index_dict_len():
    index = IndexDict()
    index.add(Book("Книга 1", "Автор 1", 2000, "Жанр", "978-1"))
    index.add(Book("Книга 2", "Автор 2", 2001, "Жанр", "978-2"))
    assert len(index) == 2


def test_index_dict_iter():
    index = IndexDict()
    book1 = Book("Книга 1", "Автор 1", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор 2", 2001, "Жанр", "978-2")
    index.add(book1)
    index.add(book2)
    
    books = list(index)
    assert len(books) == 2
    assert book1 in books
    assert book2 in books


def test_index_dict_getitem_by_isbn():
    index = IndexDict()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    index.add(book)
    assert index[book.isbn] == book


def test_index_dict_getitem_by_author():
    index = IndexDict()
    book1 = Book("Книга 1", "Автор", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор", 2001, "Жанр", "978-2")
    index.add(book1)
    index.add(book2)
    
    author_books = index["Автор"]
    assert isinstance(author_books, set)
    assert len(author_books) == 2
    assert book1 in author_books
    assert book2 in author_books


def test_index_dict_getitem_by_year():
    index = IndexDict()
    book1 = Book("Книга 1", "Автор 1", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор 2", 2000, "Жанр", "978-2")
    index.add(book1)
    index.add(book2)
    
    year_books = index[2000]
    assert isinstance(year_books, set)
    assert len(year_books) == 2
    assert book1 in year_books
    assert book2 in year_books


def test_index_dict_getitem_key_error():
    index = IndexDict()
    with pytest.raises(KeyError):
        _ = index["несуществующий автор"]
    with pytest.raises(KeyError):
        _ = index[9999]


def test_index_dict_contains_by_book():
    index = IndexDict()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    index.add(book)
    assert book in index


def test_index_dict_contains_by_isbn():
    index = IndexDict()
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "978-5-17-001234-5")
    index.add(book)
    assert book.isbn in index
    assert "978-5-17-999999-9" not in index


def test_index_dict_clear():
    index = IndexDict()
    book1 = Book("Книга 1", "Автор", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор", 2001, "Жанр", "978-2")
    index.add(book1)
    index.add(book2)
    index.clear()
    assert len(index) == 0


def test_index_dict_get_by_author():
    index = IndexDict()
    book1 = Book("Книга 1", "Автор", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор", 2001, "Жанр", "978-2")
    index.add(book1)
    index.add(book2)
    
    result = index.get_by_author("Автор")
    assert isinstance(result, set)
    assert len(result) == 2
    assert book1 in result
    assert book2 in result
    
    empty_result = index.get_by_author("Несуществующий")
    assert len(empty_result) == 0


def test_index_dict_get_by_year():
    index = IndexDict()
    book1 = Book("Книга 1", "Автор 1", 2000, "Жанр", "978-1")
    book2 = Book("Книга 2", "Автор 2", 2000, "Жанр", "978-2")
    index.add(book1)
    index.add(book2)
    
    result = index.get_by_year(2000)
    assert isinstance(result, set)
    assert len(result) == 2
    assert book1 in result
    assert book2 in result
    
    empty_result = index.get_by_year(9999)
    assert len(empty_result) == 0


def test_index_dict_remove_cleans_empty_sets():
    index = IndexDict()
    book = Book("Книга", "Автор", 2000, "Жанр", "978-1")
    index.add(book)
    index.remove(book.isbn)
    
    assert book.author not in index._author_index
    assert book.year not in index._year_index


def test_index_dict_remove_wrong_type():
    index = IndexDict()
    with pytest.raises(TypeError):
        index.remove(123)

