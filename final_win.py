from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from instr import *


def ruffier_index(p1, p2, p3):
    return (4 * (p1 + p2 + p3) - 200) / 10


def heart_level(index, age):
    """Level from the Ruffier table. Younger children get higher limits:
    +1.5 for every 2 years under 15."""
    if age < 7:
        return txt_nodata
    if age >= 15:
        shift = 0
    elif age >= 13:
        shift = 1.5
    elif age >= 11:
        shift = 3
    elif age >= 9:
        shift = 4.5
    else:                      # 7 or 8 years
        shift = 6
    if index >= 15 + shift:
        return txt_res1
    elif index >= 11 + shift:
        return txt_res2
    elif index >= 6 + shift:
        return txt_res3
    elif index >= 0.5 + shift:
        return txt_res4
    else:
        return txt_res5


class FinalWin(QWidget):
    def __init__(self, exp):
        super().__init__()
        self.exp = exp
        self.set_appear()
        self.initUI()
        self.show()

    def set_appear(self):
        self.setWindowTitle(txt_title)
        self.resize(win_width, win_height)
        self.move(win_x, win_y)

    def initUI(self):
        index = ruffier_index(self.exp.t1, self.exp.t2, self.exp.t3)
        level = heart_level(index, self.exp.age)
        self.index_text = QLabel(txt_index + str(round(index, 1)))
        self.workheart_text = QLabel(txt_workheart + level)
        self.layout = QVBoxLayout()
        self.layout.addWidget(self.index_text, alignment=Qt.AlignCenter)
        self.layout.addWidget(self.workheart_text, alignment=Qt.AlignCenter)
        self.setLayout(self.layout)
