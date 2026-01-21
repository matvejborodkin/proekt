"""Модуль для работы с файлом данных.
Обрабатывает чтение и запись данных о детях."""

def load_data(filename="data.txt"):
    """Загружает данные из файла.
    Args:
        filename (str): Имя файла с данными
    Returns:
        list: Список словарей с данными о детях"""
    children = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if line:
                    parts = line.split(';')
                    if len(parts) == 10:
                        child = {
                            'фамилия': parts[0],
                            'имя': parts[1],
                            'год': int(parts[2]),
                            'месяц': int(parts[3]),
                            'число': int(parts[4]),
                            'группа': parts[5],
                            'невропатолог': parts[6],
                            'отоларинголог': parts[7],
                            'ортопед': parts[8],
                            'окулист': parts[9]
                        }
                        children.append(child)
        return children
    except FileNotFoundError:
        print(f"Ошибка: Файл '{filename}' не найден!")
        return []
    except ValueError:
        print("Ошибка: Неверный формат данных в файле!")
        return []
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return []

def save_data(children, filename="data.txt"):
    """Сохраняет данные в файл.
    Args:
        children (list): Список детей для сохранения
        filename (str): Имя файла для сохранения"""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            for child in children:
                line = f"{child['фамилия']};{child['имя']};{child['год']};{child['месяц']};{child['число']};"
                line += f"{child['группа']};{child['невропатолог']};{child['отоларинголог']};"
                line += f"{child['ортопед']};{child['окулист']}\n"
                file.write(line)
        print(f"Данные успешно сохранены в файл '{filename}'")
    except Exception as e:
        print(f"Ошибка при сохранении файла: {e}")
