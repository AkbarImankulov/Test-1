import pathlib

"""Ищет файл по имени или относительному пути внутри базовой директории."""
def find_file(
    target_name: str, 
    base_path: str | pathlib.Path | None = None,
    *,
    as_str = True    
) -> pathlib.Path | None:
    
    if not target_name:
        return None

    if base_path is None:
        base_path = pathlib.Path.cwd()

    # Создание экземпляра библиотеки "pathlib" и получение его абсалютного пути
    base = pathlib.Path(base_path).resolve()
    # Если "base" это файл то идем выше по пути, иначе просто выдаем путь до папки | В конце запись, в переменную "Базового пути"
    base_dir = base.parent if base.is_file() else base

    found = None

    # 1. Быстрая проверка прямого пути
    direct_path = base_dir / target_name
    if direct_path.is_file():
        found = direct_path
    
    else:
        # 2. Рекурсивный поиск только среди файлов
        file_name = pathlib.Path(target_name).name
        # "base_dir.rglob(file_name)" - это итератор и он ищет по имени искомого файла в папках "Базового пути"
        for path in base_dir.rglob(file_name):
            if path.is_file():
                found = path
                break

    if found is None:
        return None

    return str(found) if as_str else found
