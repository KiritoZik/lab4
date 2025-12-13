from typing import cast

from src.collections.book_collection import BookCollection
from src.collections.index_dict import IndexDict
from src.models.book import Book


class Library:
    """
    Класс библиотеки.
    Использует BookCollection для хранения книг и IndexDict для индексации.
    """

    def __init__(self) -> None:
        """
        Инициализирует пустую библиотеку
        :return: None
        """
        self.books: BookCollection = BookCollection()
        self.indexes: IndexDict = IndexDict()

    def add_book(self, book: Book) -> None:
        """
        Добавляет книгу в библиотеку
        :param book: объект книги для добавления
        :return: None
        :raises ValueError: если книга с таким ISBN уже существует
        """
        if book.isbn in self.indexes:
            raise ValueError(f"Книга с ISBN '{book.isbn}' уже существует в библиотеке")

        self.books.add(book)
        self.indexes.add(book)

    def remove_book_by_isbn(self, isbn: str) -> Book:
        """
        Удаляет книгу из библиотеки по ISBN
        :param isbn: ISBN книги для удаления
        :return: удаленная книга
        """
        removed_book = self.indexes.remove(isbn)
        self.books.remove(isbn)
        return removed_book

    def update_index(self) -> None:
        """
        Обновляет все индексы библиотеки на основе текущего состояния коллекции книг
        :return: None
        """
        self.indexes.clear()
        for book in self.books:
            self.indexes.add(book)

    def find_by_author(self, author: str) -> BookCollection:
        """
        Находит все книги указанного автора
        :param author: имя автора для поиска
        :return: коллекция найденных книг
        """
        result = BookCollection()
        for book in self.indexes.get_by_author(author):
            result.add(book)
        return result

    def find_by_year(self, year: int) -> BookCollection:
        """
        Находит все книги указанного года издания
        :param year: год издания для поиска
        :return: коллекция найденных книг
        """
        result = BookCollection()
        for book in self.indexes.get_by_year(year):
            result.add(book)
        return result

    def find_by_genre(self, genre: str) -> BookCollection:
        """
        Находит все книги указанного жанра
        :param genre: жанр для поиска
        :return: коллекция найденных книг
        """
        result = BookCollection()
        for book in self.books:
            if book.genre == genre:
                result.add(book)
        return result

    def find_by_isbn(self, isbn: str) -> Book:
        """
        Находит книгу по ISBN
        :param isbn: ISBN книги для поиска
        :return: найденная книга
        :raises KeyError: если книга с таким ISBN не найдена
        """
        # ISBN lookup always returns Book, not set[Book]
        return cast(Book, self.indexes[isbn])

    def get_book(self, isbn: str | None = None, author: str | None = None,
                 title: str | None = None, year: int | None = None) -> Book:
        """
        Получает книгу по ISBN или по комбинации автор, название, год
        :param isbn: ISBN книги
        :param author: автор книги
        :param title: название книги
        :param year: год издания книги
        :return: найденная книга
        :raises ValueError: если указана неверная комбинация аргументов или книга не найдена
        """
        if isbn:
            return self.find_by_isbn(isbn)
        if author and title and year:
            matches = []
            author_books = self.indexes.get_by_author(author)

            for book in author_books:
                if book.title == title and book.year == year:
                    matches.append(book)

            if len(matches) == 0:
                raise ValueError(f"Книга с author='{author}', title='{title}', year={year} не найдена")
            return matches[0]

        raise ValueError("Неверная комбинация аргументов: необходимо указать либо isbn, либо (author, title, year)")

    def __call__(self, isbn: str) -> Book:
        """
        Позволяет вызывать библиотеку как функцию для поиска книги по ISBN
        :param isbn: ISBN книги для поиска
        :return: найденная книга
        """
        return self.find_by_isbn(isbn)

    def __contains__(self, isbn: str) -> bool:
        """
        Проверяет наличие книги в библиотеке по ISBN
        :param isbn: ISBN книги для проверки
        :return: True если книга найдена, False иначе
        """
        return isbn in self.indexes
