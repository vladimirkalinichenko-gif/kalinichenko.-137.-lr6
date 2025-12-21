

def read_purchases(path):

    purchases = []

    try:
        with open('purchases.txt', 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:  # Пропускаем пустые строки
                    continue

                parts = line.split(';')
                if len(parts) != 5:  # Должно быть ровно 5 полей
                    continue

                # Убираем лишние пробелы
                date_str, category, name, price_str, qty_str = [p.strip() for p in parts]

                try:
                    # Преобразуем в числа
                    price = float(price_str)
                    qty = float(qty_str)

                    # Проверяем, что оба числа неотрицательные
                    if price < 0 or qty <= 0:
                        continue

                    # Вычисляем общую стоимость
                    total = price * qty

                    # Добавляем в список
                    purchases.append({
                        'date': date_str,
                        'category': category,
                        'name': name,
                        'price': price,
                        'qty': qty,
                        'total': total
                    })

                except ValueError:  # Если не удалось преобразовать в числа
                    continue

    except FileNotFoundError:
        return []

    return purchases


def count_errors(path):

    #Подсчитывает количество невалидных строк в файле.

    total_lines = 0
    valid_lines = 0

    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:  # Пустые строки пропускаем
                    continue

                total_lines += 1

                parts = line.split(';')
                if len(parts) != 5:
                    continue

                try:
                    price = float(parts[3].strip())
                    qty = float(parts[4].strip())

                    if price < 0 or qty <= 0:
                        continue

                    # Если дошли сюда, строка валидна
                    valid_lines += 1

                except (ValueError, IndexError):
                    continue

    except FileNotFoundError:
        return 0

    return total_lines - valid_lines


def total_spent(purchases):

    total = 0
    for purchase in purchases:
        total += purchase['total']
    return round(total, 2)


def spent_by_category(purchases):

    result = {}

    for purchase in purchases:
        category = purchase['category']
        total = purchase['total']

        if category not in result:
            result[category] = 0
        result[category] += total

    # Округляем значения
    for category in result:
        result[category] = round(result[category], 2)

    return result


def top_n_expensive(purchases, n=3):

    if not purchases:
        return []

    # Сортируем по убыванию общей стоимости
    sorted_purchases = sorted(purchases, key=lambda x: x['total'], reverse=True)

    # Берем первые n элементов
    return sorted_purchases[:n]


def write_report(purchases, errors, out_path):

    with open(out_path, 'w', encoding='utf-8') as f:
        f.write("ОТЧЕТ О ПОКУПКАХ\n")
        f.write("=" * 40 + "\n\n")

        # Общая информация
        f.write(f"Валидных записей: {len(purchases)}\n")
        f.write(f"Ошибочных строк: {errors}\n")
        f.write(f"Общая сумма: {total_spent(purchases):.2f} \n\n")

        # Суммы по категориям
        f.write("Суммы по категориям:\n")
        category_totals = spent_by_category(purchases)
        for category, amount in category_totals.items():
            f.write(f"  {category}: {amount:.2f} \n")

        f.write("\n")

        # Топ-3 покупки
        f.write("Топ-3 самых дорогих покупок:\n")
        top = top_n_expensive(purchases, 3)
        for i, purchase in enumerate(top, 1):
            f.write(f"{i}. {purchase['name']}: {purchase['total']:.2f} \n")