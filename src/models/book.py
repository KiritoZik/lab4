class Book:
    """
    Класс книги.
    Представляет книгу с названием, автором, годом издания, жанром и ISBN.
    Все поля валидируются при создании объекта.
    """
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str) -> None:
        self._validate_title(title)
        self._validate_author(author)
        self._validate_year(year)
        self._validate_genre(genre)
        self._validate_isbn(isbn)

        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isbn = isbn

    @staticmethod
    def _validate_title(title: str) -> None:
        """
        Валидирует название книги
        :param title: название для валидации
        :return: None
        """
        if not isinstance(title, str):
            raise TypeError("title должен быть строкой")
        if not title.strip():
            raise ValueError("title не может быть пустым")

    @staticmethod
    def _validate_author(author: str) -> None:
        """
        Валидирует автора книги
        :param author: автор для валидации
        :return: None
        """
        if not isinstance(author, str):
            raise TypeError("author должен быть строкой")
        if not author.strip():
            raise ValueError("author не может быть пустым")

    @staticmethod
    def _validate_year(year: int) -> None:
        """
        Валидирует год издания книги
        :param year: год для валидации
        :return: None
        """
        if not isinstance(year, int):
            raise TypeError("year должен быть целым числом")
        from datetime import datetime
        current_year = datetime.now().year
        if year < 0 or year > current_year + 1:
            raise ValueError(f"year должен быть в диапазоне от 0 до {current_year + 1}")

    @staticmethod
    def _validate_genre(genre: str) -> None:
        """
        Валидирует жанр книги
        :param genre: жанр для валидации
        :return: None
        """
        if not isinstance(genre, str):
            raise TypeError("genre должен быть строкой")
        if not genre.strip():
            raise ValueError("genre не может быть пустым")

    @staticmethod
    def _validate_isbn(isbn: str) -> None:
        """
        Валидирует ISBN книги
        :param isbn: ISBN для валидации
        :return: None
        """
        if not isinstance(isbn, str):
            raise TypeError("isbn должен быть строкой")
        if not isbn.strip():
            raise ValueError("isbn не может быть пустым")

    def __repr__(self) -> str:
        """

        Возвращает строковое представление книги
        :return: строка с информацией о книге
        """
        return f"Название='{self.title}', автор='{self.author}', год={self.year}, жанр='{self.genre}', isbn='{self.isbn}'"
