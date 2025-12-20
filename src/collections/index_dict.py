from collections import defaultdict
from typing import Iterator

from src.models.base_collections import BaseCollection
from src.models.book import Book


class IndexDict(BaseCollection):
    """
    Индексированная коллекция книг.
    Поддерживает три индекса: по ISBN, по автору и по году издания.
    """

    def __init__(self) -> None:
        self._isbn_index: dict[str, Book] = {}
        self._author_index: defaultdict[str, set[Book]] = defaultdict(set)
        self._year_index: defaultdict[int, set[Book]] = defaultdict(set)

    def add(self, book: Book) -> None:
        if not isinstance(book, Book):
            raise TypeError(f"Ожидается Book, получен {type(book).__name__}")

        self._isbn_index[book.isbn] = book
        self._author_index[book.author].add(book)
        self._year_index[book.year].add(book)

    def remove(self, book_or_isbn: Book | str) -> Book:
        isbn: str | None = None
        if isinstance(book_or_isbn, Book):
            isbn = book_or_isbn.isbn
        elif isinstance(book_or_isbn, str):
            isbn = book_or_isbn
        else:
            raise TypeError("Не book и не str")

        book = self._isbn_index[isbn]
        del self._isbn_index[isbn]

        self._author_index[book.author].discard(book)
        if not self._author_index[book.author]:
            del self._author_index[book.author]

        self._year_index[book.year].discard(book)
        if not self._year_index[book.year]:
            del self._year_index[book.year]

        return book

    def __len__(self) -> int:
        return len(self._isbn_index)

    def __iter__(self) -> Iterator[Book]:
        for isbn in self._isbn_index:
            yield self._isbn_index[isbn]

    def __getitem__(self, key: str | int) -> Book | set[Book]:
        if isinstance(key, str):
            if key in self._isbn_index:
                return self._isbn_index[key]
            if key in self._author_index:
                return self._author_index[key]
            raise KeyError(f"Не найдено книг соответствующих ключу: {key}")

        if isinstance(key, int):
            if key in self._year_index:
                return self._year_index[key]
            raise KeyError(f"Не найдено книг соответствующих ключу: {key}")

        raise TypeError(f"Неподдерживаемый тип ключа: {type(key).__name__}")

    def __contains__(self, item: Book | str) -> bool:
        if isinstance(item, Book):
            return item.isbn in self._isbn_index
        if isinstance(item, str):
            return item in self._isbn_index
        return False

    def clear(self) -> None:
        """
        Очищает все индексы коллекции
        :return: None
        """
        self._isbn_index.clear()
        self._author_index.clear()
        self._year_index.clear()

    def get_by_author(self, author: str) -> set[Book]:
        """
        Возвращает множество книг указанного автора
        :param author: имя автора для поиска
        :return: множество книг автора, пустое множество если автор не найден
        """
        return self._author_index.get(author, set())

    def get_by_year(self, year: int) -> set[Book]:
        """
        Возвращает множество книг указанного года издания
        :param year: год издания для поиска
        :return: множество книг указанного года, пустое множество если книг этого года не найдено
        """
        return self._year_index.get(year, set())

    def get_by_isbn(self, isbn: str) -> Book:
        """
        Возвращает книгу по ISBN
        :param isbn: ISBN книги для поиска
        :return: найденная книга
        :raises KeyError: если книга с таким ISBN не найдена
        """
        return self._isbn_index[isbn]
