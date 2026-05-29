from PySide6.QtWidgets import QPushButton
from PySide6.QtGui import QIcon
from PySide6.QtCore import Qt

class edit_buttons(QPushButton):
    def __init__(self,file_path):
        super().__init__()
        self.setIcon(QIcon(file_path))
        self.setCheckable(True)
        self.setFocusPolicy(Qt.NoFocus)