from PySide6.QtWidgets import QStyledItemDelegate
from GUI.pageDialog import PageDialog
from PySide6.QtGui import QFont
from constants import PAGE_ROLE, PAGE_TYPE, TYPE_ROLE
import PySide6.QtCore as QtCore


class PageListViewItemDelagate(QStyledItemDelegate):
    def __init__(self, parent=None) -> None:
        super(PageListViewItemDelagate, self).__init__(parent)

    def initStyleOption(self, option, index) -> None:
        option.font.setWeight(QFont.Bold)
        super(PageListViewItemDelagate, self).initStyleOption(option, index)

    def createEditor(self, parent, option, index) -> PageDialog:
        """Create editor for list of pages"""
        if not index.isValid():
            return False
        page = index.data(PAGE_ROLE)
        pageDialog = PageDialog(page)
        return pageDialog

    def setEditorData(self, editor, index) -> None:
        """Set editor data"""
        if index.data(TYPE_ROLE) == PAGE_TYPE:
            editor.page = index.data(PAGE_ROLE)

    def setModelData(self, editor, model, index) -> None:
        """Set data after editing"""
        if index.data(TYPE_ROLE) == PAGE_TYPE:
            if editor.result() == editor.Rejected:
                return
            model.setData(index, editor.page, PAGE_ROLE)
            model.setData(index, editor.page.id, QtCore.Qt.DisplayRole)
