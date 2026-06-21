class QueueNode:
    # Узел односвязного списка для очереди
    def __init__(self, value):
        self.value = value
        self.next_node = None


class LinkedQueue:
    # Очередь используется как колода игрока
    def __init__(self):
        self.head = None
        self.tail = None
        self.items_count = 0

    def push(self, value):
        # Добавление карты вниз колоды
        new_node = QueueNode(value)

        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node

        self.items_count += 1

    def pop(self):
        # Снятие верхней карты
        if self.is_empty():
            raise IndexError("Нельзя удалить элемент из пустой очереди")

        value = self.head.value
        self.head = self.head.next_node
        self.items_count -= 1

        if self.head is None:
            self.tail = None

        return value

    def is_empty(self):
        return self.items_count == 0

    def size(self):
        return self.items_count

    def to_list(self):
        result = []
        current_node = self.head

        while current_node is not None:
            result.append(current_node.value)
            current_node = current_node.next_node

        return result


def validate_cards(first_cards, second_cards):
    # Проверка количества, диапазона и уникальности карт
    all_cards = first_cards + second_cards

    if len(first_cards) != 5 or len(second_cards) != 5:
        raise ValueError("У каждого игрока должно быть ровно 5 карт")

    for card in all_cards:
        if not isinstance(card, int):
            raise ValueError("Все карты должны быть целыми числами")

        if card < 0 or card > 9:
            raise ValueError("Карты должны быть числами от 0 до 9")

    if len(set(all_cards)) != 10:
        raise ValueError("Все 10 карт должны быть различными")


def parse_cards_line(line):
    try:
        cards = [int(value) for value in line.split()]
    except ValueError as error:
        raise ValueError("Строка должна содержать только целые числа от 0 до 9") from error

    return cards


def create_queue(cards):
    queue = LinkedQueue()

    for card in cards:
        queue.push(card)

    return queue


def is_first_card_winner(first_card, second_card):
    # Особое правило: 0 побеждает 9
    if first_card == 0 and second_card == 9:
        return True

    if first_card == 9 and second_card == 0:
        return False

    return first_card > second_card


def play_game(first_cards, second_cards, max_moves=1000000):
    validate_cards(first_cards, second_cards)

    first_player = create_queue(first_cards)
    second_player = create_queue(second_cards)

    moves_count = 0

    while moves_count < max_moves:
        if first_player.is_empty():
            return "second", moves_count

        if second_player.is_empty():
            return "first", moves_count

        first_card = first_player.pop()
        second_card = second_player.pop()
        moves_count += 1

        # Победитель хода кладет обе карты вниз своей колоды
        if is_first_card_winner(first_card, second_card):
            first_player.push(first_card)
            first_player.push(second_card)
        else:
            second_player.push(first_card)
            second_player.push(second_card)

    return "botva", moves_count


def format_game_result(result):
    winner, moves_count = result

    if winner == "botva":
        return "botva"

    return f"{winner} {moves_count}"


def read_cards_from_file(file_path):
    # Чтение двух строк с картами из файла
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except OSError as error:
        raise OSError("Не удалось открыть или прочитать файл") from error

    lines = [line.strip() for line in lines if line.strip()]

    if len(lines) < 2:
        raise ValueError("Файл должен содержать две непустые строки с картами")

    first_cards = parse_cards_line(lines[0])
    second_cards = parse_cards_line(lines[1])
    validate_cards(first_cards, second_cards)

    return first_cards, second_cards
