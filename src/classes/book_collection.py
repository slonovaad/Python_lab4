from collections import UserList, defaultdict
from src.constants.messages_constants import NOT_FOUND_MESSAGE
from src.classes.book import Book


class BookCollection(UserList):
    """Класс коллекции книг"""

    def __init__(self, *args):
        super().__init__(*args)
        self.counts = defaultdict(int)
        for book in self.data:
            self.counts[str(book)] += 1

    def __contains__(self, book):
        return self.counts[str(book)] != 0

    def __str__(self):
        result = ""
        for index, item in enumerate(self.data):
            result += f"{index + 1}) {item}\n"
        return result[:-1]

    def counts_decrement(self, book: Book) -> None:
        """Метод, уменьшающий значение количества повторов данной книги в словаре-счётчике
        :param book: Книга, для которой уменьшается количество"""
        str_book = str(book)
        self.counts[str_book] -= 1
        if self.counts[str_book] == 0:
            del self.counts[str_book]

    def counts_increment(self, book):
        """Метод, увеличивающий значение количества повторов данной книги в словаре-счётчике
        :param book: Книга, для которой увеличивается количество"""
        self.counts[str(book)] += 1

    def append(self, item: Book) -> None:
        """Метод, добавляющий книгу в конец коллекции
        :param item: Добавляемая книга"""
        super().append(item)
        self.counts_increment(item)

    def insert(self, index: int, item: Book) -> None:
        """Метод, добавляющий книгу на указанную позицию в коллекции
        :param index: Индекс, на который происходит вставка
        :param item: Добавляемая книга"""
        super().insert(index, item)
        self.counts_increment(item)

    def remove(self, item: Book) -> None:
        """Метод, удаляющий книгу из коллекции
        :param item: Удаляемая книга"""
        try:
            super().remove(item)
        except ValueError:
            raise ValueError(NOT_FOUND_MESSAGE)
        self.counts_decrement(item)
