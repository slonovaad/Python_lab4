import unittest
from unittest.mock import patch
from src.run_simulation import run_simulation
from src.classes.event_arguments_creator import EventArgumentsCreator
from src.classes.library import Library
from src.classes.book import Book
from src.constants.events_constants import EVENTS


class RunSimulationTests(unittest.TestCase):
    """Тесты для функции симуляции"""

    def test_with_seed(self):
        with (patch('src.run_simulation.create_event_and_args') as mock_create_event_and_args,
              patch('src.run_simulation.print') as mock_print):
            library = Library()
            book1 = Book.create_random_book()
            mock_create_event_and_args.return_value = (EVENTS[0], tuple([book1]), str(book1))
            events_arguments_creator = EventArgumentsCreator(library)
            run_simulation(library, events_arguments_creator, 2, 2)
            mock_create_event_and_args.assert_called_once()
            mock_print.assert_called()
