# main.py

import sys
from PySide6.QtWidgets import QApplication, QWidget,QHBoxLayout,QVBoxLayout
from PySide6.QtGui import  QFont,QTextCharFormat

from header_buttons import HeaderButton
from header_layout import header_layout
from text_layout import text_layout
from text_content import text_content
from edit_buttons import edit_buttons
from font_widget import FontComboBox
from font_size import FontSizeBox
from PySide6.QtCore import Qt


class MyNotepad(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My Notepad")
        self.resize(800, 600)

        self.setup_ui()
        self.create_layout()
        self.create_widgets()
        self.adding_widgets()
        
        self.events_to_make_on_click()
        self.custom_signals()
        self.events_on_font()

    def setup_ui(self):
        self.text=text_content()

        
    def create_layout(self):
        self.main_layout=QVBoxLayout(self)
        self.top_layout=header_layout()                    #for header like save,file,clear
        self.edit_layout=header_layout()                   #for editing buttons
        self.text_layout=text_layout()                   #where text will be written
        self.footer_layout=QHBoxLayout()                 #later for any future use
        
        
        self.main_layout.addLayout(self.top_layout,2)
        self.main_layout.addLayout(self.edit_layout,1)                              #adding layout
        self.main_layout.addLayout(self.text_layout,10)
        self.main_layout.addLayout(self.footer_layout,1)

        
        
    def create_widgets(self):
        self.save=HeaderButton("save")
        self.file=HeaderButton("file")                                     #making widgets for top
        self.clear=HeaderButton("clear")
        
        
        self.bold=edit_buttons("icons/bold.png")
        self.ittalic=edit_buttons("icons/ittalic.png")
        self.underilne=edit_buttons("icons/underline.png")
        self.superscript=edit_buttons("icons/superscript.jpg")
        self.subscript=edit_buttons("icons/subscript.jpg")


        self.font_family=FontComboBox()
        self.font_size=FontSizeBox()
        
        
    
    def adding_widgets(self):



        self.top_layout.addWidget(self.save,1,alignment=Qt.AlignLeft)
        self.top_layout.addWidget(self.file,1,alignment=Qt.AlignLeft)               #adding widgets to top
        self.top_layout.addWidget(self.clear,1,alignment=Qt.AlignLeft)
        self.top_layout.addStretch(20)
        
        self.edit_layout.addWidget(self.bold,1)
        self.edit_layout.addWidget(self.ittalic,1)
        self.edit_layout.addWidget(self.underilne,1)                                #adding widgets to edit_layout
        self.edit_layout.addWidget(self.superscript,1)
        self.edit_layout.addWidget(self.subscript,1)
        self.edit_layout.addStretch(5)
        
        self.edit_layout.addWidget(self.font_family,1)
        self.edit_layout.addWidget(self.font_size,1)

        self.edit_layout.addStretch(20)
        
        self.text_layout.addWidget(self.text)
        
        
    def add_content_in_text(self):
        pass
        
        
    def events_to_make_on_click(self):
        self.bold.clicked.connect(self.text.make_bold)
        self.ittalic.clicked.connect(self.text.make_italic)
        self.underilne.clicked.connect(self.text.make_underline)
        self.superscript.clicked.connect(self.text.make_superscript)
        self.subscript.clicked.connect(self.text.make_subscript)
        
    def events_on_font(self):
        self.font_size.valueChanged.connect(self.update_font)
        self.font_family.currentTextChanged.connect(self.update_family)
        
    def update_font(self):
        fmt = QTextCharFormat()

        font = self.font_family.get_font_family()  # or current font name
        fmt.setFontFamily(font)

        fmt.setFontPointSize(self.font_size.value())

        self.text.setCurrentCharFormat(fmt)
        
    def update_family(self):
        family = self.font_family.get_font_family()

        fmt = QTextCharFormat()
        fmt.setFontFamily(family)
        fmt.setFontPointSize(self.font_size.value())

        self.text.setCurrentCharFormat(fmt)
        
        
    def custom_signals(self):
        self.text.superscript_signal.connect(self.check_subscript)
        self.text.subscript_signal.connect(self.check_superscript)
        
    def check_subscript(self):
        self.subscript.blockSignals(True)
        self.subscript.setChecked(False)
        self.subscript.blockSignals(False)
    
    
    def check_superscript(self):
        self.superscript.blockSignals(True)
        self.superscript.setChecked(False)
        self.superscript.blockSignals(False)
        
        
        
def main():
    app = QApplication(sys.argv)

    window = MyNotepad()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()