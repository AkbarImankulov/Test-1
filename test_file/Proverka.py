from PyQt6 import QtCore, QtWidgets

widget_class = QtWidgets.QLineEdit  # Подставь сюда любой класс (QWidget, QPushButton, QShortcut и т.д.)

for name in dir(widget_class):
    attr = getattr(widget_class, name)
    if isinstance(attr, QtCore.pyqtSignal):
        print(name)

