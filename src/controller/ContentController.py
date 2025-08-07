from PySide6.QtCore import QObject

from src.store import AppSignalStore
from src.views.layout import Content


class ContentController(QObject):

    def __init__(self, view: Content, app_state:AppSignalStore):
        super().__init__()
        self.view = view
        self.app_state = app_state  # 接收全局状态实例

        # 监听状态变化
        self.app_state.page_changed.connect(self.handle_page_change)

    def handle_page_change(self, index: int):
        """响应页面切换事件"""
        self.view.stack.setCurrentIndex(index)
