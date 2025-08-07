from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from src.style import BASE_BACKGROUND, WHITE_BACKGROUND


class Sidebar(QWidget):
    def __init__(self):
        super().__init__()

        self.setFixedWidth(160)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 20, 0, 20)

        v_layout1 = QVBoxLayout()

        v_layout1.setSpacing(5)
        self.down_btn = QPushButton("视频下砸")
        self.batch_down_btn = QPushButton("批量下砸")

        self.down_btn.setStyleSheet(WHITE_BACKGROUND)
        self.batch_down_btn.setStyleSheet(WHITE_BACKGROUND)

        v_layout1.addWidget(self.down_btn)
        v_layout1.addWidget(self.batch_down_btn)

        v_layout2 = QVBoxLayout()

        self.setting_btn = QPushButton("设置")
        self.setting_btn.setStyleSheet(WHITE_BACKGROUND)

        v_layout2.addWidget(self.setting_btn)

        main_layout.addLayout(v_layout1)
        main_layout.addStretch()
        main_layout.addLayout(v_layout2)

        self.setLayout(main_layout)
