from src.classes.library import Library
from src.classes.event_arguments_creator import EventArgumentsCreator
from src.classes.book import Book
from src.run_simulation import run_simulation
from src.constants.messages_constants import SEPARATOR, ENTER_MESSAGE


def main() -> None:
    """
    Точка входа в приложение
    :return: Данная функция ничего не возвращает
    """

    library = Library()
    for _ in range(10):
        library.add_book(Book.create_random_book())
    event_arguments_creator = EventArgumentsCreator(library)
    print(ENTER_MESSAGE)
    try:
        while (input_str := input()) != "exit":
            try:
                run_simulation(library, event_arguments_creator, *list(map(int, input_str.split())))
            except (ValueError, TypeError) as e:
                print(e)
                print(SEPARATOR)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
