from abc import ABC, abstractmethod
from typing import Any, Iterator

from src.models.book import Book


class BaseCollection(ABC):
    """
    Абстрактный базовый класс для коллекций книг.
    """

    @abstractmethod
    def add(self, book: Book) -> None:
        """
        Добавляет книгу в коллекцию
        :param book: объект книги для добавления
        :return: None
        """
        pass

    @abstractmethod
    def remove(self, book_or_isbn: Book|str) -> Book | None:
        """
        Удаляет книгу из коллекции по объекту или ISBN
        :param book_or_isbn: объект книги или ISBN для удаления
        :return: удаленная книга или None, если книга не найдена
        """
        pass

    @abstractmethod
    def __len__(self) -> int:
        """
        Возвращает количество книг в коллекции
        :return: количество книг
        """
        pass

    @abstractmethod
    def __iter__(self) -> Iterator[Book]:
        """
        Возвращает итератор по книгам в коллекции
        :return: итератор по книгам
        """
        pass

    @abstractmethod
    def __getitem__(self, key: Any) -> Any:
        """
        Обеспечивает доступ к элементам коллекции по ключу
        :param key: ключ для доступа к элементу
        :return: элемент коллекции или коллекция элементов
        """
        pass

    @abstractmethod
    def __contains__(self, item: Book | str) -> bool:
        """
        Проверяет наличие книги в коллекции по объекту или ISBN
        :param item: объект книги или ISBN для проверки
        :return: True если книга найдена, False иначе
        """
        pass
