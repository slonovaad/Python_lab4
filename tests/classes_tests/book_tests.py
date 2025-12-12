import unittest
from unittest.mock import patch, call
from src.classes.book import Book
from src.constants.book_constants import (BOOK_TITLES, BOOK_AUTHORS, BOOK_GENRES,
                                          BOOK_MIN_YEAR, BOOK_MAX_YEAR, )


class BookTests(unittest.TestCase):
    """Тесты для класса книги"""

    def test_init(self):
        title = "Властелин Колец"
        author = "Джон Рональд Руэл Толкин"
        genre = "Фэнтези"
        year = 2010
        isbn = "978-5-12345-111-7"
        book = Book(title, author, year, genre, isbn)
        self.assertEqual(book.title, title)
        self.assertEqual(book.author, author)
        self.assertEqual(book.year, year)
        self.assertEqual(book.genre, genre)
        self.assertEqual(book.isbn, isbn)

    def test_str(self):
        title = "Властелин Колец"
        author = "Джон Рональд Руэл Толкин"
        genre = "Фэнтези"
        year = 2010
        isbn = "978-5-12345-111-7"
        book = Book(title, author, year, genre, isbn)
        self.assertEqual(str(book), f'{author}, "{title}"; {genre}; {year}; {isbn}')

    def test_hash(self):
        title = "Властелин Колец"
        author = "Джон Рональд Руэл Толкин"
        genre = "Фэнтези"
        year = 2010
        isbn = "978-5-12345-111-7"
        book = Book(title, author, year, genre, isbn)
        self.assertEqual(hash(book), hash(f'{author}, "{title}"; {genre}; {year}; {isbn}'))

    def test_eq_one_type(self):
        title = "Властелин Колец"
        author = "Джон Рональд Руэл Толкин"
        genre = "Фэнтези"
        year = 2010
        isbn = "978-5-12345-111-7"
        book1 = Book(title, author, year, genre, isbn)
        book2 = Book(title, author, year, genre, isbn)
        self.assertTrue(book1 == book2)

    def test_eq_diff_type(self):
        title = "Властелин Колец"
        author = "Джон Рональд Руэл Толкин"
        genre = "Фэнтези"
        year = 2010
        isbn = "978-5-12345-111-7"
        book1 = Book(title, author, year, genre, isbn)
        self.assertFalse(book1 == str(book1))

    def test_copy(self):
        title = "Властелин Колец"
        author = "Джон Рональд Руэл Толкин"
        genre = "Фэнтези"
        year = 2010
        isbn = "978-5-12345-111-7"
        book1 = Book(title, author, year, genre, isbn)
        book2 = book1.copy()
        self.assertEqual(book1.title, book2.title)
        self.assertEqual(book1.author, book2.author)
        self.assertEqual(book1.genre, book2.genre)
        self.assertEqual(book1.year, book2.year)
        self.assertEqual(book1.isbn, book2.isbn)

    def test_create_random_book(self):
        with (patch("src.classes.book.choice") as mock_choice,
              patch("src.classes.book.randint") as mock_randint, ):
            title = "Властелин Колец"
            author = "Джон Рональд Руэл Толкин"
            genre = "Фэнтези"
            year = 2010
            isbn = "978-5-12345-111-7"
            mock_choice.side_effect = [title, author, genre]
            mock_randint.side_effect = [2010, 12345, 111, 7]
            book = Book.create_random_book()
            self.assertEqual(book.title, title)
            self.assertEqual(book.author, author)
            self.assertEqual(book.genre, genre)
            self.assertEqual(book.year, year)
            self.assertEqual(book.isbn, isbn)
            self.assertEqual(mock_choice.call_args_list,
                             [call(BOOK_TITLES),
                              call(BOOK_AUTHORS),
                              call(BOOK_GENRES), ])
            self.assertEqual(mock_randint.call_args_list,
                             [call(BOOK_MIN_YEAR, BOOK_MAX_YEAR),
                              call(0, 99999),
                              call(0, 999),
                              call(0, 9)])
