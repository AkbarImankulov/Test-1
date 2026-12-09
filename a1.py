# _________ _________ _________ _________ _________ # Библиотеки

# Задание 1

import sys
from PyQt_Setting import *

# Задание 2

app = QtW.QApplication(sys.argv) # <- Передает параметры с CMD | Создание движка для окон 

# _________ _________ _________ _________ _________ # Работа с окном (1)

win_1 = Window(
    win_scale=1,
    win_ratio=(900, 600),
    icon="simple-note-icon.png",
    is_app_root=True
)
win_1.setWindowTitle("Мои заметки")


# Задание 3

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
notes_list.addItem("Пример заметки")

delete_button = QtW.QPushButton("Удалить выбранную")


# Задание 4

col_1 = QtW.QVBoxLayout()
col_2 = QtW.QVBoxLayout()

row_1 = QtW.QHBoxLayout()
row_2 = QtW.QHBoxLayout()


# Задание 5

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

win_1.show() # Показ окна
print(win_1)
sys.exit(app.exec()) # запуск приложения