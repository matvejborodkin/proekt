"""Модуль с основной логикой программы и алгоритмами сортировки.
Реализована сортировка выбором для различных критериев."""

def count_healthy(child):
    """Подсчитывает количество специалистов с заключением 'здоров'.
    Args:
        child (dict): Данные о ребенке
    Returns:
        int: Количество здоровых заключений (0-4)"""
    specialists = ['невропатолог', 'отоларинголог', 'ортопед', 'окулист']
    return sum(1 for spec in specialists if child[spec] == 'здоров')


def selection_sort(arr, key_func, reverse=False):
    """Реализация сортировки выбором.
    Args:
        arr (list): Список для сортировки
        key_func (function): Функция для получения ключа сортировки
        reverse (bool): True для сортировки по убыванию
        Returns:
        list: Отсортированный список"""
    n = len(arr)
    for i in range(n):
        # Находим индекс минимального/максимального элемента
        extreme_idx = i
        for j in range(i + 1, n):
            current_key = key_func(arr[j])
            extreme_key = key_func(arr[extreme_idx])
            
            if reverse:
                if current_key > extreme_key:
                    extreme_idx = j
            else:
                if current_key < extreme_key:
                    extreme_idx = j
        
        # Меняем местами
        arr[i], arr[extreme_idx] = arr[extreme_idx], arr[i]
    
    return arr


def get_report_1(children):
    """Отчет 1: Сортировка по убыванию количества здоровых заключений.
    При равенстве - по возрастанию фамилии.
    Args:
        children (list): Список детей
        Returns:
        list: Отсортированный список"""
    def key_func(child):
        return (-count_healthy(child), child['фамилия'])
    
    return selection_sort(children.copy(), 
                         lambda x: (-count_healthy(x), x['фамилия']), 
                         reverse=False)


def get_report_2(children, group):
    """Отчет 2: Сортировка детей заданной группы по дате рождения.
    Args:
        children (list): Список детей
        group (str): Название группы
    Returns:
        list: Отсортированный список детей указанной группы"""
    filtered = [child for child in children if child['группа'] == group]
    
    def key_func(child):
        return (child['год'], child['месяц'], child['число'])
    
    return selection_sort(filtered.copy(), key_func, reverse=False)


def get_report_3(children):
    """Отчет 3: Список детей, нуждающихся в лечении хотя бы у одного специалиста.
    Сортировка по группе (возрастание) и фамилии (возрастание).
    Args:
        children (list): Список детей
    Returns:
        list: Отсортированный список"""
    filtered = []
    for child in children:
        if (child['невропатолог'] == 'нуждается в лечении' or
            child['отоларинголог'] == 'нуждается в лечении' or
            child['ортопед'] == 'нуждается в лечении' or
            child['окулист'] == 'нуждается в лечении'):
            filtered.append(child)
    
    def key_func(child):
        return (child['группа'], child['фамилия'])
    
    return selection_sort(filtered.copy(), key_func, reverse=False)


def display_children(children, title):
    """Форматированный вывод списка детей.
    Args:
        children (list): Список детей для отображения
        title (str): Заголовок отчета"""
    print(f"\n{'='*60}")
    print(f"{title:^60}")
    print(f"{'='*60}")
    
    if not children:
        print("Нет данных для отображения")
        return
    
    print(f"{'№':<3} {'Фамилия':<12} {'Имя':<10} {'Группа':<10} {'Год':<6} {'Здоров/всего':<15}")
    print("-" * 60)
    
    for i, child in enumerate(children, 1):
        healthy = count_healthy(child)
        print(f"{i:<3} {child['фамилия']:<12} {child['имя']:<10} "
              f"{child['группа']:<10} {child['год']:<6} {healthy}/4")
    
    print(f"{'='*60}")
    print(f"Всего записей: {len(children)}")
