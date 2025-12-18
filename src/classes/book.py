from random import randint, choice
from src.constants.book_constants import (BOOK_TITLES, BOOK_AUTHORS, BOOK_GENRES,
                                          BOOK_MIN_YEAR, BOOK_MAX_YEAR)


class Book:
    """Класс книги"""

    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str) -> None:
        """Конструктор класса
        :param title: название
        :param author: автор
        :param year: год выпуска
        :param genre: жанр
        :param isbn: isbn"""
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isbn = isbn

    def __str__(self) -> str:
        """Метод, преобразующий информацию о книге в строку"""
        return f'{self.author}, "{self.title}"; {self.genre}; {self.year}; {self.isbn}'

    def __hash__(self) -> int:
        return hash(str(self))

    def __eq__(self, other) -> bool:
        if not isinstance(other, Book):
            return False
        return self.title == other.title and self.author == other.author and self.year == other.year and self.genre == other.genre and self.isbn == other.isbn

    def copy(self):
        """Метод, создающий копию книги"""
        return Book(self.title, self.author, self.year, self.genre, self.isbn)

    @staticmethod
    def create_random_book():
        """Метод, создающий книгу со случайной информацией"""
        title = choice(BOOK_TITLES)
        author = choice(BOOK_AUTHORS)
        year = randint(BOOK_MIN_YEAR, BOOK_MAX_YEAR)
        genre = choice(BOOK_GENRES)
        isbn = f"978-5-{randint(0, 99999):05}-{randint(0, 999):03}-{randint(0, 9)}"
        return Book(author, title, year, genre, isbn)
