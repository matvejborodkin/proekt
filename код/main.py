"""Главный модуль программы "Учёт результатов диспансеризации".
Содержит пользовательский интерфейс и основную логику работы."""

import database
import logic


def display_main_menu():
    """Отображает главное меню программы."""
    print("\n" + "="*50)
    print("       УЧЕТ РЕЗУЛЬТАТОВ ДИСПАНСЕРИЗАЦИИ")
    print("               Детский сад")
    print("="*50)
    print("1. Показать полный список (отсортированный)")
    print("2. Список детей заданной группы")
    print("3. Список детей, нуждающихся в лечении")
    print("4. Добавить нового ребенка")
    print("5. Показать информацию о программе")
    print("6. Выход")
    print("="*50)


def get_valid_input(prompt, validation_func, error_msg):
    """Получает корректный ввод от пользователя.
    Args:
        prompt (str): Сообщение для пользователя
        validation_func (function): Функция валидации
        error_msg (str): Сообщение об ошибке
    Returns:
        Введенное значение"""
    while True:
        try:
            value = input(prompt).strip()
            if validation_func(value):
                return value
            else:
                print(error_msg)
        except Exception as e:
            print(f"Ошибка ввода: {e}")


def add_new_child():
    """Добавление нового ребенка в базу данных."""
    print("\n" + "="*50)
    print("           ДОБАВЛЕНИЕ НОВОГО РЕБЕНКА")
    print("="*50)
    
    # Ввод данных с валидацией
    last_name = get_valid_input(
        "Фамилия: ",
        lambda x: len(x) > 0,
        "Фамилия не может быть пустой!"
    )
    
    first_name = get_valid_input(
        "Имя: ",
        lambda x: len(x) > 0,
        "Имя не может быть пустым!"
    )
    
    year = int(get_valid_input(
        "Год рождения (2015-2020): ",
        lambda x: x.isdigit() and 2015 <= int(x) <= 2020,
        "Введите корректный год (2015-2020)!"
    ))
    
    month = int(get_valid_input(
        "Месяц рождения (1-12): ",
        lambda x: x.isdigit() and 1 <= int(x) <= 12,
        "Введите корректный месяц (1-12)!"
    ))
    
    day = int(get_valid_input(
        "Число рождения (1-31): ",
        lambda x: x.isdigit() and 1 <= int(x) <= 31,
        "Введите корректное число (1-31)!"
    ))
    
    group = get_valid_input(
        "Группа (младшая/средняя/старшая): ",
        lambda x: x in ['младшая', 'средняя', 'старшая'],
        "Введите: младшая, средняя или старшая!"
    )
    
    print("\nЗаключения специалистов (введите 'здоров' или 'нуждается в лечении'):")
    neurologist = get_valid_input(
        "Невропатолог: ",
        lambda x: x in ['здоров', 'нуждается в лечении'],
        "Введите 'здоров' или 'нуждается в лечении'!"
    )
    
    otolaryngologist = get_valid_input(
        "Отоларинголог: ",
        lambda x: x in ['здоров', 'нуждается в лечении'],
        "Введите 'здоров' или 'нуждается в лечении'!"
    )
    
    orthopedist = get_valid_input(
        "Ортопед: ",
        lambda x: x in ['здоров', 'нуждается в лечении'],
        "Введите 'здоров' или 'нуждается в лечении'!"
    )
    
    ophthalmologist = get_valid_input(
        "Окулист: ",
        lambda x: x in ['здоров', 'нуждается в лечении'],
        "Введите 'здоров' или 'нуждается в лечении'!"
    )
    
    # Создание записи
    new_child = {
        'фамилия': last_name,
        'имя': first_name,
        'год': year,
        'месяц': month,
        'число': day,
        'группа': group,
        'невропатолог': neurologist,
        'отоларинголог': otolaryngologist,
        'ортопед': orthopedist,
        'окулист': ophthalmologist
    }
    
    return new_child


def show_program_info():
    """Показывает информацию о программе."""
    print("\n" + "="*50)
    print("           ИНФОРМАЦИЯ О ПРОГРАММЕ")
    print("="*50)
    print("Программа: Учёт результатов диспансеризации")
    print("\nОписание:")
    print("Программа предназначена для учета результатов")
    print("медицинского осмотра детей в детском саду.")
    print("\nИспользуемые алгоритмы:")
    print("- Сортировка выбором (selection sort)")
    print("- Работа с файлами")
    print("- Валидация пользовательского ввода")
    print("="*50)


def main():
    """Основная функция программы."""
    print("Загрузка данных...")
    children = database.load_data()
    
    if not children:
        print("Нет данных для работы. Создана пустая база.")
        children = []
    
    while True:
        display_main_menu()
        
        choice = input("\nВыберите пункт меню (1-6): ").strip()
        
        if choice == "1":
            # Отчет 1
            sorted_children = logic.get_report_1(children)
            logic.display_children(sorted_children, 
                                 "ОТЧЕТ 1: Полный список (сортировка по здоровью)")
            
        elif choice == "2":
            # Отчет 2
            group = get_valid_input(
                "Введите группу (младшая/средняя/старшая): ",
                lambda x: x in ['младшая', 'средняя', 'старшая'],
                "Введите корректное название группы!"
            )
            sorted_children = logic.get_report_2(children, group)
            logic.display_children(sorted_children, 
                                 f"ОТЧЕТ 2: Дети группы '{group}' (сортировка по дате рождения)")
            
        elif choice == "3":
            # Отчет 3
            sorted_children = logic.get_report_3(children)
            logic.display_children(sorted_children, 
                                 "ОТЧЕТ 3: Дети, нуждающиеся в лечении")
            
        elif choice == "4":
            # Добавление нового ребенка
            new_child = add_new_child()
            children.append(new_child)
            database.save_data(children)
            print("\nНовый ребенок успешно добавлен!")
            
        elif choice == "5":
            # Информация о программе
            show_program_info()
            
        elif choice == "6":
            # Выход
            print("\nСохранение данных...")
            database.save_data(children)
            print("Данные сохранены. До свидания!")
            break
            
        else:
            print("\nОшибка: Введите число от 1 до 6!")
        
        # Пауза для просмотра результатов
        if choice in ["1", "2", "3"]:
            input("\nНажмите Enter для продолжения...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем.")
    except Exception as e:
        print(f"\nПроизошла непредвиденная ошибка: {e}")
