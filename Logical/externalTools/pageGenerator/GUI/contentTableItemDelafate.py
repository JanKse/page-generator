from PySide6.QtWidgets import QStyledItemDelegate, QComboBox, QLineEdit
from PySide6.QtGui import QFont
import PySide6.QtCore as QtCore

from constants import CONTENT_AREA_LIST_ROLE, CONTENT_AREA_TYPE, CONTENT_ROLE, CONTENT_TYPE, TYPE_ROLE


class ContentTableViewItemDelagate(QStyledItemDelegate):
    def __init__(self, parent=None):
        super(ContentTableViewItemDelagate, self).__init__(parent)

    def initStyleOption(self, option, index):
        option.font.setWeight(QFont.Bold)
        super(ContentTableViewItemDelagate, self).initStyleOption(option, index)

    def createEditor(self, parent, option, index):
        if not index.isValid():
            return False
        
        if index.data(TYPE_ROLE) == CONTENT_AREA_TYPE:
            contentCombox = QComboBox(parent)
            return contentCombox
        if index.data(TYPE_ROLE) == CONTENT_TYPE:
            self.content = index.data(CONTENT_ROLE)
            lineEdit = QLineEdit(parent)
            return lineEdit
        else:
            return QStyledItemDelegate.createEditor(self, parent, option, index)

    def setEditorData(self, editor, index):
        if index.data(TYPE_ROLE) == CONTENT_AREA_TYPE:
            editor.addItems(index.data(CONTENT_AREA_LIST_ROLE))
            editor.addItem('None')
        if index.data(TYPE_ROLE) == CONTENT_TYPE:
            editor.setText(self.content.id)
        else:
            QStyledItemDelegate.setEditorData(self, editor, index)

    def setModelData(self, editor, model, index):
        if index.data(TYPE_ROLE) == CONTENT_AREA_TYPE:
            model.setData(index, editor.currentText(), QtCore.Qt.DisplayRole)
        if index.data(TYPE_ROLE) == CONTENT_TYPE:
            self.content.id = editor.text()
            model.setData(index, self.content.id, QtCore.Qt.DisplayRole)
            model.setData(index, self.content, CONTENT_ROLE)
        else:
            QStyledItemDelegate.setModelData(self, editor, model, index)