from PySide6.QtWidgets import QStyledItemDelegate
from GUI.pageDialog import PageDialog
from PySide6.QtGui import QFont
from constants import PAGE_ROLE, PAGE_TYPE, TYPE_ROLE
import PySide6.QtCore as QtCore


class PageListViewItemDelagate(QStyledItemDelegate):

    def __init__(self, parent=None):
        super(PageListViewItemDelagate, self).__init__(parent)

    def initStyleOption(self, option, index):
        option.font.setWeight(QFont.Bold)
        super(PageListViewItemDelagate, self).initStyleOption(option, index)

    # def paint(self, painter, option, index):
    #     if index.data(TYPE_ROLE) == CONTENT_AREA_ROLE:
    #         self.parent().openPersistentEditor(index)
    #     QStyledItemDelegate.paint(self, painter, option, index)

    def createEditor(self, parent, option, index):
        if not index.isValid():
            return False

        page = index.data(PAGE_ROLE)
        self.pageDialog = PageDialog(page)
        return self.pageDialog

    def setEditorData(self, editor, index):
        if index.data(TYPE_ROLE) == PAGE_TYPE:
            editor.page = index.data(PAGE_ROLE)

    def setModelData(self, editor, model, index):
        if index.data(TYPE_ROLE) == PAGE_TYPE:
            if editor.result() == editor.Rejected:
                return
            model.setData(index, editor.page, PAGE_ROLE)
            model.setData(index, editor.page.id, QtCore.Qt.DisplayRole)