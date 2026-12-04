import sys
import numpy as np
import csv
from PySide6 import QtWidgets
from PySide6.QtCore import Slot

class UserInterface(QtWidgets.QMainWindow):
    
    def __init__(self):
           
        super().__init__()

        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)

        hbox = QtWidgets.QHBoxLayout()
        central_widget.setLayout(hbox)

        self.text_widget = QtWidgets.QTextEdit()
        hbox.addWidget(self.text_widget)

        vbox = QtWidgets.QVBoxLayout()
        hbox.addLayout(vbox)

        vbox.addStretch()

        self.Send_button = QtWidgets.QPushButton("Send")
        vbox.addWidget(self.Send_button)

def main():
    """Starts up the UI
    """    
    app = QtWidgets.QApplication(sys.argv)
    ui = UserInterface()
    ui.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main() 
