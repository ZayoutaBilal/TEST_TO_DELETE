from PyQt5.QtCore import Qt, QTimer, QTime
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (QWidget, QLabel, QPushButton, QLineEdit,
                             QVBoxLayout, QHBoxLayout)
from instr import *
from final_win import *


class Experiment():
    """Stores the data entered on screen 2."""
    def __init__(self, age, test1, test2, test3):
        self.age = age
        self.t1 = test1
        self.t2 = test2
        self.t3 = test3


class TestWin(QWidget):
    def __init__(self):
        super().__init__()
        self.timer = QTimer()          # one timer, reused by the 3 tests
        self.time = QTime(0, 0, 0)
        self.set_appear()
        self.initUI()
        self.connects()
        self.show()

    def set_appear(self):
        self.setWindowTitle(txt_title)
        self.resize(win_width, win_height)
        self.move(win_x, win_y)

    def initUI(self):
        self.name_text = QLabel(txt_name)
        self.line_name = QLineEdit()
        self.line_name.setPlaceholderText(txt_hintname)
        self.age_text = QLabel(txt_age)
        self.line_age = QLineEdit()
        self.line_age.setPlaceholderText(txt_hintage)
        self.test1_text = QLabel(txt_test1)
        self.btn_test1 = QPushButton(txt_starttest1)
        self.line_test1 = QLineEdit()
        self.line_test1.setPlaceholderText(txt_hinttest1)
        self.test2_text = QLabel(txt_test2)
        self.btn_test2 = QPushButton(txt_starttest2)
        self.test3_text = QLabel(txt_test3)
        self.btn_test3 = QPushButton(txt_starttest3)
        self.line_test2 = QLineEdit()
        self.line_test2.setPlaceholderText(txt_hinttest2)
        self.line_test3 = QLineEdit()
        self.line_test3.setPlaceholderText(txt_hinttest3)
        self.btn_next = QPushButton(txt_sendresults)
        self.error_text = QLabel('')
        self.error_text.setStyleSheet('color: rgb(200, 0, 0)')
        self.text_timer = QLabel(txt_timer)
        self.text_timer.setFont(QFont('Times', 36, QFont.Bold))

        self.l_line = QVBoxLayout()
        self.r_line = QVBoxLayout()
        self.h_line = QHBoxLayout()
        for widget in [self.name_text, self.line_name, self.age_text, self.line_age,
                       self.test1_text, self.btn_test1, self.line_test1,
                       self.test2_text, self.btn_test2,
                       self.test3_text, self.btn_test3, self.line_test2, self.line_test3]:
            self.l_line.addWidget(widget, alignment=Qt.AlignLeft)
        self.l_line.addWidget(self.btn_next, alignment=Qt.AlignCenter)
        self.l_line.addWidget(self.error_text, alignment=Qt.AlignCenter)
        self.r_line.addWidget(self.text_timer, alignment=Qt.AlignCenter)
        self.h_line.addLayout(self.l_line)
        self.h_line.addLayout(self.r_line)
        self.setLayout(self.h_line)

    def connects(self):
        self.btn_next.clicked.connect(self.next_click)
        self.btn_test1.clicked.connect(self.timer_test)
        self.btn_test2.clicked.connect(self.timer_sits)
        self.btn_test3.clicked.connect(self.timer_final)
        self.timer.timeout.connect(self.tick)

    # ---------- timers ----------
    def start_timer(self, seconds, step_ms, mode):
        """Start a countdown of `seconds`, one step every `step_ms` milliseconds."""
        self.timer.stop()
        self.mode = mode
        self.time = QTime(0, 0, 0).addSecs(seconds)
        self.show_time()
        self.timer.start(step_ms)

    def timer_test(self):          # test 1: 15 seconds
        self.start_timer(15, 1000, 'test1')

    def timer_sits(self):          # test 2: 30 squats, one every 1.5 s
        self.start_timer(30, 1500, 'sits')

    def timer_final(self):         # test 3: one minute
        self.start_timer(60, 1000, 'final')

    def tick(self):
        self.time = self.time.addSecs(-1)
        self.show_time()
        if self.time == QTime(0, 0, 0):
            self.timer.stop()

    def show_time(self):
        if self.mode == 'sits':
            # show only the squats left
            self.text_timer.setText(self.time.toString('hh:mm:ss')[6:8])
            self.text_timer.setStyleSheet('color: rgb(0, 0, 0)')
            return
        self.text_timer.setText(self.time.toString('hh:mm:ss'))
        seconds_left = self.time.second() + 60 * self.time.minute()
        if self.mode == 'final' and 15 < seconds_left <= 45:
            self.text_timer.setStyleSheet('color: rgb(0, 0, 0)')   # rest
        else:
            self.text_timer.setStyleSheet('color: rgb(0, 150, 0)') # measure

    # ---------- send results ----------
    def next_click(self):
        values = [self.line_age.text(), self.line_test1.text(),
                  self.line_test2.text(), self.line_test3.text()]
        if not all(v.strip().isdigit() for v in values) or int(values[0]) < 7:
            self.error_text.setText(txt_error)
            return
        self.timer.stop()
        self.exp = Experiment(int(values[0]), int(values[1]),
                              int(values[2]), int(values[3]))
        self.fw = FinalWin(self.exp)
        self.hide()
