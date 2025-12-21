
import os
import tempfile
from purchase_analyzer import *


def create_test_file(content):
    """Создает временный файл для тестов."""
    f = tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8')
    f.write(content)
    f.close()
    return f.name


def test_read_valid():
    """Тест чтения валидных строк."""
    data = "2025-01-01;food;Milk;1.20;2\n2025-01-01;transport;Bus;1.50;1"
    filename = create_test_file(data)

    purchases = read_purchases(filename)
    assert len(purchases) == 2
    assert purchases[0]['total'] == 2.40

    os.remove(filename)


def test_skip_invalid():
    """Тест пропуска невалидных строк."""
    data = "2025-01-01;food;Milk;1.20;2\ninvalid\n2025-01-01;food;Bread;0.85;3"
    filename = create_test_file(data)

    purchases = read_purchases(filename)
    assert len(purchases) == 2  # Только 2 валидные строки

    os.remove(filename)


def test_count_errors():
    """Тест подсчета ошибок."""
    data = "2025-01-01;food;Milk;1.20;2\ninvalid\n2025-01-01;food;Bread;not_number;3"
    filename = create_test_file(data)

    errors = count_errors(filename)
    assert errors == 2  # 2 невалидные строки из 3

    os.remove(filename)


def test_total_spent():
    """Тест вычисления общей суммы."""
    purchases = [
        {'total': 10.0},
        {'total': 20.0},
        {'total': 30.0}
    ]

    total = total_spent(purchases)
    assert total == 60.0


def test_spent_by_category():
    """Тест суммирования по категориям."""
    purchases = [
        {'category': 'food', 'total': 10.0},
        {'category': 'food', 'total': 20.0},
        {'category': 'transport', 'total': 30.0}
    ]

    result = spent_by_category(purchases)
    assert result['food'] == 30.0
    assert result['transport'] == 30.0


def test_top_n():
    """Тест поиска самых дорогих покупок."""
    purchases = [
        {'name': 'A', 'total': 10.0},
        {'name': 'B', 'total': 30.0},
        {'name': 'C', 'total': 20.0},
        {'name': 'D', 'total': 5.0}
    ]

    top = top_n_expensive(purchases, 2)
    assert len(top) == 2
    assert top[0]['name'] == 'B'
    assert top[1]['name'] == 'C'


if __name__ == "__main__":
    # Запуск тестов вручную
    test_read_valid()
    test_skip_invalid()
    test_count_errors()
    test_total_spent()
    test_spent_by_category()
    test_top_n()
    print("Все тесты пройдены!")