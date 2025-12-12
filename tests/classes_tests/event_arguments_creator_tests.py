import unittest
from unittest.mock import patch, call
from src.classes.book import Book
from src.classes.library import Library
from src.classes.event_arguments_creator import EventArgumentsCreator
from src.constants.book_constants import (BOOK_TITLES, BOOK_AUTHORS, BOOK_GENRES,
                                          BOOK_MIN_YEAR, BOOK_MAX_YEAR, )


class EventArgumentsCreatorTests(unittest.TestCase):
    """Тесты для класса, генерирующего аргументы событий"""

    def test_init(self):
        library = Library()
        event_arguments_creator = EventArgumentsCreator(library)
        self.assertEqual(id(event_arguments_creator.library), id(library))

    def test_create_value_by_type_title(self):
        with patch('src.classes.event_arguments_creator.choice') as mock_choice:
            EventArgumentsCreator.create_value_by_type('title')
            mock_choice.assert_called_once_with(BOOK_TITLES)

    def test_create_value_by_type_author(self):
        with patch('src.classes.event_arguments_creator.choice') as mock_choice:
            EventArgumentsCreator.create_value_by_type('author')
            mock_choice.assert_called_once_with(BOOK_AUTHORS)

    def test_create_value_by_type_genre(self):
        with patch('src.classes.event_arguments_creator.choice') as mock_choice:
            EventArgumentsCreator.create_value_by_type('genre')
            mock_choice.assert_called_once_with(BOOK_GENRES)

    def test_create_value_by_type_year(self):
        with patch('src.classes.event_arguments_creator.randint') as mock_randint:
            EventArgumentsCreator.create_value_by_type('year')
            mock_randint.assert_called_once_with(BOOK_MIN_YEAR, BOOK_MAX_YEAR)

    def test_create_value_by_type_unknown_type(self):
        self.assertRaises(ValueError,
                          EventArgumentsCreator.create_value_by_type, 'other_type')

    def test_create_delete_arguments_empty_library(self):
        with patch('src.classes.event_arguments_creator.Book.create_random_book') as mock_random_book:
            library = Library()
            event_arguments_creator = EventArgumentsCreator(library)
            book1 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                         2010, 'Фантастика', '978-5-12345-111-7')
            mock_random_book.return_value = book1
            args, printed_args = event_arguments_creator.create_delete_arguments()
            mock_random_book.assert_called_once()
            self.assertEqual(args, tuple([book1]))
            self.assertEqual(printed_args, str(book1))

    def test_create_delete_arguments(self):
        with patch('src.classes.event_arguments_creator.choice') as mock_choice:
            library = Library()
            event_arguments_creator = EventArgumentsCreator(library)
            book1 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                         2010, 'Фантастика', '978-5-12345-111-7')
            book2 = Book('Затерянный мир', 'Артур Конан Дойл',
                         2013, 'Приключенческий роман', '978-5-54321-222-7')
            book3 = Book('Пикник на обочине', 'Аркадий и Борис Стругацкие',
                         2011, 'Фантастика', '978-5-55555-111-7')
            library.add_book(book1)
            library.add_book(book2)
            library.add_book(book3)
            mock_choice.return_value = book1
            args, printed_args = event_arguments_creator.create_delete_arguments()
            mock_choice.assert_called_once_with(library.books)
            self.assertEqual(args, tuple([book1]))
            self.assertEqual(printed_args, str(book1))

    def test_create_add_arguments(self):
        with patch('src.classes.event_arguments_creator.Book.create_random_book') as mock_random_book:
            library = Library()
            event_arguments_creator = EventArgumentsCreator(library)
            book1 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                         2010, 'Фантастика', '978-5-12345-111-7')
            mock_random_book.return_value = book1
            args, printed_args = event_arguments_creator.create_add_arguments()
            mock_random_book.assert_called_once()
            self.assertEqual(args, tuple([book1]))
            self.assertEqual(printed_args, str(book1))

    def test_create_find_arguments(self):
        with (patch('src.classes.event_arguments_creator.choice') as mock_choice,
              patch(
                  'src.classes.event_arguments_creator.EventArgumentsCreator.create_value_by_type') as mock_create_value):
            library = Library()
            event_arguments_creator = EventArgumentsCreator(library)
            mock_choice.return_value = 'title'
            mock_create_value.return_value = 'Братья Карамазовы'
            args, printed_args = event_arguments_creator.create_find_arguments()
            mock_choice.assert_called_once_with(["title", "author", "year", "genre"])
            mock_create_value.assert_called_once_with('title')
            self.assertEqual(args, ('Братья Карамазовы', 'title'))
            self.assertEqual(printed_args, 'title is "Братья Карамазовы"')

    def test_create_change_arguments_empty_lib(self):
        with (patch('src.classes.event_arguments_creator.choice') as mock_choice,
              patch('src.classes.event_arguments_creator.randint') as mock_randint,
              patch(
                  'src.classes.event_arguments_creator.EventArgumentsCreator.create_value_by_type') as mock_create_value):
            library = Library()
            event_arguments_creator = EventArgumentsCreator(library)
            mock_choice.return_value = 'title'
            mock_create_value.return_value = 'Братья Карамазовы'
            args, printed_args = event_arguments_creator.create_change_arguments()
            mock_choice.assert_called_once_with(["title", "author", "year", "genre"])
            mock_create_value.assert_called_once_with('title')
            mock_randint.assert_not_called()
            self.assertEqual(args, (1, 'title', 'Братья Карамазовы'))
            self.assertEqual(printed_args, 'for 1 set title to "Братья Карамазовы"')

    def test_create_change_arguments_not_empty_lib(self):
        with (patch('src.classes.event_arguments_creator.choice') as mock_choice,
              patch('src.classes.event_arguments_creator.randint') as mock_randint,
              patch(
                  'src.classes.event_arguments_creator.EventArgumentsCreator.create_value_by_type') as mock_create_value):
            library = Library()
            event_arguments_creator = EventArgumentsCreator(library)
            library.add_book(Book.create_random_book())
            library.add_book(Book.create_random_book())
            library.add_book(Book.create_random_book())
            mock_choice.return_value = 'title'
            mock_create_value.return_value = 'Братья Карамазовы'
            mock_randint.return_value = 2
            args, printed_args = event_arguments_creator.create_change_arguments()
            mock_choice.assert_called_once_with(["title", "author", "year", "genre"])
            mock_create_value.assert_called_once_with('title')
            mock_randint.assert_called_once_with(1, 3)
            self.assertEqual(args, (2, 'title', 'Братья Карамазовы'))
            self.assertEqual(printed_args, 'for 2 set title to "Братья Карамазовы"')

    def test_create_get_arguments_empty_library(self):
        with (patch(
                'src.classes.event_arguments_creator.EventArgumentsCreator.create_value_by_type') as mock_create_value):
            library = Library()
            event_arguments_creator = EventArgumentsCreator(library)
            mock_create_value.side_effect = ['Братья Карамазовы', 'Фёдор Достоевский']
            args, printed_args = event_arguments_creator.create_get_arguments()
            self.assertEqual(mock_create_value.call_args_list, [call('title'),
                                                                call('author'), ])
            self.assertEqual(args, ('Братья Карамазовы', 'Фёдор Достоевский'))
            self.assertEqual(printed_args, 'Фёдор Достоевский, "Братья Карамазовы"')

    def test_create_get_arguments_not_empty_library(self):
        with (patch(
                'src.classes.event_arguments_creator.choice') as mock_choice):
            library = Library()
            event_arguments_creator = EventArgumentsCreator(library)
            book1 = Book('Открытие Рафлза Хоу', 'Артур Конан Дойл',
                         2010, 'Фантастика', '978-5-12345-111-7')
            book2 = Book('Затерянный мир', 'Артур Конан Дойл',
                         2013, 'Приключенческий роман', '978-5-54321-222-7')
            book3 = Book('Пикник на обочине', 'Аркадий и Борис Стругацкие',
                         2011, 'Фантастика', '978-5-55555-111-7')
            library.add_book(book1)
            library.add_book(book2)
            library.add_book(book3)
            mock_choice.side_effect = ['Открытие Рафлза Хоу', 'Артур Конан Дойл']
            args, printed_args = event_arguments_creator.create_get_arguments()
            self.assertEqual(mock_choice.call_args_list, [call(['Открытие Рафлза Хоу',
                                                                'Затерянный мир',
                                                                'Пикник на обочине']),
                                                          call(['Артур Конан Дойл',
                                                                'Артур Конан Дойл',
                                                                'Аркадий и Борис Стругацкие']), ])
            self.assertEqual(args, ('Открытие Рафлза Хоу', 'Артур Конан Дойл'))
            self.assertEqual(printed_args, 'Артур Конан Дойл, "Открытие Рафлза Хоу"')
