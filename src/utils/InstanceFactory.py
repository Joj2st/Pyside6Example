class InstanceFactory:

    @staticmethod
    def instance(self):
        self.appstore = appstore()

        self.down = downtview()
        self.batch = batchview()
        self.setting = settingview()

        self.downcontro = downcontroller(self.down, self.appstore)
        self.batchcontro = batchcontroller(self.batch, self.appstore)
        self.settingcontro = settingcontroller(self.setting, self.appstore)

        self.side = sideview()
        self.content = contentview(self.down, self.batch, self.setting)

        self.sidecontro = sidecontroller(self.side, self.appstore)
        self.contentcontro = contentcontroller(self.content, self.appstore)

        mainwin = mainwindow(self.side, self.content)

        return mainwin


if __name__ == '__main__':
    app = QApplication([])
    window = InstanceFactory.instance()
    window.show()
    app.exec()
