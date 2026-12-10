import pathlib

'''Функция поиска файла'''
# "target_name" - Файл который ищем, а "base_path" - это Базовый путь откуда будет поиск (пока что файл если __file__)
def find_file(target_name: str, base_path: str | pathlib.Path = __file__):
    # Если передали пустую цель
    if not target_name:
        return None
    # Иначе имя файла от экземпляра библиотеки "pathlib" 
    else:
        name = pathlib.Path(target_name).name

    # Создание экземпляра библиотеки "pathlib" и получение его абсалютного пути (пока что файл если __file__)
    base = pathlib.Path(base_path).resolve()
    # Если base это файл то идем выше по пути, иначе просто выдаем путь до папки
    base_dir = base.parent if base.is_file() else base

    # Создаем базовый путь до искомого файла
    direct_path = base_dir / target_name
    # Если "direct_path" является файлом
    if direct_path.is_file():
        return direct_path

    '''
    base_dir.rglob(name) - это итератор и он ищет по имени искомого файла в папках базового пути.

    next(name, None) - вытаскиваем первое значение(пути) в итераторе и если это конец не выдать ошибку, а "None"

    found_path - запись пути  в переменную
    '''
    found_path = next(base_dir.rglob(name), None)

    # Возвращение найденного пути если (Найденный путь не является "None" и найденный путь является файломы) иначе "None"
    return found_path if (found_path is not None and found_path.is_file()) else None