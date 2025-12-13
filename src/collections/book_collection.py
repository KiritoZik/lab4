from typing import Generator

from src.models.base_collections import BaseCollection
from src.models.book import Book


class BookCollection(BaseCollection):
    """
    Коллекция книг на основе списка.
    """
    def __init__(self) -> None:
        self._books: list[Book] = []

    @property
    def books_listen(self) -> list[Book]:
        return self._books

    def add(self, book: Book) -> None:
        if not isinstance(book, Book):
            raise TypeError(f"Ожидался Book, получен {type(book).__name__}")
        self._books.append(book)

    def remove(self, book_or_isbn: Book | str) -> Book | None:
        if isinstance(book_or_isbn, Book):
            if book_or_isbn in self._books:
                self._books.remove(book_or_isbn)
                return book_or_isbn
            return None

        if isinstance(book_or_isbn, str):
            for i, book in enumerate(self._books):
                if book.isbn == book_or_isbn:
                    return self._books.pop(i)
            return None
        raise TypeError("Не book и не str")

    def __len__(self) -> int:
        return len(self._books)

    def __iter__(self) -> Generator[Book]:
        for book in self._books:
            yield book

    def __getitem__(self, key: int | slice) -> 'Book | BookCollection':
        if isinstance(key, slice):
            new_collection = BookCollection()
            new_collection._books = self._books[key].copy()
            return new_collection

        if not isinstance(key, int):
            raise TypeError(f"Индекс должен быть int или slice, получен {type(key).__name__}")

        return self._books[key]

    def __contains__(self, item: Book | str) -> bool:
        if isinstance(item, Book):
            return item in self._books

        if isinstance(item, str):
            return any(item == book.isbn for book in self._books)
        return False

    def __repr__(self) -> str:
        """
        Возвращает строковое представление коллекции книг
        :return: строка с представлением всех книг в коллекции
        """
        return "\n".join(repr(book) for book in self._books)
