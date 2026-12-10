import fnmatch
import os
import pathlib
import string


def find_file(
    pattern: str,
    base_path: str | pathlib.Path | None = None,
    everywhere: bool = False,
    find_all: bool = False,
    ignore_case: bool = True,
) -> pathlib.Path | list[pathlib.Path] | None:
    """
    Универсальный поиск файлов по точному имени или маске (*, ?).

    Параметры:
    - pattern: имя файла ('config.json') или шаблон ('*отчет*.xlsx', '*.py')
    - base_path: папка, диск ('D:/') или __file__ (по умолчанию — Path.cwd())
    - everywhere: искать по всем подключенным дискам ПК
    - find_all: если True — вернет список всех найденных файлов; если False — только первый
    - ignore_case: не учитывать регистр букв ('Отчет.xlsx' == 'отчет.xlsx')
    """
    if not pattern:
        return [] if find_all else None

    # 1. Определяем стартовые папки или диски
    if everywhere:
        if hasattr(os, "listdrives"):
            roots = [pathlib.Path(d) for d in os.listdrives()]
        else:
            roots = [
                pathlib.Path(f"{letter}:/")
                for letter in string.ascii_uppercase
                if os.path.exists(f"{letter}:/")
            ]
    else:
        path_str = str(base_path) if base_path else ""
        # Защита для Windows: если передали просто 'D:', превращаем в 'D:/'
        if len(path_str) == 2 and path_str[1] == ":":
            path_str += "/"
        roots = [pathlib.Path(path_str or pathlib.Path.cwd())]

    ignored_dirs = {
        "$Recycle.Bin",
        "System Volume Information",
        "Windows",
        "ProgramData",
        ".git",
        "node_modules",
        "__pycache__",
        ".venv",
        "venv",
    }

    results: list[pathlib.Path] = []
    search_pattern = pattern.lower() if ignore_case else pattern

    # 2. Обходим файловую систему
    for root_path in roots:
        start_dir = root_path.resolve()
        if start_dir.is_file():
            start_dir = start_dir.parent

        for root, dirs, files in os.walk(start_dir):
            # Вырезаем системные и тяжелые папки на лету
            dirs[:] = [d for d in dirs if d not in ignored_dirs]

            for filename in files:
                name_to_check = filename.lower() if ignore_case else filename

                # fnmatch.fnmatchcase проверяет как точное совпадение, так и маски (* и ?)
                if fnmatch.fnmatchcase(name_to_check, search_pattern):
                    full_path = pathlib.Path(root) / filename

                    # Если нужен только первый файл — сразу выходим из функции
                    if not find_all:
                        return full_path

                    results.append(full_path)

    return results if find_all else None
