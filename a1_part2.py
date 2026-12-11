# _________ _________ _________ _________ _________ # Библиотеки

# Часть 2 - Задание 1

import sys, json, pathlib
from PyQt_Setting import *

# Часть 2 - Задание 2

# Путь к JSON-файлу рядом с этим скриптом
notes_file = pathlib.Path(__file__).resolve().with_name("notes.json")

# Тестовые заметки для первого запуска
notes_test = [
    {
        "title": "Первая заметка",
        "text": "Это тестовая заметка. Здесь можно хранить любой текст."
    },
    {
        "title": "Планы",
        "text": "1. Повторить PyQt6.\n2. Изучить JSON.\n3. Сделать приложение заметок."
    },
    {
        "title": "Идеи",
        "text": "Добавить поиск, создание и удаление заметок."
    }
]

# Если файл есть, загружаем записи. Иначе создаём его с тестовыми данными
if notes_file.exists():
    with notes_file.open("r", encoding="utf-8") as file:
        notes = json.load(file)
else:
    notes = notes_test

    with notes_file.open("w", encoding="utf-8") as file:
        json.dump(notes, file, ensure_ascii=False, indent=4)

# _________ _________ _________ _________ _________ # Работа с окном

app = QtW.QApplication(sys.argv) # <- Передает параметры с CMD | Создание движка для окон

win_1 = Window(
    win_scale=1,
    win_ratio=(900, 600),
    icon="simple-note-icon.png",
    is_app_root=True
)
win_1.setWindowTitle("Мои заметки")


# Создание виджетов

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

delete_button = QtW.QPushButton("Удалить выбранную")


# _________ _________ _________ _________ _________ # Функции

# Часть 2 - Задание 3

def show_note(item): # Показ текста выбранной заметки

    # Получение индекса заметки (p.s. "update_notes()")
    index = item.data(QtC.Qt.ItemDataRole.UserRole)

    # Если индекс пустой или не входит в диапазон
    if index is None or not 0 <= index < len(notes):
        return

    # Вывод названия и текста заметки в поля
    note = notes[index]
    title_input.setText(note["title"])
    text_input.setPlainText(note["text"])


def update_notes(search_text=""): # Обновление списка заметок с учетом поиска | Вообще лучше сделал бы через "id"

    notes_list.clear() # Очищаем список
    search_text = search_text.strip().lower() # Приведение значения

    for index, note in enumerate(notes): # В первый раз пока что 3 итераций

        # Запись значение этой итераций
        title = note["title"]
        text = note["text"]

        # Если поиск пустой или совпадение найдено
        if (not search_text) or (search_text in title.lower() or search_text in text.lower()):
            # Создание элемента списка
            item = QtW.QListWidgetItem(title)

            # QtC.Qt.ItemDataRole.UserRole - указывает, что это пользовательские данные.
            # index - значение, которое нужно сохранить.
            print(type(QtC.Qt.ItemDataRole), index)

            # Запись данных внутрь элемента
            item.setData(QtC.Qt.ItemDataRole.UserRole, index)
            # Добавление элемента в список
            notes_list.addItem(item)


def save_notes(): # Перезапись заметок в JSON

    with notes_file.open("w", encoding="utf-8") as file:
        json.dump(notes, file, ensure_ascii=False, indent=4)


def add_note(): # Добавление заметки

    # Получение данных
    title = title_input.text().strip()
    text = text_input.toPlainText().strip()

    # Если заголовок и текст пустой
    if not title or not text:
        QtW.QMessageBox.warning(win_1, "Ошибка", "Введите название и текст заметки")
        return

    # Добавление заметки в конец "list[ dict{} ]"
    notes.append({
        "title": title,
        "text": text
    })

    # Сохранение в файл
    save_notes()

    # Очистка полей и обновление списка
    title_input.clear()
    text_input.clear()
    search_input.clear()
    update_notes()


def search_notes(): # Поиск заметок

    update_notes(search_input.text())


# Часть 2 - Задание 4

def delete_note(): # Удаление выбранной заметки

    # Получение текущего элемента (фокус)
    item = notes_list.currentItem()

    # Если ничего не выбрано
    if item is None:
        QtW.QMessageBox.information(win_1, "Удаление", "Сначала выберите заметку")
        return

    # Получение индекса выбранной заметки
    index = item.data(QtC.Qt.ItemDataRole.UserRole)

    # Если индекс пустой или не входит в диапазон
    if index is None or not 0 <= index < len(notes):
        return

    # Удаление заметки из списка
    notes.pop(index)

    # Перезапись JSON без удаленной заметки
    save_notes()

    # Очистка виджетов и обновление списка
    title_input.clear()
    text_input.clear()
    
    # После удаления заметки заново обновить список, сохранив текущий поисковый запрос
    update_notes(search_input.text())


# Часть 2 - Задание 5

# Подключение функций к кнопкам и списку
add_button.clicked.connect(add_note)
search_button.clicked.connect(search_notes)
delete_button.clicked.connect(delete_note)
notes_list.itemClicked.connect(show_note)
search_input.returnPressed.connect(search_notes)


# _________ _________ _________ _________ _________ # Лэйауты

col_1 = QtW.QVBoxLayout()
col_2 = QtW.QVBoxLayout()

row_1 = QtW.QHBoxLayout()
row_2 = QtW.QHBoxLayout()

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

# Вложение строк в правую колонку
col_2.addLayout(row_1)
col_2.addLayout(row_2)

# Основной лэйаут
layout_1 = QtW.QHBoxLayout()
layout_1.addLayout(col_1)
layout_1.addLayout(col_2)

win_1.setLayout(layout_1)

# Первоначальное заполнение списка из JSON
update_notes()

# _________ _________ _________ _________ _________ # Правильное уничтожение окна

win_1.show() # Показ окна
print(win_1)
sys.exit(app.exec()) # запуск приложения
