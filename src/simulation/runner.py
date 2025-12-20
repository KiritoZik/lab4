import logging
import random
import time

from src.library.library import Library
from src.models.book import Book
from src.simulation.constants import AUTHORS, GENRES, TITLES, YEARS

logger = logging.getLogger(__name__)


def run_simulation(steps: int = 20, seed: int = -1) -> None:
    """
    Запускает симуляцию работы библиотеки с заданным количеством шагов
    :param steps: количество шагов симуляции
    :param seed: seed для генератора случайных чисел, -1 означает случайный seed
    :return: None
    """
    if seed != -1:
        random.seed(seed)
    logger.info(f"Запуск симуляции: steps={steps}, seed={seed}")
    library = Library()
    create_initial_books(library, count=10)
    print("Начальный каталог библиотеки:")
    print(library.books)
    logger.info("Начальный каталог библиотеки создан")
    logger.info(f"Создано книг: {len(library.books)}")

    events = [event_add_random_book,
              event_remove_random_book,
              event_update_title_book,
              event_search,
              event_get_book,
              event_update_index]

    for step in range(1, steps + 1):
        print("-" * 100)
        print(f"ШАГ {step}", end=" ")
        logger.info(f"Начало шага {step}")
        time.sleep(2)

        event = random.choice(events)
        try:
            event(library)
        except (ValueError, TypeError, KeyError) as e:
            print(f"ОШИБКА: {e}")
            logger.error(f"Ошибка на шаге {step}: {e}")


    print(f"\n{'='*100}")
    print(f"ИТОГОВЫЙ РЕЗУЛЬТАТ: Всего книг в библиотеке - {len(library.books)}")
    if len(library.books) > 0:
        print("\nСписок всех книг:")
        print(library.books)
    logger.info(f"Симуляция завершена. Итого книг: {len(library.books)}")


def create_initial_books(library: Library, count: int = 10) -> None:
    """
    Создает начальный набор книг в библиотеке
    :param library: объект библиотеки для добавления книг
    :param count: количество книг для создания
    :return: None
    """
    used_isbns = set()

    for i in range(count):
        while True:
            isbn = f"978-5-17-{random.randint(100000, 999999)}-{random.randint(0, 9)}"
            if isbn not in used_isbns:
                used_isbns.add(isbn)
                break

        title = random.choice(TITLES)
        author = random.choice(AUTHORS)
        year = random.choice(YEARS)
        genre = random.choice(GENRES)

        book = Book(title, author, year, genre, isbn)
        library.add_book(book)



def event_add_random_book(library: Library) -> None:
    """
    Событие добавления случайной книги в библиотеку
    :param library: объект библиотеки
    :return: None
    """
    title = random.choice(TITLES)
    author = random.choice(AUTHORS)
    year = random.choice(YEARS)
    genre = random.choice(GENRES)
    isbn = f"978-5-17-{random.randint(100000, 999999)}-{random.randint(0, 9)}"

    book = Book(title, author, year, genre, isbn)
    library.add_book(book)
    print("ДОБАВЛЕНИЕ КНИГИ: Добавлена новая книга в библиотеку")
    print(f"   {book}")
    print(f"   Всего книг в библиотеке: {len(library.books)}")
    logger.info(f"Добавлена книга: {book.title}, ISBN: {book.isbn}, всего книг: {len(library.books)}")


def event_remove_random_book(library: Library) -> None:
    """
    Событие удаления случайной книги из библиотеки
    :param library: объект библиотеки
    :return: None
    """
    if len(library.books) == 0:
        print("УДАЛЕНИЕ КНИГИ: Библиотека пуста, удалять нечего")
        logger.warning("Попытка удаления из пустой библиотеки")
        return

    book_to_remove = random.choice(library.books.books_listen)
    library.remove_book_by_isbn(book_to_remove.isbn)
    print("УДАЛЕНИЕ КНИГИ: Книга удалена из библиотеки")
    print(f"   Удалена книга: '{book_to_remove.title}' (ISBN: {book_to_remove.isbn})")
    print(f"   Осталось книг в библиотеке: {len(library.books)}")
    logger.info(f"Удалена книга: {book_to_remove.title}, ISBN: {book_to_remove.isbn}, осталось книг: {len(library.books)}")


def event_update_title_book(library: Library) -> None:
    """
    Событие обновления названия случайной книги в библиотеке
    :param library: объект библиотеки
    :return: None
    """
    if len(library.books) == 0:
        print("ОБНОВЛЕНИЕ КНИГИ: Библиотека пуста, обновлять нечего")
        logger.warning("Попытка обновления в пустой библиотеке")
        return

    book_to_update = random.choice(library.books.books_listen)
    old_title = book_to_update.title
    new_title = random.choice(TITLES)

    library.remove_book_by_isbn(book_to_update.isbn)
    updated_book = Book(new_title, book_to_update.author, book_to_update.year, book_to_update.genre, book_to_update.isbn)
    library.add_book(updated_book)
    print("ОБНОВЛЕНИЕ КНИГИ: Название книги изменено")
    print(f"   Старое название: '{old_title}'")
    print(f"   Новое название: '{new_title}'")
    print(f"   Всего книг в библиотеке: {len(library.books)}")
    logger.info(f"Обновлена книга: '{old_title}' -> '{new_title}', ISBN: {book_to_update.isbn}")


def event_search(library: Library) -> None:
    """
    Событие поиска книг по случайному критерию (автор, жанр, год или комбинация)
    :param library: объект библиотеки
    :return: None
    """
    search_type = random.choice(["author", "genre", "year", "combined"])

    match search_type:
        case "author":
            author = random.choice(AUTHORS)
            result = library.find_by_author(author)
            if len(result) == 0:
                print(f"ПОИСК: Поиск книг по автору '{author}'")
                print("   Книги не найдены")
                logger.info(f"Поиск по автору '{author}': книги не найдены")
            else:
                print(f"ПОИСК: Поиск книг по автору '{author}'")
                print(f"   Найдено книг: {len(result)}")
                print("   Найденные книги:")

                for book in result:
                    print(f"   • {book}")
                logger.info(f"Поиск по автору '{author}': найдено {len(result)} книг")
        case "genre":
            genre = random.choice(GENRES)
            result = library.find_by_genre(genre)
            if len(result) == 0:
                print(f"ПОИСК: Поиск книг по жанру '{genre}'")
                print("   Книги не найдены")
                logger.info(f"Поиск по жанру '{genre}': книги не найдены")
            else:
                print(f"ПОИСК: Поиск книг по жанру '{genre}'")
                print(f"   Найдено книг: {len(result)}")
                print("   Найденные книги:")
                for book in result:
                    print(f"   • {book}")
                logger.info(f"Поиск по жанру '{genre}': найдено {len(result)} книг")
        case "year":
            year = random.choice(YEARS)
            result = library.find_by_year(year)
            if len(result) == 0:
                print(f"ПОИСК: Поиск книг по году издания {year}")
                print("   Книги не найдены")
                logger.info(f"Поиск по году {year}: книги не найдены")
            else:
                print(f"ПОИСК: Поиск книг по году издания {year}")
                print(f"   Найдено книг: {len(result)}")
                print("   Найденные книги:")
                for book in result:
                    print(f"   • {book}")
                logger.info(f"Поиск по году {year}: найдено {len(result)} книг")
        case "combined":
            if len(library.books) > 0 and random.random() < 0.5:
                book_to_search = random.choice(library.books.books_listen)
                author = book_to_search.author
                title = book_to_search.title
                year = book_to_search.year
            else:
                author = random.choice(AUTHORS)
                title = random.choice(TITLES)
                year = random.choice(YEARS)

            try:
                found_book: Book = library.get_book(author=author, title=title, year=year)
                print(f"ПОИСК: Поиск по комбинации критериев (автор='{author}', название='{title}', год={year})")
                print("   Книга найдена:")
                print(f"   • {found_book}")
                logger.info(f"Поиск по комбинации (автор='{author}', название='{title}', год={year}): книга найдена")
            except ValueError as e:
                print(f"ПОИСК: Поиск по комбинации критериев (автор='{author}', название='{title}', год={year})")
                print(f"   Книга не найдена: {e}")
                logger.warning(
                    f"Поиск по комбинации (автор='{author}', название='{title}', год={year}): книга не найдена")


def event_get_book(library: Library) -> None:
    """
    Событие получения книги по ISBN из библиотеки
    :param library: объект библиотеки
    :return: None
    """
    if len(library.books) == 0:
        print("ПОЛУЧЕНИЕ КНИГИ: Библиотека пуста, получить книгу невозможно")
        logger.warning("Попытка получения книги из пустой библиотеки")
        return

    if random.random() < 0.5:
        book = random.choice(library.books.books_listen)
        found_book: Book = library.get_book(isbn=book.isbn)
        print(f"ПОЛУЧЕНИЕ КНИГИ: Поиск по ISBN '{book.isbn}'")
        print("   Книга найдена:")
        print(f"   {found_book}")
        logger.info(f"Получена книга по ISBN '{book.isbn}': {found_book.title}")
    else:
        fake_isbn = f"978-5-17-{random.randint(100000, 999999)}-{random.randint(0, 9)}"
        try:
            retrieved_book: Book = library.get_book(isbn=fake_isbn)
            print(f"ПОЛУЧЕНИЕ КНИГИ: Поиск по ISBN '{fake_isbn}'")
            print("   Книга найдена:")
            print(f"   {retrieved_book}")
            logger.info(f"Получена книга по ISBN '{fake_isbn}': {retrieved_book.title}")
        except (KeyError, ValueError):
            print(f"ПОЛУЧЕНИЕ КНИГИ: Поиск по ISBN '{fake_isbn}'")
            print("   Книга с таким ISBN не найдена в библиотеке")
            logger.warning(f"Книга с ISBN '{fake_isbn}' не найдена")


def event_update_index(library: Library) -> None:
    """
    Событие обновления индексов библиотеки
    :param library: объект библиотеки
    :return: None
    """
    library.update_index()
    isbn_count = len(library.indexes)
    print("ОБНОВЛЕНИЕ ИНДЕКСОВ: Индексы библиотеки обновлены")
    print(f"   Всего книг: {len(library.books)}")
    print(f"   Всего индексов: {isbn_count}")
    logger.info(f"Обновлены индексы: книг={len(library.books)}, индексов={isbn_count}")
