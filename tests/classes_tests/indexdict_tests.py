import unittest
from src.classes.indexdict import IndexDict
from src.classes.book import Book


class IndexDictTests(unittest.TestCase):
    """Тесты для класса коллекции индекса"""

    def test_init(self):
        index_dict = IndexDict('title')
        self.assertEqual(index_dict.data, dict())
        self.assertEqual(index_dict.index_param, 'title')

    def test_add_book(self):
        book1 = Book.create_random_book()
        index_dict = IndexDict('title')
        index_dict.add_book(book1)
        index_dict.add_book(book1)
        self.assertEqual(index_dict.data, {book1.title: {book1}})

    def test_str(self):
        book1 = Book.create_random_book()
        index_dict = IndexDict('title')
        index_dict.add_book(book1)
        self.assertEqual(str(index_dict), f"title: {book1.title}\n{book1}")

    def test_delete_book_without_del(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        setattr(book2, 'title', book1.title)
        index_dict = IndexDict('title')
        index_dict.add_book(book1)
        index_dict.add_book(book2)
        self.assertEqual(index_dict.data, {book1.title: {book1, book2}})
        index_dict.delete_book(book1)
        self.assertEqual(index_dict.data, {book1.title: {book2}})

    def test_delete_book_with_del(self):
        book1 = Book.create_random_book()
        index_dict = IndexDict('title')
        index_dict.add_book(book1)
        self.assertEqual(index_dict.data, {book1.title: {book1}})
        index_dict.delete_book(book1)
        self.assertEqual(index_dict.data, dict())
