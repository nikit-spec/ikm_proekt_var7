class TreeNode:
    # Узел бинарного дерева
    def __init__(self, value=None):
        self.value = value
        self.left = None
        self.right = None


class BinaryTree:
    # В корень дерева автоматически записывается 0
    def __init__(self):
        self.root = TreeNode(0)
        self.used_paths = set()

    def add_node(self, value, path):
        # Путь состоит только из 0 и 1
        if path == "":
            raise ValueError("Путь не может быть пустым.")

        if not is_binary_path(path):
            raise ValueError("Путь должен содержать только символы 0 и 1.")

        if path in self.used_paths:
            raise ValueError(f"Путь {path} уже используется.")

        current_node = self.root

        for step in path:
            if step == "0":
                if current_node.left is None:
                    current_node.left = TreeNode()
                current_node = current_node.left
            else:
                if current_node.right is None:
                    current_node.right = TreeNode()
                current_node = current_node.right

        if current_node.value is not None:
            raise ValueError(f"В узле с путем {path} уже записано значение.")

        current_node.value = value
        self.used_paths.add(path)

    def get_preorder_lines(self):
        # Прямой обход: корень, левое поддерево, правое поддерево
        result = []
        self._preorder(self.root, "корень", result)
        return result

    def _preorder(self, node, path, result):
        if node is None:
            return

        value = "пусто" if node.value is None else node.value
        result.append(f"{path}: {value}")

        if node.left is not None:
            child_path = "0" if path == "корень" else path + "0"
            self._preorder(node.left, child_path, result)

        if node.right is not None:
            child_path = "1" if path == "корень" else path + "1"
            self._preorder(node.right, child_path, result)

    def get_visual_lines(self):
        result = []
        self._build_visual_lines(self.root, "", "корень", result)
        return result

    def _build_visual_lines(self, node, indent, label, result):
        if node is None:
            return

        value = "пусто" if node.value is None else node.value
        result.append(f"{indent}{label}: {value}")

        self._build_visual_lines(node.left, indent + "  ", "0", result)
        self._build_visual_lines(node.right, indent + "  ", "1", result)


def is_binary_path(path):
    return all(symbol in "01" for symbol in path)


def parse_record_line(line):
    parts = line.split()

    if len(parts) != 2:
        raise ValueError("Каждая строка должна иметь формат: число путь.")

    try:
        value = int(parts[0])
    except ValueError as error:
        raise ValueError("Первым элементом строки должно быть целое число.") from error

    path = parts[1]

    if not is_binary_path(path):
        raise ValueError("Путь должен содержать только символы 0 и 1.")

    return value, path


def build_tree(records):
    tree = BinaryTree()

    for value, path in records:
        tree.add_node(value, path)

    return tree


def read_records_from_file(file_path):
    # Файл может содержать только пары или сначала количество записей
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except OSError as error:
        raise OSError("Не удалось открыть или прочитать файл.") from error

    lines = [line.strip() for line in lines if line.strip()]

    if not lines:
        raise ValueError("Файл не должен быть пустым.")

    start_index = 0
    expected_count = None

    if len(lines[0].split()) == 1:
        try:
            expected_count = int(lines[0])
            start_index = 1
        except ValueError:
            expected_count = None
            start_index = 0

    data_lines = lines[start_index:]

    if expected_count is not None and expected_count != len(data_lines):
        raise ValueError("Количество строк не совпадает с указанным числом.")

    records = []

    for line in data_lines:
        records.append(parse_record_line(line))

    return records


def format_lines(lines):
    return "\n".join(lines)
