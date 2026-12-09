import sys, pathlib, json, Path_Search
from PyQt6 import QtCore as QtC
from PyQt6 import QtWidgets as QtW
from PyQt6 import QtGui as QtG

'''Памятка для себя

    Флаги (WindowType) - внешний вид окна для ОС (рамка, тип, поверх всех).
    Атрибуты (WidgetAttribute) - внутреннее поведение внутри Qt (память, клики, отрисовка).
    
'''

class Window(QtW.QWidget):
    def __init__(
            self, # Ссылка на объект
            parents_Window=None, # Родительское окно
            *, # Обязательно указать Имя чтобы изменить параметр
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
            current_flags = kwargs.get("flags", QtC.Qt.WindowType(0))
            kwargs["flags"] = current_flags | QtC.Qt.WindowType.Window

        ''' Примерный принцип работы "super()"

        super() -> super(Window, self) -> type(self).__mro__ -> tuple(Parents)[n+1]
        
        '''
        super().__init__(parent=parents_Window, **kwargs)

        # Если "parents_Window" !> "None" И "delete_on_close" -> "bool" 
        if parents_Window is not None and delete_on_close:
            self.setAttribute(QtC.Qt.WidgetAttribute.WA_DeleteOnClose)

        self.previous_geometry = None # Для сохранения размера окна
        self.screen_A = QtW.QApplication.primaryScreen() # Получение параметров экрана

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
        win_size = QtC.QSize(*(x * self.win_scale for x in self.win_ratio)) # Распаковка как *args или **kwargs | <class 'generator'> -> <class 'int'>
        self.resize(win_size)
        
        self.info = {
            'pc_screen_size': (self.screen_A.size().width(), self.screen_A.size().height()) if self.screen_A else None,
            'available_size': (self.screen_A.availableSize().width(), self.screen_A.availableSize().height())if self.screen_A else None,
            'win_scale': self.win_scale,
            'win_ratio': self.win_ratio,
        }

    def _apply_icon(self):
        if not self.icon:
            return

        icon_path = (
            str(self.icon)
            if pathlib.Path(self.icon).is_file()
            else Path_Search.find_file(self.icon, __file__)
        )

        if icon_path:
            self.setWindowIcon(QtG.QIcon(icon_path))


    def move_percent(self, x_pct: float, y_pct: float):
        if self.screen_A is None:
            return
        screen = self.screen_A.availableGeometry()
        max_x = max(0, screen.width() - self.frameGeometry().width())
        max_y = max(0, screen.height() - self.frameGeometry().height())

        self.move(int(max_x * (x_pct / 100)), int(max_y * (y_pct / 100)))

    def set_win_scale(self, value_1):
        self.win_scale = value_1
        self._update_geometry()

    def set_win_ratio(self, value_1, value_2):
        self.win_ratio = (value_1, value_2)
        self._update_geometry()

    def toggle_fullscreen(self):
        if not self.isFullScreen():
            self.previous_geometry = self.saveGeometry()
            self.showFullScreen()
        else:
            self.showNormal()
            if self.previous_geometry:
                self.restoreGeometry(self.previous_geometry)

    def keyPressEvent(self, event):
        if event.key() == QtC.Qt.Key.Key_Any:
            pass

        else:
            # Для стандартных клавиш "PyQt"
            super().keyPressEvent(event)

    def closeEvent(self, event):
        # Если это главное окно (is_app_root=True), закрываем вообще всё приложение
        if self.is_app_root:
            QtW.QApplication.quit()
        event.accept()

    def __str__(self):
        return json.dumps(self.info, indent=4, ensure_ascii=False)

class Label(QtW.QLabel):
    pass # TODO: на потом

if __name__ == "__main__":
    win_scale = 10
    win_ratio = (100, 100)
    a1 = (x * win_scale for x in win_ratio) # <- Генератор: итератор
    print(type(a1))
    print(type(next(a1)))
    print(type(Window.__mro__))