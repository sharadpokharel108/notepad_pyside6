from PySide6.QtWidgets import (
    QApplication, QWidget, QFormLayout,
    QLineEdit, QSpinBox
)
import sys

app = QApplication(sys.argv)

window = QWidget()
layout = QFormLayout()

name_input = QLineEdit()
age_input = QSpinBox()
age_input.setRange(0, 120)

layout.addRow("Name:", name_input)
layout.addRow("Age:", age_input)

window.setLayout(layout)
window.setWindowTitle("QFormLayout Example")
window.show()

sys.exit(app.exec())