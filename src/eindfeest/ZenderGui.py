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

