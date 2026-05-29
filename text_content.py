from PySide6.QtWidgets import QTextEdit
from PySide6.QtGui import QTextCharFormat, QFont
from PySide6.QtCore import Signal

class text_content(QTextEdit):
    superscript_signal=Signal()
    subscript_signal=Signal()
    def __init__(self):
        super().__init__()
        self.cursorPositionChanged.connect(self.position_changed)
        self._lastselection=""
    def position_changed(self):
        
        my_cursor=self.textCursor()
        if(my_cursor.hasSelection()):
            if(my_cursor.selectedText()!=self._lastselection):
                print(my_cursor.selectedText())
                self._lastselection=my_cursor.selectedText()
        else:
            self._lastselection=""
            
            
            
    def change_font_family(self, font_name):
        my_cursor=self.textCursor()
        new_font=QTextCharFormat()
        new_font=QFont(font_name)
        my_cursor.mergeCharFormat(new_font)
        
    def change_font_size(self, font_size):
        my_cursor=self.textCursor()

        new_font=QTextCharFormat()
        new_font=new_font.setFontPointSize(font_size)
        my_cursor.mergeCharFormat(new_font)
        
        




    def make_bold(self, state):
        cursor = self.textCursor()
        fmt = cursor.charFormat()  # get current format
        fmt.setFontWeight(QFont.Bold if state else QFont.Normal)
        cursor.mergeCharFormat(fmt)
        self.setCurrentCharFormat(fmt)

    def make_italic(self, state):
        cursor = self.textCursor()
        fmt = cursor.charFormat()  # get current format
        fmt.setFontItalic(state)
        cursor.mergeCharFormat(fmt)
        self.setCurrentCharFormat(fmt)

    def make_underline(self, state):
        cursor = self.textCursor()
        fmt = cursor.charFormat()  # get current format
        fmt.setFontUnderline(state)
        cursor.mergeCharFormat(fmt)
        self.setCurrentCharFormat(fmt)

    def make_superscript(self, state):
        if state:
            self.superscript_signal.emit()
        cursor = self.textCursor()
        fmt = cursor.charFormat()  # get current format
        fmt.setVerticalAlignment(QTextCharFormat.AlignSuperScript if state else QTextCharFormat.AlignNormal)
        cursor.mergeCharFormat(fmt)
        self.setCurrentCharFormat(fmt)

    def make_subscript(self, state):
        if state:
            self.subscript_signal.emit()
        cursor = self.textCursor()
        fmt = cursor.charFormat()  # get current format
        fmt.setVerticalAlignment(QTextCharFormat.AlignSubScript if state else QTextCharFormat.AlignNormal)
        cursor.mergeCharFormat(fmt)
        self.setCurrentCharFormat(fmt)