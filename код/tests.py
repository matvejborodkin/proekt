"""Модуль для тестирования программы.
Содержит unit-тесты и демонстрационные сценарии."""

import database
import logic


def test_count_healthy():
    """Тест функции подсчета здоровых заключений."""
    print("Тест 1: Подсчет здоровых заключений")
    child = {
        'фамилия': 'Тестов',
        'имя': 'Тест',
        'невропатолог': 'здоров',
        'отоларинголог': 'нуждается в лечении',
        'ортопед': 'здоров',
        'окулист': 'здоров'
    }
    result = logic.count_healthy(child)
    expected = 3
    print(f"  Результат: {result}, Ожидалось: {expected}")
    assert result == expected, f"Ошибка: ожидалось {expected}, получено {result}"
    print("  + Тест пройден\n")


def test_selection_sort():
    """Тест сортировки выбором."""
    print("Тест 2: Сортировка выбором")
    data = [{'value': 5}, {'value': 2}, {'value': 8}, {'value': 1}]
    
    sorted_data = logic.selection_sort(
        data.copy(),
        key_func=lambda x: x['value'],
        reverse=False
    )
    
    values = [item['value'] for item in sorted_data]
    expected = [1, 2, 5, 8]
    print(f"  Результат: {values}, Ожидалось: {expected}")
    assert values == expected, f"Ошибка сортировки"
    print("  + Тест пройден\n")


def test_report_1():
    """Тест отчета 1."""
    print("Тест 3: Отчет 1 (сортировка по здоровью)")
    children = [
        {'фамилия': 'А', 'невропатолог': 'здоров', 'отоларинголог': 'здоров', 
         'ортопед': 'здоров', 'окулист': 'здоров'},
        {'фамилия': 'Б', 'невропатолог': 'нуждается в лечении', 
         'отоларинголог': 'нуждается в лечении', 'ортопед': 'нуждается в лечении', 
         'окулист': 'нуждается в лечении'},
    ]
    
    result = logic.get_report_1(children)
    print(f"  Первый в списке: {result[0]['фамилия']}")
    assert result[0]['фамилия'] == 'А', "Ошибка: должен быть ребенок с 4 здоровыми"
    print("  + Тест пройден\n")


def test_report_2():
    """Тест отчета 2."""
    print("Тест 4: Отчет 2 (дети заданной группы)")
    children = [
        {'фамилия': 'А', 'группа': 'младшая', 'год': 2020, 'месяц': 5, 'число': 10},
        {'фамилия': 'Б', 'группа': 'средняя', 'год': 2019, 'месяц': 3, 'число': 15},
        {'фамилия': 'В', 'группа': 'младшая', 'год': 2020, 'месяц': 2, 'число': 20},
    ]
    
    result = logic.get_report_2(children, 'младшая')
    print(f"  Найдено детей: {len(result)}")
    assert len(result) == 2, f"Ожидалось 2 ребенка, найдено {len(result)}"
    print("  + Тест пройден\n")


def test_report_3():
    """Тест отчета 3."""
    print("Тест 5: Отчет 3 (дети, нуждающиеся в лечении)")
    children = [
        {'фамилия': 'А', 'невропатолог': 'здоров', 'отоларинголог': 'здоров',
         'ортопед': 'здоров', 'окулист': 'здоров', 'группа': 'младшая'},
        {'фамилия': 'Б', 'невропатолог': 'нуждается в лечении', 
         'отоларинголог': 'здоров', 'ортопед': 'здоров', 'окулист': 'здоров',
         'группа': 'средняя'},
    ]
    
    result = logic.get_report_3(children)
    print(f"  Найдено детей: {len(result)}")
    assert len(result) == 1, f"Ожидался 1 ребенок, найдено {len(result)}"
    print("  + Тест пройден\n")


def test_file_operations():
    """Тест работы с файлами."""
    print("Тест 6: Работа с файлами")
    
    # Создаем тестовые данные
    test_data = [
        {'фамилия': 'Тестов', 'имя': 'Файл', 'год': 2020, 'месяц': 1, 'число': 1,
         'группа': 'тест', 'невропатолог': 'здоров', 'отоларинголог': 'здоров',
         'ортопед': 'здоров', 'окулист': 'здоров'}
    ]
    
    # Сохраняем
    database.save_data(test_data, "test_data.txt")
    print("  + Данные сохранены")
    
    # Загружаем
    loaded = database.load_data("test_data.txt")
    print(f"  Загружено записей: {len(loaded)}")
    assert len(loaded) == 1, "Ошибка загрузки данных"
    
    import os
    os.remove("test_data.txt")
    print("  + Тестовый файл удален")
    print("  + Тест пройден\n")


def run_all_tests():
    """Запуск всех тестов."""
    print("="*60)
    print("ЗАПУСК ТЕСТОВ ПРОГРАММЫ")
    print("="*60)
    
    tests = [
        test_count_healthy,
        test_selection_sort,
        test_report_1,
        test_report_2,
        test_report_3,
        test_file_operations,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"  X Тест не пройден: {e}")
            failed += 1
        except Exception as e:
            print(f"   Ошибка в тесте: {e}")
            failed += 1
    
    print("="*60)
    print(f"ИТОГ: Пройдено тестов: {passed}, Не пройдено: {failed}")
    print("="*60)


def demo_scenarios():
    """Демонстрационные сценарии для показа на защите."""
    print("\n" + "="*60)
    print("ДЕМОНСТРАЦИОННЫЕ СЦЕНАРИИ")
    print("="*60)
    
    # Загрузка данных
    print("1. Загрузка данных из файла...")
    children = database.load_data()
    print(f"   Загружено {len(children)} записей")
    
    # Сценарий 1: Полный список
    print("\n2. Формирование полного списка (Отчет 1):")
    report1 = logic.get_report_1(children)
    print(f"   Отсортировано {len(report1)} записей")
    print("   Критерий: количество здоровых заключений ↓, фамилия ↑")
    
    # Сценарий 2: Список по группе
    print("\n3. Формирование списка для группы 'младшая' (Отчет 2):")
    report2 = logic.get_report_2(children, 'младшая')
    print(f"   Найдено {len(report2)} детей в младшей группе")
    print("   Критерий: дата рождения (год↑, месяц↑, число↑)")
    
    # Сценарий 3: Дети, нуждающиеся в лечении
    print("\n4. Формирование списка детей, нуждающихся в лечении (Отчет 3):")
    report3 = logic.get_report_3(children)
    print(f"   Найдено {len(report3)} детей, нуждающихся в лечении")
    print("   Критерий: группа ↑, фамилия ↑")
    
    # Сценарий 4: Обработка ошибок
    print("\n5. Проверка обработки ошибок:")
    print("   - Попытка загрузки несуществующего файла...")
    bad_data = database.load_data("несуществующий_файл.txt")
    print(f"   Результат: {len(bad_data)} записей (ожидалось 0)")
    
    print("\n" + "="*60)
    print("ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА")
    print("="*60)


if __name__ == "__main__":
    run_all_tests()
    demo_scenarios()
