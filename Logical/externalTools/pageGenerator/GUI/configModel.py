from PySide6.QtGui import QStandardItemModel, QStandardItem
import PySide6.QtCore as QtCore


class ConfigModel():
    allowPkgWatcher: bool
    allowTextConfigWatcher: bool
    projectConfigPath: str
    configFileName: str
    pages: QStandardItemModel

    def __init__(self):
        self.allowPkgWatcher = False
        self.allowTextConfigWatcher = False
        self.projectConfigPath = ''
        self.configFileName = ''
        self.pages = QStandardItemModel()
        self.pages.setItemPrototype(Item())
        self.pages.setHorizontalHeaderLabels('Pages')


class Item(QStandardItem):
    """Reimplemantion of QStandardItem class"""
    def __init__(self, parent=None):
        super(Item, self).__init__(parent)

    def clone(self) -> any:
        return Item()

    def setData(self, value: any, role: int = QtCore.Qt.DisplayRole) -> None:
        return super().setData(value, role)

    def data(self, role: int) -> any:
        return super().data(role)
