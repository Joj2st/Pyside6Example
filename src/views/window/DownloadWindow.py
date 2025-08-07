from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QLineEdit, QTableWidget, QListWidget, QHBoxLayout, \
    QPushButton

from src.style import WHITE_BACKGROUND


class DownloadWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setStyleSheet(WHITE_BACKGROUND)

        # 一个label名字视频源 + 一个搜索框
        # label 请求头  + 一个表格组件  可以自定义Origin: # Referer:
        # 一个可滚动区域 list组件显示 下载的任务进度

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 10, 0, 10)
        # 1. 视频源搜索部分
        source_layout = QHBoxLayout()
        source_label = QLabel("视频源:")
        self.source_input = QLineEdit()
        self.source_input.setPlaceholderText("输入视频URL或搜索关键词...")
        source_layout.addWidget(source_label)
        source_layout.addWidget(self.source_input)

        # 2. 请求头表格部分
        hh_layout = QHBoxLayout()
        headers_label = QLabel("请求头:")
        # self.add_header = QPushButton("添加请求头")
        # self.delete_header = QPushButton("删除请求头")
        hh_layout.addWidget(headers_label)
        hh_layout.setSpacing(20)
        hh_layout.addStretch()
        # hh_layout.addWidget(self.add_header)
        # hh_layout.addWidget(self.delete_header)


        self.headers_table = QTableWidget()

        self.headers_table.setColumnCount(2)
        self.headers_table.setRowCount(3)
        self.headers_table.setHorizontalHeaderLabels(["Header", "Value"])
        self.headers_table.horizontalHeader().setStretchLastSection(True)
        self.headers_table.verticalHeader().setVisible(False) # 隐藏行号列（垂直表头）
        self.headers_table.setEditTriggers(QTableWidget.AllEditTriggers)  # 允许编辑
        self.headers_table.setSizeAdjustPolicy(QTableWidget.AdjustToContents) # 自动调整高度

        # 3. 下载任务列表部分
        self.download_list = QListWidget()

        # 4 控制按钮
        h_layout = QHBoxLayout()
        self.start_btn = QPushButton("开始")
        self.stop_btn = QPushButton("停止")
        h_layout.addStretch()
        h_layout.setSpacing(20)
        h_layout.addWidget(self.start_btn)
        h_layout.addWidget(self.stop_btn)

        # 将所有组件添加到主布局
        main_layout.addLayout(source_layout)
        main_layout.addLayout(hh_layout)
        main_layout.addWidget(self.headers_table)
        main_layout.addWidget(QLabel("下载任务:"))
        main_layout.addWidget(self.download_list)
        main_layout.addLayout(h_layout)


        self.setLayout(main_layout)
