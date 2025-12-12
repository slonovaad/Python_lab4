from collections import UserDict

from src.classes.book import Book


class IndexDict(UserDict):
    """Класс индекса книг"""

    def __init__(self, index_param: str) -> None:
        """Конструктор класса
        :param index_param: атрибут, по которому ведётся индексирование"""
        super().__init__()
        self.index_param = index_param

    def __str__(self) -> str:
        result = ""
        for key in self.data:
            result += f"{self.index_param}: {key}\n"
            for book in self.data[key]:
                result += f"{book}\n"
        return result[:-1]

    def add_book(self, book: Book) -> None:
        """Метод, добавляющий книгу в индекс
        :param book: Добавляемая книга"""
        key = getattr(book, self.index_param)
        if key not in self.data:
            self.data[key] = set()
        self.data[key].add(book)

    def delete_book(self, book):
        """Метод, удаляющий книгу из индекса
        :param book: Удаляемая книга"""
        key = getattr(book, self.index_param)
        self.data[key].remove(book)
        if len(self.data[key]) == 0:
            del self.data[key]
