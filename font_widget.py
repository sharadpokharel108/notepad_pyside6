from PySide6.QtWidgets import QComboBox
from PySide6.QtGui import QFontDatabase, QFont
from PySide6.QtCore import Qt

class FontComboBox(QComboBox):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setEditable(False)
        self.setInsertPolicy(QComboBox.NoInsert)

        db = QFontDatabase()

        # Safe font list (no Scalable flag in PySide6)
        fonts = db.families()

        self.addItems(fonts)

        # Optional: preview fonts in their own style
        for i, font in enumerate(fonts):
            self.setItemData(i, QFont(font), Qt.FontRole)

        self.setFont(QFont("Arial", 11))
        index = self.findText("Arial")
        if index != -1:
            self.setCurrentIndex(index)
        
    def get_font_family(self):
        return self.currentText()
