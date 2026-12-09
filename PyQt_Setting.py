import pathlib, json, Path_Search
from PyQt6 import QtCore as QtC
from PyQt6 import QtWidgets as QtW
from PyQt6 import QtGui as QtG

'''Памятка для себя

    Геометрические типы (Geometry):

        QPoint - позиция (x, y).

            self.pos()                     <- позиция виджета.
            self.mapToGlobal(QPoint(0, 0)) <- глобальная позиция на экране.

        QSize - размеры (width, height).
        
            size()
            availableSize()

        QRect - прямоугольная область (x, y, width, height).

            self.geometry()
            self.availableGeometry()
            self.frameGeometry()

        QMargins - отступы с четырёх сторон (left, top, right, bottom).
        QLine - линия между двумя точками.
        QRegion - область, состоящая из одной или нескольких фигур.

            self.mask()      <- получить установленную маску.
            self.setMask()   <- установить маску.
            self.clearMask() <- удалить маску.

        F-версии (QPointF, QSizeF, QRectF и т.д.) -
        аналогичные типы, но с дробными координатами.

    Флаги (WindowType) - внешний вид окна для ОС (рамка, тип, поверх всех).
    Атрибуты (WidgetAttribute) - внутреннее поведение внутри Qt (память, клики, отрисовка).
    
'''

class Window(QtW.QWidget):
    def __init__(
            self, # Ссылка на объект
            parents_Window=None, # Родительское окно
            *, # Обязательно указать Имя чтобы изменить параметр
            min_size=None, # Минимальный размер
            max_size=None, # Максимальный размер
            title="", # Заголовок
            win_scale=40, # Растяжение
            win_ratio=(16, 9), # Соотношение сторон
            icon=None, # Иконка окна
            is_app_root=False, # Является ли Корневым объектом
            as_separate_window=True, # Отделяемое окно
            delete_on_close=False, # Удалить из памяти при закрытие
            **kwargs # Любые параметры с Именем
        ):

        ''' Задача Создать отдельно окно закрепелнное к родителькому -> ?

            1. Надо указать родителя

            2. Добавляем Qt.WindowType.Window, чтобы дочернее окно открылось как отдельное окно, а не встроилось внутрь родителя.

            2.1. Объединяем через | с уже переданными флагами (или пустым WindowType(0)), чтобы не стереть модификаторы (например, FramelessWindowHint).

        '''

        # Если "parents_Window" !> "None" И "as_separate_window" -> "bool" 
        if parents_Window is not None and as_separate_window:
            # Получение флагов, иначе установить все по "нулям"
            current_flags = kwargs.get("flags", QtC.Qt.WindowType(0))
            # Наложение параметров с помощью "|" и изменение флага
            kwargs["flags"] = current_flags | QtC.Qt.WindowType.Window

        ''' Примерный принцип работы "super()"

        super() -> super(Window, self) -> type(self).__mro__ -> tuple(Parents)[n+1]
        
        '''
        super().__init__(parent=parents_Window, **kwargs)

        self.app = QtW.QApplication.instance()
                        
        if self.app is None:
            return
 
        if delete_on_close:
            # "WA" - означает Widget Attribute
            self.setAttribute(QtC.Qt.WidgetAttribute.WA_DeleteOnClose)

        if title is not None:
            self.setWindowTitle(title)

        if min_size is not None:
            self.setMinimumSize(*min_size)

        if max_size is not None:
            self.setMaximumSize(*max_size)

        # Для сохранения размера окна
        self.previous_geometry = None

        # Получение мониторов
        self.screen_A = self.app.primaryScreen()
        self.screen_B = self.app.screens()

        # Подключение сигналов для обновление информаций
        self.app.screenAdded.connect(self._update_screens)
        self.app.screenRemoved.connect(self._update_screens)
        self.app.primaryScreenChanged.connect(self._update_screens)

        # Параметры для окна
        self.win_scale = win_scale
        self.win_ratio = win_ratio

        self.icon = icon
        self.is_app_root = is_app_root

        # Настройка F11
        self._f11_shortcut = QtG.QShortcut("F11", self)
        self._f11_shortcut.setContext(QtC.Qt.ShortcutContext.WidgetWithChildrenShortcut)
        self._f11_shortcut.activated.connect(self.toggle_fullscreen)
        self._f11_shortcut.setAutoRepeat(False)

        self._update_geometry()
        self._apply_icon()

    def _update_geometry(self):
        # Распаковка как *args или **kwargs | <class 'generator'> -> <class 'int'>
        win_size = QtC.QSize(*(x * self.win_scale for x in self.win_ratio))
        self.resize(win_size)

    def _update_screens(self, screen=None):

        self.screen_A = self.app.primaryScreen()
        self.screen_B = self.app.screens()

    def _apply_icon(self):

        if not self.icon:
            return

        icon_path = (
            str(self.icon)
            if pathlib.Path(self.icon).is_file() # Если это файл
            else Path_Search.find_file(self.icon, __file__) # Иначе Поиск по имени файла
        )

        if icon_path: # Если не пусто, то применение иконки
            self.setWindowIcon(QtG.QIcon(icon_path))


    def move_percent(self, x_pct: float, y_pct: float, screen_index=None):

        if screen_index is None:
            screen = self.screen_A

        elif 0 <= screen_index < len(self.screen_B):
            screen = self.screen_B[screen_index]

        else:
            return False

        if screen is None:
            return False

        # Получение координат с размерами окна
        geometry = screen.availableGeometry()

        # Ограничение процентов диапазоном 0-100
        x_pct = max(0, min(100, x_pct))
        y_pct = max(0, min(100, y_pct))

        # Получение максимального смещения окна внутри доступной области
        max_x = max(0, geometry.width() - self.frameGeometry().width())
        max_y = max(0, geometry.height() - self.frameGeometry().height())

        '''
            ?_pct - Процент координаты

            ?_pct / 100 - Получение коэффициент процента

            max_? * (?_pct / 100) - Получение значения процента в допустимых координатах
        '''

        x = geometry.x() + int(max_x * x_pct / 100)
        y = geometry.y() + int(max_y * y_pct / 100)

        self.move(x, y)

        return True

    def center_on_screen(self, screen_index=None):

        # Выбор монитора
        if screen_index is None:
            screen = self.screen_A

        elif 0 <= screen_index < len(self.screen_B):
            screen = self.screen_B[screen_index]

        else:
            return False

        if screen is None:
            return False

        # Получение доступной области экрана
        area = screen.availableGeometry()

        # Получение размеров внешней рамки окна
        frame = self.frameGeometry()

        # Получение центра экрана
        center_x = area.x() + area.width() // 2
        center_y = area.y() + area.height() // 2

        # Смещение относительно центра экрана на половину размера окна
        x = center_x - frame.width() // 2
        y = center_y - frame.height() // 2

        self.move(x, y)

        return True

    # Просто функций изменения

    def set_win_scale(self, value_1):

        self.win_scale = value_1
        self._update_geometry()

    def set_win_ratio(self, value_1, value_2):

        self.win_ratio = (value_1, value_2)
        self._update_geometry()

    # =

    def toggle_fullscreen(self):

        # Если не полноэкранный режим
        if not self.isFullScreen():
            # Сохранаяем Геометрию(Координаты, размер, состояние) окна в переменную
            self.previous_geometry = self.saveGeometry()
            # Переводим режим
            self.showFullScreen()

        else:
            # Нормальный режим
            self.showNormal()

            # Если не пусто
            if self.previous_geometry:
                # То возращаем параметры окна
                self.restoreGeometry(self.previous_geometry)

    def get_display_info(self):

        screens_info = []

        # Получение информации обо всех мониторах
        for i, screen in enumerate(self.screen_B):

            geometry = screen.geometry()
            available = screen.availableGeometry()

            screens_info.append({
                "index": i,
                "name": screen.name(),
                "is_primary": screen == self.screen_A,

                "pc_screen_size": (
                    screen.size().width(),
                    screen.size().height()
                ),

                "available_size": (
                    screen.availableSize().width(),
                    screen.availableSize().height()
                ),

                "geometry": (
                    geometry.x(),
                    geometry.y(),
                    geometry.width(),
                    geometry.height()
                ),

                "available_geometry": (
                    available.x(),
                    available.y(),
                    available.width(),
                    available.height()
                )
            })

        return {
            "screens_count": len(self.screen_B),
            "screens": screens_info,
        }

    def get_window_info(self):

        pos = self.pos()
        size = self.size()
        frame = self.frameGeometry()

        return {
            "title": self.windowTitle(),

            # Положение окна
            "position": (
                pos.x(),
                pos.y()
            ),

            # Размер окна
            "size": (
                size.width(),
                size.height()
            ),

            # Внешняя геометрия вместе с рамкой
            "frame_geometry": (
                frame.x(),
                frame.y(),
                frame.width(),
                frame.height()
            ),

            # Ограничения размера
            "minimum_size": (
                self.minimumSize().width(),
                self.minimumSize().height()
            ),

            "maximum_size": (
                self.maximumSize().width(),
                self.maximumSize().height()
            ),

            # Состояние окна
            "is_visible": self.isVisible(),
            "is_active": self.isActiveWindow(),
            "is_fullscreen": self.isFullScreen(),
            "is_maximized": self.isMaximized(),
            "is_minimized": self.isMinimized()
        }

    def get_info(self):

        return {
            "display": self.get_display_info(),
            "window": self.get_window_info(),

            "win_scale": self.win_scale,
            "win_ratio": self.win_ratio
        }

    # Функций PyQt6

    def keyPressEvent(self, event): # TODO: На потом
        if event.key() == QtC.Qt.Key.Key_Any:
            pass

        else:
            # Для стандартных клавиш "PyQt"
            super().keyPressEvent(event)

    def closeEvent(self, event):
        # Если это главное окно (is_app_root=True), закрываем вообще всё приложение
        if self.is_app_root:
            QtW.QApplication.quit()

        # Подтверждаю эвент
        event.accept()

    # =

    def __str__(self):
        return json.dumps(
            self.get_info(), 
            indent=4, 
            ensure_ascii=False
        )

class Label(QtW.QLabel):
    pass # TODO: на потом

if __name__ == "__main__":
    win_scale = 10
    win_ratio = (100, 100)
    a1 = (x * win_scale for x in win_ratio) # <- Генератор: итератор
    print(type(a1))
    print(type(next(a1)))
    print(type(Window.__mro__))