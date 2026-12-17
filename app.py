from PySide6 import QtCore, QtWidgets


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self._timer = QtCore.QTimer()
        self._timer.timeout.connect(self._process_next_step)

        self._steps = []
        self._current_step = 0

        layout = QtWidgets.QVBoxLayout()
        self.label = QtWidgets.QLabel("Tick tester")
        self.button = QtWidgets.QPushButton("START")
        self.button.pressed.connect(self._start_sequence)
        layout.addWidget(self.label)
        layout.addWidget(self.button)

        w = QtWidgets.QWidget()
        w.setLayout(layout)
        self.setCentralWidget(w)
        self.show()

    def _start_sequence(self):
        # Build the full list of steps
        self._steps = []
        tick_count = 0
        for n in range(3):
            for m in range(5):
                self._steps.append(
                    f"n={n}, m={m} | Timer tick: {tick_count}"
                )
                tick_count += 1
        self._steps.append("do one more thing")

        self._current_step = 0
        self._timer.start(1000)

    def _process_next_step(self):
        if self._current_step < len(self._steps):
            step = self._steps[self._current_step]
            print(step)
            self.label.setText(step)
            self._current_step += 1
        else:
            self._timer.stop()
            print("Sequence complete.")
            self.label.setText("Sequence complete.")


app = QtWidgets.QApplication([])
window = MainWindow()
app.exec()
