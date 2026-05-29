from PySide6.QtWidgets import QSpinBox
from PySide6.QtGui import QFont

class FontSizeBox(QSpinBox):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setRange(6, 120)
        self.setValue(12)
        self.setSingleStep(1)
        self.setSuffix(" px")

        
    def getFont(self):
        return self.value()