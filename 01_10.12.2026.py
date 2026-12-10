# _________ _________ _________ _________ _________ # Библиотеки

# Задание 1

import sys
import json
import pathlib
from PyQt_Setting import *

# Задание 2

app = QtW.QApplication(sys.argv)  # <- Передает параметры с CMD | Создание движка для окон

# _________ _________ _________ _________ _________ # Работа с окном (1)

win_1 = Window(
    win_scale=1,
    win_ratio=(900, 600),
    icon="simple-note-icon.png",
    is_app_root=True
)
win_1.setWindowTitle("Мои заметки")


# _________ _________ _________ _________ _________ # Работа с JSON и заметками

NOTES_FILE = pathlib.Path(__file__).resolve().parent / "notes.json"

DEFAULT_NOTES = {
    "Пример заметки": "Это тестовый текст первой заметки.",
    "Список задач": "1. Разобраться с JSON\n2. Проверить удаление заметок",
}


def init_notes_file() -> dict[str, str]:
    """Создаёт JSON с тестовыми данными, если файла ещё нет, и возвращает словарь заметок."""
    if not NOTES_FILE.exists():
        save_notes(DEFAULT_NOTES)
        return dict(DEFAULT_NOTES)

    try:
        with NOTES_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        save_notes(DEFAULT_NOTES)
        return dict(DEFAULT_NOTES)


def save_notes(notes: dict[str, str]) -> None:
    """Перезаписывает файл notes.json актуальным словарём заметок."""
    with NOTES_FILE.open("w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=4)


notes_data: dict[str, str] = init_notes_file()


# Задание 3

def show_note_text(item: QtW.QListWidgetItem | None = None) -> None:
    """Показывает название и текст выбранной заметки."""
    if item is None:
        item = notes_list.currentItem()
    if item is None:
        return

    note_title = item.text()
    title_input.setText(note_title)
    text_input.setPlainText(notes_data.get(note_title, ""))


# Задание 4

def delete_selected_note() -> None:
    """Удаляет выбранную заметку, перезаписывает JSON и убирает её из виджетов."""
    current_row = notes_list.currentRow()
    if current_row < 0:
        return

    item = notes_list.takeItem(current_row)
    if item is None:
        return

    note_title = item.text()
    notes_data.pop(note_title, None)
    save_notes(notes_data)

    if title_input.text() == note_title:
        title_input.clear()
        text_input.clear()


# Задание 3 (продолжение) — Виджеты

# Левая колонка

title_label = QtW.QLabel("Название заметки")
title_input = QtW.QLineEdit()
title_input.setPlaceholderText("Введите название")

text_label = QtW.QLabel("Текст заметки")
text_input = QtW.QTextEdit()
text_input.setPlaceholderText("Введите текст заметки")

add_button = QtW.QPushButton("Добавить заметку")

# Правая колонка

search_input = QtW.QLineEdit()
search_input.setPlaceholderText("Поиск заметки")

search_button = QtW.QPushButton("Найти")

notes_list = QtW.QListWidget()
for title in notes_data:
    notes_list.addItem(title)

delete_button = QtW.QPushButton("Удалить выбранную")


# Задание 5 — Подключение функций к кнопкам и виджетам

notes_list.itemClicked.connect(show_note_text)
notes_list.currentItemChanged.connect(lambda current, _: show_note_text(current))
delete_button.clicked.connect(delete_selected_note)

if notes_list.count() > 0:
    notes_list.setCurrentRow(0)
    show_note_text(notes_list.item(0))


# Задание 4 (layout) — Компоновка

col_1 = QtW.QVBoxLayout()
col_2 = QtW.QVBoxLayout()

row_1 = QtW.QHBoxLayout()
row_2 = QtW.QHBoxLayout()


# Задание 5 (layout)

# Виджеты левой колонки
col_1.addWidget(title_label)
col_1.addWidget(title_input)
col_1.addWidget(text_label)
col_1.addWidget(text_input)
col_1.addWidget(add_button)

# Виджеты первой строки правой колонки
row_1.addWidget(search_input)
row_1.addWidget(search_button)

# Виджеты второй строки правой колонки
row_2.addWidget(notes_list)
row_2.addWidget(delete_button)


# Задание 6

col_2.addLayout(row_1)
col_2.addLayout(row_2)


# Задание 7

layout_1 = QtW.QHBoxLayout()
layout_1.addLayout(col_1)
layout_1.addLayout(col_2)

win_1.setLayout(layout_1)

# _________ _________ _________ _________ _________ # Правильное уничтожение окна

win_1.show()  # Показ окна
print(win_1)
sys.exit(app.exec())  # запуск приложения