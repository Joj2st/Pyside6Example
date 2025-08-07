from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QApplication

from src.controller.ContentController import ContentController
from src.controller.DownloadWindowController import DownloadWindowController
from src.controller.SidebarController import SidebarController
from src.store.AppSignalStore import AppSignalStore
from src.views.layout.Content import Content
from src.views.layout.Sidebar import Sidebar
from src.style import BASE_BACKGROUND, WHITE_BACKGROUND
from src.views.window.BatchDownloadWindow import BatchDownloadWindow
from src.views.window.DownloadWindow import DownloadWindow
from src.views.window.SettingWindow import SettingWindow


class MainWindow(QWidget):
    def __init__(self, view: Sidebar, view2: Content):
        super().__init__()
        # 设置标题 图标 大小 基础样式
        self.setWindowTitle("m3u8下载器")
        self.resize(800, 600)
        self.setMinimumSize(800, 600)

        self.setStyleSheet(BASE_BACKGROUND)

        # 主水平布局
        main_layout = QHBoxLayout()
        # 设置主布局属性
        main_layout.setContentsMargins(4, 4, 4, 4)

        # 左侧边栏
        self.aside = view
        main_layout.addWidget(self.aside)

        # 右侧容器（垂直布局）
        right_container = QWidget()
        right_layout = QVBoxLayout()
        right_container.setLayout(right_layout)

        # 主内容区
        self.main = view2
        right_layout.addWidget(self.main)

        # # 设置右侧容器的布局属性
        # right_layout.setContentsMargins(0, 0, 0, 0)
        # right_layout.setSpacing(0)

        # 将右侧容器添加到主布局
        main_layout.addWidget(right_container)

        self.setLayout(main_layout)

        self.store = AppSignalStore()
        # 初始化控制器并注入依赖
        # self.sider_bar_controller = SidebarController(
        #     view=self.aside,
        #     app_state=self.store
        # )
        # self.content_view_controller = ContentController(
        #     view=self.main,
        #     app_state=self.store
        # )


if __name__ == "__main__":
    app = QApplication([])

    signal_store = AppSignalStore()

    setting_view = SettingWindow()
    batch_view = BatchDownloadWindow()
    down_view = DownloadWindow()

    side_view = Sidebar()
    content_view = Content(down_view, batch_view, setting_view)

    down_ctr = DownloadWindowController(down_view, signal_store)
    content_ctr = ContentController(content_view, signal_store)
    side_ctr = SidebarController(side_view, signal_store)

    window = MainWindow(side_view, content_view)
    window.show()
    app.exec()
