from PySide6.QtWidgets import QApplication, QPushButton
from PySide6.QtGui import QIcon

app = QApplication([])

button = QPushButton()
button.setIcon(QIcon("icons/save.png"))

button.show()
app.exec()

