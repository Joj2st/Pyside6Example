from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QTextEdit, \
    QTableWidget, QListWidget

from src.style import WHITE_BACKGROUND


class BatchDownloadWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setStyleSheet(WHITE_BACKGROUND)
        # 1 水平布局  label 批量视频源  一个input 默认文本 请以空格分隔 例如: https://xxx.m3u8 https://xxx.m3u8
        # 2 label请选择文件  一个选择本地文件 读取框
        # 一个text 显示读取的文件 只读
        # 主布局
        main_layout = QVBoxLayout()

        # 1. 批量视频源输入部分
        url_layout = QHBoxLayout()
        url_label = QLabel("批量视频源:")
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("请以空格分隔，例如: https://xxx.m3u8 https://xxx.m3u8")
        url_layout.addWidget(url_label)
        url_layout.addWidget(self.url_input)

        # 2. 文件选择部分
        file_layout = QHBoxLayout()
        file_label = QLabel("请选择文件:")
        self.file_button = QPushButton("选择文件")
        # self.file_button.clicked.connect(self.select_file)
        file_layout.addWidget(file_label)
        file_layout.addWidget(self.file_button)

        # 3. 文件内容显示区域
        self.file_content = QTextEdit()
        self.file_content.setReadOnly(True)
        self.file_content.setPlaceholderText(
           """
           文件预览区域 文件格式 每一项请以空格分隔
           {
                "url": ""
                "Origin": "",
                "Referer": "",
            } 
        """
        )
        # . 下载任务列表部分
        self.download_list = QListWidget()

        # 将所有组件添加到主布局
        main_layout.addLayout(url_layout)
        main_layout.addLayout(file_layout)
        main_layout.addWidget(self.file_content)
        main_layout.addWidget(QLabel("下载进度"))
        main_layout.addWidget(self.download_list)


        self.setLayout(main_layout)