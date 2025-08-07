from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton

from src.style import WHITE_BACKGROUND


class SettingWindow(QWidget):

    def __init__(self):
        super().__init__()
        # 主布局
        main_layout = QVBoxLayout()
        # 1. 存储位置设置
        storage_layout = QHBoxLayout()
        storage_label = QLabel("存储位置:")
        self.storage_path = QLineEdit()
        self.storage_path.setReadOnly(True)  # 设置为只读，只能通过按钮选择
        storage_button = QPushButton("选择文件夹")
        # storage_button.clicked.connect(self.select_storage_path)
        storage_layout.addWidget(storage_label)
        storage_layout.addWidget(self.storage_path)
        storage_layout.addWidget(storage_button)

        # 2. HTTP代理设置
        http_proxy_layout = QHBoxLayout()
        http_proxy_label = QLabel("HTTP代理:")
        self.http_proxy_input = QLineEdit()
        self.http_proxy_input.setPlaceholderText("例如: http://proxy.example.com:8080")
        http_proxy_layout.addWidget(http_proxy_label)
        http_proxy_layout.addWidget(self.http_proxy_input)

        # 3. HTTPS代理设置
        socks_proxy_layout = QHBoxLayout()
        socks_proxy_label = QLabel("Socks代理:")
        self.socks_proxy_input = QLineEdit()
        self.socks_proxy_input.setPlaceholderText("例如: https://proxy.example.com:8080")
        socks_proxy_layout.addWidget(socks_proxy_label)
        socks_proxy_layout.addWidget(self.socks_proxy_input)

        # 保存按钮
        save_button = QPushButton("保存设置")
        # save_button.clicked.connect(self.save_settings)

        # 将所有组件添加到主布局
        main_layout.addLayout(storage_layout)
        main_layout.addLayout(http_proxy_layout)
        main_layout.addLayout(socks_proxy_layout)
        main_layout.addWidget(save_button, alignment=Qt.AlignCenter)

        self.setLayout(main_layout)

