import unittest
from collections import defaultdict
from src.classes.book_collection import BookCollection
from src.classes.book import Book


class BookCollectionTests(unittest.TestCase):
    """Тесты для класса коллекции книг"""

    def test_init_empty(self):
        book_collection = BookCollection()
        self.assertEqual(book_collection.data, [])
        self.assertEqual(book_collection.counts, defaultdict())

    def test_init_not_empty(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book1, book2])
        self.assertEqual(book_collection.data, [book1, book2])
        self.assertEqual(book_collection.counts, {str(book1): 1, str(book2): 1})

    def test_str(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book1, book2])
        self.assertEqual(str(book_collection), f"1) {book1}\n2) {book2}")

    def test_counts_decrement_without_del(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book1, book2, book1])
        self.assertEqual(book_collection.counts, {str(book1): 2, str(book2): 1})
        book_collection.counts_decrement(book1)
        self.assertEqual(book_collection.counts, {str(book1): 1, str(book2): 1})

    def test_counts_decrement_with_del(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book1, book2])
        self.assertEqual(book_collection.counts, {str(book1): 1, str(book2): 1})
        book_collection.counts_decrement(book1)
        self.assertEqual(book_collection.counts, {str(book2): 1})

    def test_counts_increment_without_add(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book1, book2, book1])
        self.assertEqual(book_collection.counts, {str(book1): 2, str(book2): 1})
        book_collection.counts_increment(book1)
        self.assertEqual(book_collection.counts, {str(book1): 3, str(book2): 1})

    def test_counts_increment_with_add(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book2])
        self.assertEqual(book_collection.counts, {str(book2): 1})
        book_collection.counts_increment(book1)
        self.assertEqual(book_collection.counts, {str(book1): 1, str(book2): 1})

    def test_contains_added_in_init(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book1, book2])
        self.assertTrue(book1 in book_collection)
        self.assertTrue(book2 in book_collection)

    def test_contains_false(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book3 = Book.create_random_book()
        book_collection = BookCollection([book1, book2])
        self.assertFalse(book3 in book_collection)

    def test_append(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection()
        book_collection.append(book1)
        book_collection.append(book2)
        self.assertEqual(book_collection.data, [book1, book2])
        self.assertEqual(book_collection.counts, {str(book1): 1, str(book2): 1})

    def test_contains_after_append(self):
        book1 = Book.create_random_book()
        book_collection = BookCollection()
        book_collection.append(book1)
        self.assertTrue(book1 in book_collection)

    def test_insert(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book1, book1])
        book_collection.insert(1, book2)
        self.assertEqual(book_collection.data, [book1, book2, book1])
        self.assertEqual(book_collection.counts, {str(book1): 2, str(book2): 1})

    def test_contains_after_insert(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book1, book1])
        book_collection.insert(1, book2)
        self.assertTrue(book2 in book_collection)

    def test_remove_with_del(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book1, book2])
        book_collection.remove(book2)
        self.assertEqual(book_collection.data, [book1])
        self.assertEqual(book_collection.counts, {str(book1): 1})
        self.assertFalse(book2 in book_collection)

    def test_remove_without_del(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book1, book2, book1])
        book_collection.remove(book1)
        self.assertEqual(book_collection.data, [book2, book1])
        self.assertEqual(book_collection.counts, {str(book1): 1, str(book2): 1})
        self.assertTrue(book1 in book_collection)

    def test_remove_incorrect(self):
        book1 = Book.create_random_book()
        book2 = Book.create_random_book()
        book_collection = BookCollection([book1, book1])
        self.assertRaises(ValueError, book_collection.remove, book2)
