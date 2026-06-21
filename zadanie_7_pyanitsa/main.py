from pathlib import Path
from logic import (
    format_game_result,
    parse_cards_line,
    play_game,
    read_cards_from_file,
    validate_cards,
)


def print_description():
    print()
    print("Задание 7. Игра в «пьяницу»")
    print("-" * 50)
    print("В игре участвуют 10 карт со значениями от 0 до 9.")
    print("Каждый игрок получает по 5 карт.")
    print("На каждом ходе игроки открывают верхнюю карту.")
    print("Большая карта побеждает меньшую, но карта 0 побеждает карту 9.")
    print("Победитель кладет вниз своей колоды сначала карту первого игрока,")
    print("затем карту второго игрока.")
    print("Результат: first <число ходов>, second <число ходов> или botva.")
    print()


def input_cards_manually():
    print()
    print("Введите карты первого игрока через пробел.")
    print("Пример: 1 3 5 7 9")
    first_line = input("Первый игрок: ")

    print()
    print("Введите карты второго игрока через пробел.")
    print("Пример: 2 4 6 8 0")
    second_line = input("Второй игрок: ")

    first_cards = parse_cards_line(first_line)
    second_cards = parse_cards_line(second_line)
    validate_cards(first_cards, second_cards)

    return first_cards, second_cards


def run_manual_input():
    # Запуск игры с ручным вводом карт
    try:
        first_cards, second_cards = input_cards_manually()
        result = play_game(first_cards, second_cards)
        print()
        print("Результат игры:")
        print(format_game_result(result))
    except (ValueError, IndexError) as error:
        print()
        print(f"Ошибка ввода: {error}")


def run_file_input():
    # Запуск игры с загрузкой карт из файла
    print()
    print("Файл должен содержать две строки.")
    print("Первая строка — 5 карт первого игрока.")
    print("Вторая строка — 5 карт второго игрока.")
    print("Пример содержимого файла:")
    print("1 3 5 7 9")
    print("2 4 6 8 0")
    print()

    file_path = input("Введите путь к файлу: ")
    if not Path(file_path).is_absolute():
        file_path = Path(__file__).parent / file_path

    try:
        first_cards, second_cards = read_cards_from_file(file_path)
        result = play_game(first_cards, second_cards)
        print()
        print("Результат игры:")
        print(format_game_result(result))
    except (OSError, ValueError, IndexError) as error:
        print()
        print(f"Ошибка: {error}")


def print_menu():
    print()
    print("=" * 50)
    print("Меню программы")
    print("=" * 50)
    print("1. Показать описание задачи")
    print("2. Ввести карты вручную")
    print("3. Загрузить карты из файла")
    print("0. Выход")
    print("=" * 50)


def main():
    # Главное циклическое меню программы
    while True:
        print_menu()
        choice = input("Выберите пункт меню: ")

        if choice == "1":
            print_description()
        elif choice == "2":
            run_manual_input()
        elif choice == "3":
            run_file_input()
        elif choice == "0":
            print()
            print("Работа программы завершена.")
            break
        else:
            print()
            print("Ошибка: выберите пункт меню от 0 до 3.")


if __name__ == "__main__":
    main()
