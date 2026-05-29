import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QTextEdit
from PySide6.QtGui import QAction, QFont

class Editor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mini Editor")
        self.resize(600, 400)

        self.text = QTextEdit()
        self.setCentralWidget(self.text)

        toolbar = self.addToolBar("Format")

        # Bold action
        bold_action = QAction("Boldd", self)
        bold_action.triggered.connect(self.make_bold)
        toolbar.addAction(bold_action)

        # Italic action
        italic_action = QAction("Italic", self)
        italic_action.triggered.connect(self.make_italic)
        toolbar.addAction(italic_action)

    def make_bold(self):
        fmt = self.text.currentFont()
        fmt.setBold(not fmt.bold())
        self.text.setCurrentFont(fmt)

    def make_italic(self):
        fmt = self.text.currentFont()
        fmt.setItalic(not fmt.italic())
        self.text.setCurrentFont(fmt)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Editor()
    window.show()
    sys.exit(app.exec())