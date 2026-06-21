from pathlib import Path

from logic import (
    build_tree,
    format_lines,
    parse_record_line,
    read_records_from_file,
)


def print_description():
    print()
    print("Задание 19. Построение бинарного дерева")
    print("-" * 50)
    print("В корень дерева автоматически записывается значение 0.")
    print("Для каждого числа задается двоичный путь.")
    print("Символ 0 означает переход к левому потомку.")
    print("Символ 1 означает переход к правому потомку.")
    print("Пример строки: 15 111")
    print()


def input_records_manually():
    print()
    count_line = input("Введите количество записей: ")

    try:
        count = int(count_line)
    except ValueError as error:
        raise ValueError("Количество записей должно быть целым числом.") from error

    if count <= 0:
        raise ValueError("Количество записей должно быть положительным.")

    records = []

    print()
    print("Введите строки в формате: число путь")
    print("Пример: 15 111")

    for index in range(count):
        line = input(f"Запись {index + 1}: ")
        records.append(parse_record_line(line))

    return records


def print_tree_result(tree):
    print()
    print("Дерево успешно построено.")
    print()
    print("Прямой обход дерева:")
    print(format_lines(tree.get_preorder_lines()))
    print()
    print("Структура дерева:")
    print(format_lines(tree.get_visual_lines()))


def run_manual_input():
    # Построение дерева по данным с клавиатуры
    try:
        records = input_records_manually()
        tree = build_tree(records)
        print_tree_result(tree)
    except ValueError as error:
        print()
        print(f"Ошибка ввода: {error}")


def run_file_input():
    # Построение дерева по данным из файла
    print()
    print("Файл должен содержать строки в формате: число путь.")
    print("Можно указать количество записей в первой строке.")
    print("Пример:")
    print("3")
    print("15 111")
    print("18 101")
    print("11 0")
    print()

    file_path = input("Введите путь к файлу: ")

    if not Path(file_path).is_absolute():
        file_path = Path(__file__).parent / file_path

    try:
        records = read_records_from_file(file_path)
        tree = build_tree(records)
        print_tree_result(tree)
    except (OSError, ValueError) as error:
        print()
        print(f"Ошибка: {error}")


def print_menu():
    print()
    print("=" * 50)
    print("Меню программы")
    print("=" * 50)
    print("1. Показать описание задачи")
    print("2. Построить дерево вручную")
    print("3. Загрузить дерево из файла")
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
