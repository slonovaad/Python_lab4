from types import FunctionType
from random import choice
from src.constants.events_constants import EVENTS, EVENT_ARGS
from src.constants.messages_constants import SEPARATOR
from src.classes.library import Library
from src.classes.event_arguments_creator import EventArgumentsCreator


def create_event_and_args(events_arguments_creator: EventArgumentsCreator) -> tuple[FunctionType, tuple, str]:
    """Функция, генерирующая случайные событие и аргументы для передачи в функцию события
    :param events_arguments_creator: Объект для генерации аргументов событий
    :return: Событие, аргументы, печатное представление аргументов"""
    event = choice(EVENTS)
    args, printing_args = EVENT_ARGS[event](events_arguments_creator)
    return event, args, printing_args


def run_simulation(library: Library, events_arguments_creator: EventArgumentsCreator, steps: int = 1, seed: int | None = None) -> None:
    """Функция симуляции
    :param library: Объект-библиотека
    :param events_arguments_creator: Объект для генерации аргументов событий
    :param steps: Количество шагов
    :param seed: При передаче этого параметра выполняется идентичная симуляция
    :return: Данная функция ничего не возвращает"""
    event, args, printing_args = create_event_and_args(events_arguments_creator)
    for _ in range(steps):
        if seed is not None:
            event, args, printing_args = create_event_and_args(events_arguments_creator)
        print(f"Event: {event.__name__}")
        print(f"Arguments: {printing_args}")
        try:
            result = event(library, *args)
            if result is not None:
                print(f"Result:\n{result}")
            else:
                print("Success")
        except (IndexError, ValueError) as e:
            print(e)
        print(f"Library:\n{library}")
        print(SEPARATOR)
