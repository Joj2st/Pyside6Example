from PySide6.QtCore import QObject
from PySide6.QtWidgets import QTableWidgetItem

from src.store.AppSignalStore import AppSignalStore
from src.views.window import DownloadWindow


class DownloadWindowController(QObject):

    def __init__(self, view: DownloadWindow, app_state: AppSignalStore):
        super().__init__()
        self.view = view
        self.app_state = app_state  # 接收全局状态实例

        self.default_headers()

    def default_headers(self):
        """添加默认的请求头"""
        default_headers = {
            "Origin": "",
            "Referer": "",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }
        row_height = 30  # 每行高
        self.view.headers_table.setRowCount(len(default_headers))
        self.view.headers_table.setRowCount(len(default_headers))

        for i, (header, value) in enumerate(default_headers.items()):
            self.view.headers_table.setItem(i, 0, QTableWidgetItem(header))
            self.view.headers_table.setItem(i, 1, QTableWidgetItem(value))
            # 可选：设置固定高度（包含表头）
        header_height = self.view.headers_table.horizontalHeader().height()
        self.view.headers_table.setFixedHeight(len(default_headers) * row_height + header_height + 2)
