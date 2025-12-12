from src.classes.library import Library
from src.classes.event_arguments_creator import EventArgumentsCreator

EVENTS = [Library.add_book,
          Library.delete_book,
          Library.change_book,
          Library.find_books,
          Library.get_book,]
EVENT_ARGS = {Library.add_book: EventArgumentsCreator.create_add_arguments,
              Library.delete_book: EventArgumentsCreator.create_delete_arguments,
              Library.change_book: EventArgumentsCreator.create_change_arguments,
              Library.find_books: EventArgumentsCreator.create_find_arguments,
              Library.get_book: EventArgumentsCreator.create_get_arguments,}
