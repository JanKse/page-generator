from PySide6.QtWidgets import QLineEdit, QDialog, QFormLayout, QDialogButtonBox, QTableView, QHBoxLayout, QPushButton, QVBoxLayout, QLabel
from PySide6.QtGui import QStandardItemModel
import PySide6.QtCore as QtCore
from GUI.configModel import Item
from pageSystem.page import Page
from constants import CONTENT_AREA_TYPE, CONTENT_ROLE, CONTENT_TYPE, MAPPVIEW_PATH, PAGE_SUFFIX, TYPE_ROLE


class PageDialog(QDialog):

    def __init__(self, page: Page = None, parent=None,):
        super(PageDialog, self).__init__(parent)
        self.setWindowTitle("Page edit")
        self.setMinimumHeight(500)
        self.contentModel = QStandardItemModel()
        self.pageUI()
        if page is not None:
            self.page = page
            for contentAredId, content in page.contentDict.items():
                contentAreaItem = Item()
                contentAreaItem.setData(CONTENT_AREA_TYPE, TYPE_ROLE)
                contentAreaItem.setData(contentAredId)
                contentItem = Item()
                contentItem.setData(content.id)
                contentItem.setData(CONTENT_TYPE, TYPE_ROLE)
                contentItem.setData(content, CONTENT_ROLE)
                self.contentModel.appendRow([contentAreaItem, contentItem])

            self.contentTableView.setModel(self.contentModel)
            self.contentTableView.resizeColumnsToContents()

    @property
    def page(self):
        return Page(
            id=self.pageIdEdit.text(),
            visuId=self.visuIdEdit.text(),
            layoutId=self.layoutIdEdit.text(),
            filePath=self.filePathEdit.text())

    @page.setter
    def page(self, page: Page):
        self.pageIdEdit.setText(page.id)
        self.visuIdEdit.setText(page.visuId)
        self.layoutIdEdit.setText(page.layoutId)
        self.filePathEdit.setText(str(page.filePath))

    def pageUI(self):
        self.mainVLayout = QVBoxLayout()
        self.pageEditSection()
        self.contentEditSection()
        self.dialogButtons()
        self.setLayout(self.mainVLayout)

    def contentEditSection(self):
        self.contentTableView = QTableView()
        self.contentTableView.horizontalHeader().hide()
        self.contentTableView.verticalHeader().hide()
        self.contentTableView.setSizeAdjustPolicy(self.contentTableView.sizeAdjustPolicy().AdjustToContents)

        contentLabel = QLabel('Page contents')
        contentLabel.setStyleSheet("""
                            font-weight: bold;
                            margin: 10px 0px 5px 0px; """)

        self.contentButtonGroup = QHBoxLayout()
        newContentButton = QPushButton('New content')
        deleteContentButton = QPushButton('Delete content')
        newContentButton.setProperty('class', 'success')
        deleteContentButton.setProperty('class', 'danger')

        deleteContentButton.clicked.connect(self.deleteContent)
        self.contentButtonGroup.addWidget(newContentButton)
        self.contentButtonGroup.addWidget(deleteContentButton)

        self.mainVLayout.addWidget(contentLabel)
        self.mainVLayout.addWidget(self.contentTableView)
        self.mainVLayout.addLayout(self.contentButtonGroup)

    def deleteContent(self):
        print(self.contentModel.rowCount())

    def pageEditSection(self):
        self.formLayout = QFormLayout()
        self.pageIdEdit = QLineEdit()
        self.pageIdEdit.setPlaceholderText('Page id')
        self.pageIdEdit.setMinimumWidth(400)
        self.visuIdEdit = QLineEdit()
        self.visuIdEdit.setPlaceholderText('Visu id')
        self.visuIdEdit.setMinimumWidth(400)
        self.layoutIdEdit = QLineEdit()
        self.layoutIdEdit.setPlaceholderText('Layout id')
        self.layoutIdEdit.setMinimumWidth(400)
        self.filePathEdit = QLineEdit()
        self.filePathEdit.setPlaceholderText('File path')
        self.filePathEdit.setMinimumWidth(400)
        self.filePathEdit.setReadOnly(True)

        self.formLayout.addRow('<b>Page id :</b>', self.pageIdEdit)
        self.formLayout.addRow('<b>Visualization id :</b>', self.visuIdEdit)
        self.formLayout.addRow('<b>Page file path: </b>', self.filePathEdit)

        self.formLayout.addRow('<b>Layout id: </b>', self.layoutIdEdit)
        self.mainVLayout.addLayout(self.formLayout)

    def dialogButtons(self):

        QBtns = QDialogButtonBox.Save | QDialogButtonBox.Cancel
        self.buttonBox = QDialogButtonBox(QBtns)
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.rejected.connect(self.reject)
        self.pageIdEdit.textChanged.connect(self.pageIdChanged)
        self.visuIdEdit.textChanged.connect(self.visuIdChanged)

        self.mainVLayout.addWidget(self.buttonBox)

    def pageIdChanged(self, text):
        pageDir = MAPPVIEW_PATH + '\\' + self.visuIdEdit.text() + '\\pages\\' + text + '\\'
        pagePath = pageDir + text + PAGE_SUFFIX
        self.filePathEdit.setText(pagePath)

    def visuIdChanged(self, text):
        pageDir = MAPPVIEW_PATH + '\\' + text + '\\pages\\' + self.pageIdEdit.text() + '\\'
        pagePath = pageDir + self.pageIdEdit.text() + PAGE_SUFFIX
        self.filePathEdit.setText(pagePath)
