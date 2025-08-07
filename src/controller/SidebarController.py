from PySide6.QtCore import QObject

from src.store import AppSignalStore
from src.views.layout import Sidebar


class SidebarController(QObject):

    def __init__(self, view: Sidebar, app_state: AppSignalStore):
        super().__init__()
        self.view = view
        self.app_state = app_state  # 接收全局状态实例

        # 连接按钮事件
        self.view.down_btn.clicked.connect(self.switch_to_single)
        self.view.batch_down_btn.clicked.connect(self.switch_to_batch)
        self.view.setting_btn.clicked.connect(self.switch_to_setting)

    def switch_to_single(self):
        self.app_state.current_page = 0  # 切换到单下载页面

    def switch_to_batch(self):
        self.app_state.current_page = 1  # 切换到批量下载页面

    def switch_to_setting(self):
        self.app_state.current_page = 2  # 切换到设置页面
