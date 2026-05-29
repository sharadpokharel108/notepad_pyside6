from PySide6.QtWidgets import QVBoxLayout
class text_layout(QVBoxLayout):
    def __init__(self):
        super().__init__()
        self.setContentsMargins(0,0,0,0)
