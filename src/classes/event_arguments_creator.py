from random import choice, randint
from src.constants.book_constants import (BOOK_TITLES, BOOK_AUTHORS, BOOK_GENRES,
                                          BOOK_MIN_YEAR, BOOK_MAX_YEAR, )
from src.classes.book import Book
from src.classes.library import Library


class EventArgumentsCreator:
    """Класс для генерации аргументов событий"""

    def __init__(self, library: Library):
        self.library = library

    @staticmethod
    def create_value_by_type(value_type: str) -> str | int:
        """Функция, генерирующая случайное название/автора/год/жанр
        :param value_type: Какой атрибут необходимо сгенерировать
        :return: Сгенерированный атрибут"""
        match value_type:
            case "title":
                return choice(BOOK_TITLES)
            case "author":
                return choice(BOOK_AUTHORS)
            case "year":
                return randint(BOOK_MIN_YEAR, BOOK_MAX_YEAR)
            case "genre":
                return choice(BOOK_GENRES)
        raise ValueError("Invalid value_type")

    def create_delete_arguments(self) -> tuple[tuple[Book], str]:
        """Функция, генерирующая аргументы для события удаления книги
        Генерируемые аргументы: случайная книга из библиотеки
        :return: Кортеж аргументов, печатное представление аргументов"""
        if self.library.is_empty():
            book = Book.create_random_book()
        else:
            book = choice(self.library.books)
        return tuple([book]), str(book)

    def create_add_arguments(self) -> tuple[tuple[Book], str]:
        """Функция, генерирующая аргументы для события добавления книги
        Генерируемые аргументы: случайная книга
        :return: Кортеж аргументов, печатное представление аргументов"""
        book = Book.create_random_book()
        return tuple([book]), str(book)

    def create_find_arguments(self) -> tuple[tuple[int | str, str], str]:
        """Функция, генерирующая аргументы для события поиска книг
        Генерируемые аргументы: атрибут, по которому ведётся поиск; значение атрибута
        :return: Кортеж аргументов, печатное представление аргументов"""
        value_type = choice(["title", "author", "year", "genre"])
        value = EventArgumentsCreator.create_value_by_type(value_type)
        return (value, value_type), f'{value_type} is "{value}"'

    def create_change_arguments(self) -> tuple[tuple[int, str, int | str], str]:
        """Функция, генерирующая аргументы для события изменения книги
        Генерируемые аргументы: индекс изменяемой книги; изменяемый атрибут; новое значение атрибута
        :return: Кортеж аргументов, печатное представление аргументов"""
        value_type = choice(["title", "author", "year", "genre"])
        value = EventArgumentsCreator.create_value_by_type(value_type)
        position = 1
        if len(self.library) > 0:
            position = randint(1, len(self.library))
        return (position, value_type, value), f'for {position} set {value_type} to "{value}"'

    def create_get_arguments(self) -> tuple[tuple[str, str], str]:
        """Функция, генерирующая аргументы для события получения книги
        Генерируемые аргументы: название; автор
        :return: Кортеж аргументов, печатное представление аргументов"""
        if self.library.is_empty():
            title = EventArgumentsCreator.create_value_by_type('title')
            author = EventArgumentsCreator.create_value_by_type('author')
            return (title, author), f'{author}, "{title}"'
        titles_list = []
        for title in self.library.title_index:
            titles_list += [title] * len(self.library.title_index[title])
        authors_list = []
        for author in self.library.author_index:
            authors_list += [author] * len(self.library.author_index[author])
        title = choice(titles_list)
        author = choice(authors_list)
        return (title, author), f'{author}, "{title}"'
