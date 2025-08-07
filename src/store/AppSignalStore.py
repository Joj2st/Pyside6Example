# 全局信号管理
from PySide6.QtCore import Signal, QObject


class AppSignalStore(QObject):
    """
       全局状态管理类，用于管理应用状态和组件间通信
       """
    page_changed = Signal(int)  # 页面切换信号，传递页面索引

    def __init__(self):
        super().__init__()
        self._current_page = 0  # 默认显示第一个页面

    @property
    def current_page(self) -> int:
        return self._current_page

    @current_page.setter
    def current_page(self, value: int):
        if self._current_page != value:
            self._current_page = value
            self.page_changed.emit(value)