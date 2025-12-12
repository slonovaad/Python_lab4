import unittest
from src.classes.book_collection import BookCollection
from src.classes.indexdict import IndexDict
from src.classes.book import Book
from src.classes.library import Library
from src.constants.messages_constants import EMPTY_LIBRARY


class LibraryTests(unittest.TestCase):
    """Тесты для класса библиотеки"""

    def test_init(self):
        library = Library()
        self.assertEqual(library.books, BookCollection())
        self.assertEqual(library.title_index, IndexDict('title'))
        self.assertEqual(library.author_index, IndexDict('author'))
        self.assertEqual(library.year_index, IndexDict('year'))
        self.assertEqual(library.genre_index, IndexDict('genre'))
        self.assertEqual(library.isbn_index, IndexDict('isbn'))

    def test_str_empty(self):
        library = Library()
        self.assertEqual(str(library), EMPTY_LIBRARY)

    def test_is_empty_true(self):
        library = Library()
        self.assertTrue(library.is_empty())

    def test_len_is_zero(self):
        library = Library()
        self.assertEqual(len(library), 0)

    def test_add_book_to_end(self):
        library = Library()
        book1 = Book('Властелин Колец', 'Джон Рональд Руэл Толкин',
                     2010, 'Фэнтези', '978-5-12345-111-7')
        book2 = Book('Сильмариллион', 'Джон Рональд Руэл Толкин',
                     2013, 'Фэнтези', '978-5-54321-222-7')
        library.add_book(book1)
        library.add_book(book2)
        self.assertEqual(library.books, BookCollection([book1, book2]))
        self.assertEqual(library.title_index.data, {'Властелин Колец': {book1}, 'Сильмариллион': {book2}})
        self.assertEqual(library.author_index.data, {'Джон Рональд Руэл Толкин': {book1, book2}})
        self.assertEqual(library.year_index.data, {2010: {book1}, 2013: {book2}})
        self.assertEqual(library.genre_index.data, {'Фэнтези': {book1, book2}})
        self.assertEqual(library.isbn_index.data, {'978-5-12345-111-7': {book1}, '978-5-54321-222-7': {book2}})

    def test_add_book_to_position(self):
        library = Library()
        book1 = Book('Властелин Колец', 'Джон Рональд Руэл Толкин',
                     2010, 'Фэнтези', '978-5-12345-111-7')
        book2 = Book('Сильмариллион', 'Джон Рональд Руэл Толкин',
                     2013, 'Фэнтези', '978-5-54321-222-7')
        library.add_book(book1, 0)
        library.add_book(book2, 0)
        self.assertEqual(library.books, BookCollection([book2, book1]))
        self.assertEqual(library.title_index.data, {'Властелин Колец': {book1}, 'Сильмариллион': {book2}})
        self.assertEqual(library.author_index.data, {'Джон Рональд Руэл Толкин': {book1, book2}})
        self.assertEqual(library.year_index.data, {2010: {book1}, 2013: {book2}})
        self.assertEqual(library.genre_index.data, {'Фэнтези': {book1, book2}})
        self.assertEqual(library.isbn_index.data, {'978-5-12345-111-7': {book1}, '978-5-54321-222-7': {book2}})

    def test_is_empty_false(self):
        library = Library()
        book1 = Book('Властелин Колец', 'Джон Рональд Руэл Толкин',
                     2010, 'Фэнтези', '978-5-12345-111-7')
        book2 = Book('Сильмариллион', 'Джон Рональд Руэл Толкин',
                     2013, 'Фэнтези', '978-5-54321-222-7')
        library.add_book(book1)
        library.add_book(book2)
        self.assertFalse(library.is_empty())

    def test_len_is_not_zero(self):
        library = Library()
        book1 = Book('Властелин Колец', 'Джон Рональд Руэл Толкин',
                     2010, 'Фэнтези', '978-5-12345-111-7')
        book2 = Book('Сильмариллион', 'Джон Рональд Руэл Толкин',
                     2013, 'Фэнтези', '978-5-54321-222-7')
        library.add_book(book1)
        library.add_book(book2)
        self.assertEqual(len(library), 2)

    def test_str_not_empty(self):
        library = Library()
        book1 = Book('Властелин Колец', 'Джон Рональд Руэл Толкин',
                     2010, 'Фэнтези', '978-5-12345-111-7')
        book2 = Book('Сильмариллион', 'Джон Рональд Руэл Толкин',
                     2013, 'Фэнтези', '978-5-54321-222-7')
        library.add_book(book1)
        library.add_book(book2)
        self.assertEqual(str(library), str(BookCollection([book1, book2])))

    def test_find_books_not_found(self):
        library = Library()
        book1 = Book('Властелин Колец', 'Джон Рональд Руэл Толкин',
                     2010, 'Фэнтези', '978-5-12345-111-7')
        book2 = Book('Сильмариллион', 'Джон Рональд Руэл Толкин',
                     2013, 'Фэнтези', '978-5-54321-222-7')
        book3 = Book('Братья Карамазовы', 'Фёдор Достоевский',
                     2011, 'Философский роман', '978-5-55555-111-7')
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)
        self.assertRaises(ValueError, library.find_books, 'Артур Конан Дойл', 'author')

    def test_find_books(self):
        library = Library()
        book1 = Book('Властелин Колец', 'Джон Рональд Руэл Толкин',
                     2010, 'Фэнтези', '978-5-12345-111-7')
        book2 = Book('Сильмариллион', 'Джон Рональд Руэл Толкин',
                     2013, 'Фэнтези', '978-5-54321-222-7')
        book3 = Book('Братья Карамазовы', 'Фёдор Достоевский',
                     2011, 'Философский роман', '978-5-55555-111-7')
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)
        self.assertEqual(library.find_books('Фёдор Достоевский', 'author'),
                         BookCollection([book3]))

    def test_get_book_author_not_exists(self):
        library = Library()
        book1 = Book('Властелин Колец', 'Джон Рональд Руэл Толкин',
                     2010, 'Фэнтези', '978-5-12345-111-7')
        book2 = Book('Сильмариллион', 'Джон Рональд Руэл Толкин',
                     2013, 'Фэнтези', '978-5-54321-222-7')
        book3 = Book('Братья Карамазовы', 'Фёдор Достоевский',
                     2011, 'Философский роман', '978-5-55555-111-7')
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)
        self.assertRaises(ValueError, library.get_book, 'Братья Карамазовы', 'Артур Конан Дойл')

    def test_get_book_title_not_exists(self):
        library = Library()
        book1 = Book('Властелин Колец', 'Джон Рональд Руэл Толкин',
                     2010, 'Фэнтези', '978-5-12345-111-7')
        book2 = Book('Сильмариллион', 'Джон Рональд Руэл Толкин',
                     2013, 'Фэнтези', '978-5-54321-222-7')
        book3 = Book('Братья Карамазовы', 'Фёдор Достоевский',
                     2011, 'Философский роман', '978-5-55555-111-7')
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)
        self.assertRaises(ValueError, library.get_book, 'Хоббит', 'Джон Рональд Руэл Толкин')

    def test_get_book_book_not_found(self):
        library = Library()
        book1 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                     2010, 'Фантастика', '978-5-12345-111-7')
        book2 = Book('Дети капитана Гранта', 'Жюль Габриэль Верн',
                     2013, 'Приключенческий роман', '978-5-54321-222-7')
        book3 = Book('Пикник на обочине', 'Аркадий и Борис Стругацкие',
                     2011, 'Фантастика', '978-5-55555-111-7')
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)
        self.assertRaises(ValueError, library.get_book, 'Открытие Рафлза Хоу', 'Аркадий и Борис Стругацкие')

    def test_get_book_book_more_than_one_different(self):
        library = Library()
        book1 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                     2010, 'Фантастика', '978-5-12345-111-7')
        book2 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                     2013, 'Приключенческий роман', '978-5-54321-222-7')
        book3 = Book('Пикник на обочине', 'Аркадий и Борис Стругацкие',
                     2011, 'Фантастика', '978-5-55555-111-7')
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)
        self.assertRaises(ValueError, library.get_book, 'Открытие Рафлза Хоу', 'Артур Конан Дойл')

    def test_get_book_book_correct(self):
        library = Library()
        book1 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                     2010, 'Фантастика', '978-5-12345-111-7')
        book2 = Book('Затерянный мир', 'Артур Конан Дойл',
                     2013, 'Приключенческий роман', '978-5-54321-222-7')
        book3 = Book('Пикник на обочине', 'Аркадий и Борис Стругацкие',
                     2011, 'Фантастика', '978-5-55555-111-7')
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)
        self.assertEqual(library.get_book('Открытие Рафлза Хоу', 'Артур Конан Дойл'),
                         book1)
        self.assertEqual(library.books, BookCollection([book2, book3]))

    def test_get_book_book_correct_more_than_one(self):
        library = Library()
        book1 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                     2010, 'Фантастика', '978-5-12345-111-7')
        book2 = Book('Затерянный мир', 'Артур Конан Дойл',
                     2013, 'Приключенческий роман', '978-5-54321-222-7')
        book3 = Book('Пикник на обочине', 'Аркадий и Борис Стругацкие',
                     2011, 'Фантастика', '978-5-55555-111-7')
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book1)
        library.add_book(book3)
        self.assertEqual(library.get_book('Открытие Рафлза Хоу', 'Артур Конан Дойл'),
                         book1)
        self.assertEqual(library.books, BookCollection([book2, book1, book3]))

    def test_change_book_position_less_than_one(self):
        library = Library()
        book1 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                     2010, 'Фантастика', '978-5-12345-111-7')
        book2 = Book('Затерянный мир', 'Артур Конан Дойл',
                     2013, 'Приключенческий роман', '978-5-54321-222-7')
        book3 = Book('Пикник на обочине', 'Аркадий и Борис Стругацкие',
                     2011, 'Фантастика', '978-5-55555-111-7')
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)
        self.assertRaises(IndexError, library.change_book, 0, 'title', 'Маракотова Бездна')

    def test_change_book_position_more_than_len(self):
        library = Library()
        book1 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                     2010, 'Фантастика', '978-5-12345-111-7')
        book2 = Book('Затерянный мир', 'Артур Конан Дойл',
                     2013, 'Приключенческий роман', '978-5-54321-222-7')
        book3 = Book('Пикник на обочине', 'Аркадий и Борис Стругацкие',
                     2011, 'Фантастика', '978-5-55555-111-7')
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)
        self.assertRaises(IndexError, library.change_book, 4, 'title', 'Маракотова Бездна')

    def test_change_book_correct(self):
        library = Library()
        book1 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                     2010, 'Фантастика', '978-5-12345-111-7')
        book2 = Book('Затерянный мир', 'Артур Конан Дойл',
                     2013, 'Приключенческий роман', '978-5-54321-222-7')
        book3 = Book('Пикник на обочине', 'Аркадий и Борис Стругацкие',
                     2011, 'Фантастика', '978-5-55555-111-7')
        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)
        library.change_book(2, 'title', 'Маракотова Бездна')
        book2_new = Book('Маракотова Бездна', 'Артур Конан Дойл',
                         2013, 'Приключенческий роман', '978-5-54321-222-7')
        self.assertEqual(library.books, BookCollection([book1, book2_new, book3]))
