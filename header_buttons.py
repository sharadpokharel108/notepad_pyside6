from PySide6.QtWidgets import QPushButton
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class HeaderButton(QPushButton):
    def __init__(self, message):
        super().__init__(message)

        self.setFont(QFont("Segoe UI", 10))

        self.setStyleSheet("""
            QPushButton {
                background-color: #4A90E2;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 8px 16px;
            }

            QPushButton:hover {
                background-color: #357ABD;
            }

            QPushButton:pressed {
                background-color: #2C5F9E;
                padding-left: 10px;
                padding-top: 10px;
                transform: scale(0.98);
            }
        """)
        