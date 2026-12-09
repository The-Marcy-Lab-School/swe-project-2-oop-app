"""The main entry point for the application."""

from datetime import date

from menu import show_menu
from sample_data import build_sample_library


def start_app():
    library = build_sample_library(date.today())
    print(f'Welcome to {library.name}!')
    show_menu(library)
    print('Goodbye!')


if __name__ == "__main__":
    start_app()
