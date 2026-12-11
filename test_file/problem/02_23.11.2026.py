# Библиотеки

import sys
from qh import *
from PyQt6 import QtCore as qtc
from PyQt6 import QtWidgets as qtw

# Вывод шпаргалки

'''Главное создавать цепочки до объекта чтобы Сборщик Мусора Python просто не удалил Объект с Атрибутами/Харектеристиками'''

qh(list)
qh(str)
qm(23)

# Блок PyQt

app = qtw.QApplication(sys.argv) # Создание упр. базовыми настройками

opened_windows = {} # Список открытых окон чтобы не закрылись

#  Общие функции-помощники 

def update_label(target_label, new_text): # Обновление текста (Сслыка_на_объект, Текст)
    target_label.setText(new_text)

def show_info(parent_win, title, text, x_pct=None, y_pct=None, on_parent=False): # Показать системное сообщение (Родительское_окно, Заголовок, Текст, X-%, Y-%, Центрирование)
    msg = qtw.QMessageBox(parent_win if on_parent else None)
    
    msg.setIcon(qtw.QMessageBox.Icon.Information)
    msg.setWindowTitle(title)
    msg.setText(text)
    
    if not on_parent and x_pct is not None and y_pct is not None:
        msg.adjustSize() # Растяжение до внутренних элементов
        move_percent(msg, x_pct, y_pct)
        
    msg.exec()


def move_percent(win, x_pct, y_pct): # Движение из "px" по "%"
    # Получаем размеры доступного экрана
    # app -> место настроек
    # .primaryScreen() -> главный экран
    # .availableGeometry() -> разрешение экрана [разрешенная геометрия]
    screen = app.primaryScreen().availableGeometry()
    
    # Максимальные координаты, при которых окно не вылезает за край
    # Вместо ".geometry", использую ".frameGeometry()" - она учитывает не только само окно, но и системную рамку с заголовком
    max_x = screen.width() - win.frameGeometry().width() # Ширина_экрана - Ширина_окна = Максимальное_Свободное_Пространство_X
    max_y = screen.height() - win.frameGeometry().height() # Высота_экрана - Высота_окна = Максимальное_Свободное_Пространство_Y

    # Защита на случай, если окно больше экрана
    max_x = max(0, max_x) # Выбор большего числа
    max_y = max(0, max_y) # Выбор большего числа

    # Переводим проценты в пиксели (целые числа)
    x = int(max_x * (x_pct / 100))
    y = int(max_y * (y_pct / 100))
    
    win.move(x, y) # Перемещение

def run_single(func): # Одно отрытое окно (Получение_ссылки_задания [aN])
    # Если окно уже открыто:
    if func in opened_windows and opened_windows[func].isVisible(): # Ссылка В Открытых_окнах "opened_windows" И Открытое_окно "opened_windows" видимое -> bool
        win = opened_windows[func] # Окно "win" в Открытах_окнах "opened_windows" [Ссылка]
        win.showNormal()          # Разворачиваем, если окно было свернуто и возращает его обычное состояние в отличие от просто ".show"
        win.move(win.start_pos)   # Возвращаем на стартовые координаты!
        win.resize(win.start_size)# (Опционально) Возвращаем исходный размер
        win.raise_()              # Выводим поверх всех окон
        win.activateWindow()      # Делаем активным; фокус клавиатуры
        return

    # Открытие окон

    # Если окно открывается впервые:
    win = func() # Вызыв задания
    win.start_pos = win.pos()     # Запоминаем, где окно появилось
    win.start_size = win.size()   # Запоминаем его исходный размер
    opened_windows[func] = win    # Запись в Открытые окна

#  Свои классы виджетов 

class Label(qtw.QLabel):
    def __init__(self, text=None, parent=None):
        super().__init__(text, parent)
        self.setFixedSize(200, 60)
        self.setAlignment(qtc.Qt.AlignmentFlag.AlignCenter)

class Button(qtw.QPushButton):
    def __init__(self, text="Кнопка", parent=None):
        super().__init__(text, parent)
        self.setFixedSize(140, 50)

class MainWindow(qtw.QWidget):
    def closeEvent(self, event): # Забронированный метод который вызывается при закритие окна
        app.quit()  # Завершает работу всей программы и закрывает все дочерние окна
        event.accept() # Автоматическое подтверждение

#  Задания (каждое в своём окне) 

def a1():  # Задание 1: координаты
    win = qtw.QWidget()
    win.setWindowTitle("Задание 1: Координаты")
    win.resize(400, 220)
    win.move(100, 100)

    label1 = qtw.QLabel("Добро пожаловать в центр Импульс", win)
    label1.setGeometry(50, 80, 300, 30)
    label1.setText("Новый текст")

    win.show()
    
    return win

def a2():  # Задание 2: кнопка выхода
    win = qtw.QWidget()
    win.setWindowTitle("Задание 2: Выход")
    win.resize(300, 150)
    win.move(520, 100)

    layout = qtw.QVBoxLayout(win)
    button1 = Button("Закрыть это окно")
    button1.clicked.connect(win.close)  # Закроет только это окно
    layout.addWidget(button1, alignment=qtc.Qt.AlignmentFlag.AlignCenter)

    win.show()
    
    return win

def a3():  # Задание 3: смена заголовка
    win = qtw.QWidget()
    win.setWindowTitle("Задание 3: Заголовок")
    win.resize(350, 200)
    win.move(840, 100)

    layout = qtw.QVBoxLayout(win)
    label2 = Label("Стартовый текст")
    button2 = Button("Сменить заголовок")

    def change_title():
        win.setWindowTitle("Новый заголовок")
        label2.setText("Заголовок изменён!")

    button2.clicked.connect(change_title)
    layout.addWidget(label2, alignment=qtc.Qt.AlignmentFlag.AlignCenter)
    layout.addWidget(button2, alignment=qtc.Qt.AlignmentFlag.AlignCenter)

    win.show()
    
    return win

def a4():  # Задание 4: выбор стажёра
    win = qtw.QWidget()
    win.setWindowTitle("Задание 4: Стажёры")
    win.resize(500, 200)
    win.move(100, 370)

    v_line = qtw.QVBoxLayout(win)
    h_line = qtw.QHBoxLayout()

    label3_1 = Label("Выбери стажера")
    v_line.addWidget(label3_1, alignment=qtc.Qt.AlignmentFlag.AlignCenter)

    for name in ("Алина", "Максим", "Дима"): # Перебор имен стажеров
        btn = Button(name)
        btn.clicked.connect(lambda checked=False, n=name: update_label(label3_1, f"Выбран(-а): {n}")) # PyQt отправляет checked: bool
        h_line.addWidget(btn)

    v_line.addLayout(h_line)
    win.show()
    
    return win

def a5():  # Задание 5: диалог "О центре"
    win = qtw.QWidget()
    win.setWindowTitle("Задание 5: О центре")
    win.resize(300, 150)
    win.move(620, 370)

    layout = qtw.QVBoxLayout(win)
    btn_about = Button("О центре")
    btn_about.clicked.connect(
        lambda: show_info(
            win,
            "О IT-хаб “Терриконовая долина”",
            "Центр IT-сообщества\nКараганда, Казахстан\nwww.terricon.kz",
            on_parent=True
        )
    )
    layout.addWidget(btn_about, alignment=qtc.Qt.AlignmentFlag.AlignCenter)

    win.show()
    
    return win

def a6():  # Задание 6 (№3): подтверждение выхода
    win = qtw.QWidget()
    win.setWindowTitle("Терриконовая Долина")
    win.resize(360, 180)
    win.move(200, 200)

    layout = qtw.QVBoxLayout(win)
    lbl = Label("Добро пожаловать в Терриконовую долину!")
    lbl.setFixedWidth(300)  # Расширяем, чтобы длинный текст влез в одну строку
    btn_exit = Button("Выйти")

    def confirm_exit():
        reply = qtw.QMessageBox.question(win, "Выход", "Уверены, что хотите выйти?")
        if reply == qtw.QMessageBox.StandardButton.Yes:
            win.close()

    btn_exit.clicked.connect(confirm_exit)
    layout.addWidget(lbl, alignment=qtc.Qt.AlignmentFlag.AlignCenter)
    layout.addWidget(btn_exit, alignment=qtc.Qt.AlignmentFlag.AlignCenter)

    win.show()
    return win

def a7():  # Задание 7 (№4): регистрация стажёра
    win = qtw.QWidget()
    win.setWindowTitle("Регистрация стажёра")
    win.resize(400, 220)
    win.move(580, 200)

    v_line = qtw.QVBoxLayout(win)

    # Строка 1: Имя + QLineEdit
    row_name = qtw.QHBoxLayout()
    row_name.addWidget(qtw.QLabel("Имя:"))
    name_input = qtw.QLineEdit()
    row_name.addWidget(name_input)
    v_line.addLayout(row_name)

    # Строка 2: Трек + 3 радиокнопки
    row_track = qtw.QHBoxLayout()
    row_track.addWidget(qtw.QLabel("Трек:"))
    
    r_python = qtw.QRadioButton("Python")
    r_sql = qtw.QRadioButton("SQL")
    r_qa = qtw.QRadioButton("QA")
    r_python.setChecked(True)  # Выбираем первый вариант по умолчанию

    for rb in (r_python, r_sql, r_qa):
        row_track.addWidget(rb)
    v_line.addLayout(row_track)

    # Кнопка и метка результата
    btn_reg = Button("Зарегистрировать")
    btn_reg.setFixedWidth(180)
    res_label = Label("")
    res_label.setFixedWidth(350)

    def register():
        name = name_input.text().strip() or "Без имени"
        # Определяем выбранный трек
        track = next((rb.text() for rb in (r_python, r_sql, r_qa) if rb.isChecked()), "Не выбран")
        update_label(res_label, f"{name} зарегистрирован на {track}")

    btn_reg.clicked.connect(register)
    v_line.addWidget(btn_reg, alignment=qtc.Qt.AlignmentFlag.AlignCenter)
    v_line.addWidget(res_label, alignment=qtc.Qt.AlignmentFlag.AlignCenter)

    win.show()
    return win

def a8():  # Задание 8 (№5): анкета стажёра с QGroupBox
    win = qtw.QWidget()
    win.setWindowTitle("Анкета стажёра")
    win.resize(430, 270)
    win.move(200, 420)

    v_line = qtw.QVBoxLayout(win)

    # 1. Строка "Имя"
    row_name = qtw.QHBoxLayout()
    row_name.addWidget(qtw.QLabel("Имя:"))
    name_input = qtw.QLineEdit()
    row_name.addWidget(name_input)
    v_line.addLayout(row_name)

    # 2. Строка "Трек" в QGroupBox
    row_track = qtw.QHBoxLayout()
    row_track.addWidget(qtw.QLabel("Трек:"))
    box_track = qtw.QGroupBox()
    track_hbox = qtw.QHBoxLayout()
    
    r_python = qtw.QRadioButton("Python")
    r_sql = qtw.QRadioButton("SQL")
    r_qa = qtw.QRadioButton("QA")
    r_python.setChecked(True)

    for rb in (r_python, r_sql, r_qa):
        track_hbox.addWidget(rb)
    box_track.setLayout(track_hbox)
    row_track.addWidget(box_track)
    v_line.addLayout(row_track)

    # 3. Строка "Уровень" в QGroupBox 
    row_level = qtw.QHBoxLayout()
    row_level.addWidget(qtw.QLabel("Уровень:"))
    box_level = qtw.QGroupBox()
    level_hbox = qtw.QHBoxLayout()

    r_novice = qtw.QRadioButton("Новичок")
    r_middle = qtw.QRadioButton("Средний")
    r_expert = qtw.QRadioButton("Эксперт")
    r_novice.setChecked(True)

    level_hbox.addWidget(r_novice)
    level_hbox.addWidget(r_middle)
    level_hbox.addWidget(r_expert)
    box_level.setLayout(level_hbox)
    row_level.addWidget(box_level)
    v_line.addLayout(row_level)

    # 4. Кнопка отправки и валидация
    btn_send = Button("Отправить анкету")
    btn_send.setFixedWidth(180)

    def send_form():
        name = name_input.text().strip()
        if not name:
            qtw.QMessageBox.warning(win, "Ошибка", "Пожалуйста, введите имя стажёра!")
            return

        track = next((rb.text() for rb in (r_python, r_sql, r_qa) if rb.isChecked()), "")
        level = next((rb.text() for rb in (r_novice, r_middle, r_expert) if rb.isChecked()), "")

        # Используем готовую функцию show_info!
        show_info(
            win,
            "Анкета принята",
            f"Стажёр: {name}\nТрек: {track}\nУровень: {level}",
            on_parent=True
        )

    btn_send.clicked.connect(send_form)
    v_line.addWidget(btn_send, alignment=qtc.Qt.AlignmentFlag.AlignCenter)

    win.show()
    return win

#

tasks = [(name, obj) for name, obj in globals().items() if name.startswith("a") and name[1:].isdigit()]
# Перебор Ключ(name) и Значение(obj) в "globals()" по условию Если "name" начинается с "а" и Если "name" после Нулевого индекса является Числом -> (name, obj) = tasks

start_num = max((int(name[1:]) for name, _ in tasks), default=0) + 1
# Выбор максимального числа из "name" после Нулевого индекса Перебором в "tasks" -> name, _; Если ничего нету то число по умолчанию "0"; В итог плюсуется однерка -> "start_num" - указывает на границы фукций [aN] 

def make_test_func(num): # Создания ссылок на функцию "test_win"
    def test_win(): # Функция создания окон
        w = qtw.QWidget()
        w.setWindowTitle(f"Тест {num}")
        w.resize(250, 120)
        w.show()
        return w # Для "run_single" -> "opened_windows"; Ссылка на объект окна
    
    return test_win # Возращение ссылки на функцию

for i in range(start_num, start_num): # Количество заполнения шаблонов кнопок в "tasks"
    tasks.append((f"a{i}", make_test_func(i))) # [aN], вызывает функцию для создания ссылки на функцию "test_win" (return)

#  Запуск всех окон сразу 

def main_menu():
    win = MainWindow() # Специальный класс для окон
    win.setWindowTitle("Главное меню")

    main_layout = qtw.QVBoxLayout(win) # "|" слой с родителем "win" 
    main_layout.setContentsMargins(0, 0, 0, 0) # Внутри отступы

    scroll = qtw.QScrollArea() # Ползунок
    scroll.setWidgetResizable(True) # разрешаем свитку внутри растягиваться по ширине (без этой команды PyQt сожмёт кнопки в кашу)
    scroll.setFrameShape(qtw.QFrame.Shape.NoFrame)  # Убираем лишнюю рамку вокруг листалки

    container = qtw.QWidget()
    grid_layout = qtw.QGridLayout(container) # container <- grid_layout; Добавления сетки
    grid_layout.setContentsMargins(15, 15, 15, 15)  # Внутренние отступы от краев окна
    grid_layout.setSpacing(12)                      # Расстояние между самими кнопками
    cols = 3 # Количество колонок

    for index, (func_name, func) in enumerate(tasks): # index = количество карт от 0 до N; func_name = Название_кнопки; func = Ссылка_на_функцию
        row = index // cols # Задача с подсчетом полных ведер с вместимостью [cols] и их заполнение
        col = index % cols # Задача раздать поровну что-то между [cols] людей и ответом будет, то что останется в руках

        '''
        Карточка 1 (a1) -> index = 0:  row = 0 // 3 = 0,  col = 0 % 3 = 0  -> ячейка (0, 0)
        Карточка 2 (a2) -> index = 1:  row = 1 // 3 = 0,  col = 1 % 3 = 1  -> ячейка (0, 1)
        Карточка 3 (a3) -> index = 2:  row = 2 // 3 = 0,  col = 2 % 3 = 2  -> ячейка (0, 2)

        Карточка 4 (a4) -> index = 3:  row = 3 // 3 = 1,  col = 3 % 3 = 0  -> ячейка (1, 0)
        Карточка 5 (a5) -> index = 4:  row = 4 // 3 = 1,  col = 4 % 3 = 1  -> ячейка (1, 1)
        Карточка 6 (a6) -> index = 5:  row = 5 // 3 = 1,  col = 5 % 3 = 2  -> ячейка (1, 2)

        Карточка 7 (a7) -> index = 6:  row = 6 // 3 = 2,  col = 6 % 3 = 0  -> ячейка (2, 0)
        Карточка 8 (a8) -> index = 7:  row = 7 // 3 = 2,  col = 7 % 3 = 1  -> ячейка (2, 1)
        Карточка 9 (a9) -> index = 8:  row = 8 // 3 = 2,  col = 8 % 3 = 2  -> ячейка (2, 2)
        '''

        btn = Button(func_name) # Кнопка
        btn.clicked.connect(lambda checked=False, f=func: run_single(f)) # Функция_кнопки

        grid_layout.addWidget(btn, row, col, alignment=qtc.Qt.AlignmentFlag.AlignCenter) # Добавление_карточек_на_виджет

    scroll.setWidget(container) # scroll <- container
    main_layout.addWidget(scroll) # main_layout <- scroll
    
    # win [div] <- main_layout <- scroll <- container [div] <- grid_layout

    # Считаем идеальный размер с учетом новых отступов
    content_size = container.sizeHint() # Идеальный размер для размещение огромных объектов (типа сколько математический будет нужно)
    screen = app.primaryScreen().availableGeometry() # Размеры экрана
    
    # Ограничиваем высоту n% от экрана, чтобы окно не упиралось в потолок
    max_height = int(screen.height() * 1) # Максимальная высота экрана
    final_height = min(content_size.height(), max_height) # Окно по высоте ровно под кнопки, но не выше высоты монитора
    
    # Добавляем 20px под полосу прокрутки справа
    final_width = content_size.width() + 20

    win.resize(final_width, final_height) # Размер Главного_окна
    win.show()
    move_percent(win, 100, 100)  # Ставим в правый нижний угол с небольшим "воздухом"

    return win

#

main_win = main_menu()

sys.exit(app.exec())
