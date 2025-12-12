from src.classes.book_collection import BookCollection
from src.classes.book import Book
from src.classes.indexdict import IndexDict
from src.constants.messages_constants import (NOT_FOUND_MESSAGE,
                                              MORE_THAN_ONE_MESSAGE,
                                              EMPTY_LIBRARY)


class Library:
    """Класс библиотеки"""

    def __init__(self) -> None:
        self.books = BookCollection()
        self.title_index = IndexDict("title")
        self.author_index = IndexDict("author")
        self.year_index = IndexDict("year")
        self.genre_index = IndexDict("genre")
        self.isbn_index = IndexDict("isbn")

    def __len__(self) -> int:
        return len(self.books)

    def __str__(self) -> str:
        return str(self.books) if len(self) else EMPTY_LIBRARY

    def is_empty(self) -> bool:
        """Метод, проверяющий, пустая ли библиотека
        :return: False, если непустая, True, если пустая"""
        return len(self) == 0

    def add_book(self, book: Book, position: int = -1) -> None:
        """Метод, добавляющий книгу в библиотеку
        :param book: Добавляемая книга
        :param position: Позиция, на которую добавляется книга
        (-1 для добавления в конец, нумерация с нуля)"""
        book = book.copy()
        if position == -1:
            self.books.append(book)
        else:
            self.books.insert(position, book)
        self.title_index.add_book(book)
        self.author_index.add_book(book)
        self.year_index.add_book(book)
        self.genre_index.add_book(book)
        self.isbn_index.add_book(book)

    def delete_book(self, book: Book) -> None:
        """Метод для удаления книги из библиотеки
        :param book: Удаляемая книга"""
        self.books.remove(book)
        if book not in self.books:
            self.title_index.delete_book(book)
            self.author_index.delete_book(book)
            self.year_index.delete_book(book)
            self.genre_index.delete_book(book)
            self.isbn_index.delete_book(book)

    def find_books(self, value: str | int, value_type: str) -> BookCollection:
        """Метод, выполняющий поиск книг по определённому атрибуту
        :param value: Значение атрибута
        :param value_type: Атрибут, по которому выполняется поиск (название/автор/жанр/год)
        :return: Коллекция книг, подходящих под условие"""
        index = getattr(self, f"{value_type}_index")
        if value in index:
            return BookCollection(index[value])
        raise ValueError(NOT_FOUND_MESSAGE)

    def get_book(self, title: str, author: str) -> Book:
        """Метод для получения книги по названию и автору
        :param title: Название
        :param author: Автор
        :return: Книга с соответствующими автором и названием"""
        if title in self.title_index and author in self.author_index:
            suitable = self.title_index[title] & self.author_index[author]
            if len(suitable) == 0:
                raise ValueError(NOT_FOUND_MESSAGE)
            if len(suitable) > 1:
                raise ValueError(MORE_THAN_ONE_MESSAGE)
            book = list(suitable)[0]
            self.delete_book(book)
            return book
        else:
            raise ValueError(NOT_FOUND_MESSAGE)

    def change_book(self, position: int, value_type: str, value: str | int) -> None:
        """Метод для изменения книги
        :param position: Порядковый номер изменяемой книги
        :param value_type: Изменяемый атрибут (название/автор/жанр/год)
        :param value: Новое значение"""
        if position > len(self) or position < 1:
            raise IndexError(NOT_FOUND_MESSAGE)
        position -= 1
        old_book = self.books[position]
        new_book = old_book.copy()
        setattr(new_book, value_type, value)
        self.delete_book(old_book)
        self.add_book(new_book, position)
