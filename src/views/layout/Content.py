from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QStackedLayout, QStackedWidget

from src.controller.DownloadWindowController import DownloadWindowController
from src.style import BASE_BACKGROUND, WHITE_BACKGROUND
from src.views.window.BatchDownloadWindow import BatchDownloadWindow
from src.views.window.DownloadWindow import DownloadWindow
from src.views.window.SettingWindow import SettingWindow


class Content(QWidget):
    def __init__(self, view1: DownloadWindow, view2: BatchDownloadWindow, view3: SettingWindow):
        super().__init__()

        self.stack = QStackedWidget()

        self.page1 = view1
        self.page2 = view2
        self.page3 = view3

        self.stack.addWidget(self.page1)
        self.stack.addWidget(self.page2)
        self.stack.addWidget(self.page3)
        self.stack.setCurrentIndex(0)

        # 添加这部分 - 将stack添加到布局
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.stack)
        self.setLayout(layout)

        # self.download_page_controller = DownloadWindowController(
        #     view=self.page1,
        #     app_state=None
        # )
