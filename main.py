
import purchase_analyzer


def main():
    # Читаем данные
    purchases = purchase_analyzer.read_purchases("purchases.txt")

    # Подсчитываем ошибки
    errors = purchase_analyzer.count_errors("purchases.txt")

    # Выводим информацию
    print(f"Прочитано записей: {len(purchases)}")
    print(f"Найдено ошибок: {errors}")
    print(f"Общая сумма: {purchase_analyzer.total_spent(purchases):.2f} ")

    print("\nСуммы по категориям:")
    for cat, amount in purchase_analyzer.spent_by_category(purchases).items():
        print(f"  {cat}: {amount:.2f} ")

    print("\nТоп-3 покупок:")
    for i, p in enumerate(purchase_analyzer.top_n_expensive(purchases, 3), 1):
        print(f"{i}. {p['name']}: {p['total']:.2f} ")

    # Сохраняем отчет
    purchase_analyzer.write_report(purchases, errors, "report.txt")
    print("\nОтчет сохранен в report.txt")


if __name__ == "__main__":
    main()