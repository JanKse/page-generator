from PySide6.QtWidgets import QLineEdit, QDialog, QFormLayout, QDialogButtonBox, QTableView, QHBoxLayout, QPushButton, QVBoxLayout, QLabel, QComboBox
from PySide6.QtGui import QStandardItemModel
import PySide6.QtCore as QtCore
from GUI.configModel import Item
from GUI.contentTableItemDelafate import ContentTableViewItemDelagate
from pageManager.content import Content
from pageManager.page import Page
from constants import CONTENT_AREA_LIST_ROLE, CONTENT_AREA_TYPE, CONTENT_ROLE, CONTENT_SUFFIX, CONTENT_TYPE, MAPPVIEW_PATH, PAGE_SUFFIX, TYPE_ROLE
from pageManager.pageManager import PageManager


class PageDialog(QDialog):
    def __init__(self, page: Page = None, parent=None) -> None:
        super(PageDialog, self).__init__(parent)
        self.setWindowTitle("Page edit")
        self.setMinimumHeight(500)
        self.contentModel = QStandardItemModel()
        self.page = page
        self.pageUI()
        if self.page is not None:
            self.pageIdEdit.setText(page.id)
            self.visuIdCombox.setCurrentText(page.visuId)
            self.layoutIdCombox.setCurrentText(page.layoutId)
            self.filePathEdit.setText(str(page.filePath))
            for contentAredId, content in self.page.contentDict.items():
                contentAreaItem = Item()
                contentAreaItem.setData(CONTENT_AREA_TYPE, TYPE_ROLE)
                contentAreaItem.setData(contentAredId)
                contentAreaItem.setData([area.id for area in self.page.layout.areaList], CONTENT_AREA_LIST_ROLE)
                contentItem = Item()
                contentItem.setData(content.id)
                contentItem.setData(CONTENT_TYPE, TYPE_ROLE)
                contentItem.setData(content, CONTENT_ROLE)
                self.contentModel.appendRow([contentAreaItem, contentItem])
        else:
            self.page = Page(
                filePath=self.filePathEdit.text(),
                visuId=self.visuIdCombox.currentText(),
                layoutId=self.layoutIdCombox.currentText(),
                id=self.pageIdEdit.text())
            self.page.layout = self.page.getLayoutById()

        self.contentTableView.setModel(self.contentModel)
        self.contentTableView.resizeColumnsToContents()

    def pageUI(self) -> None:
        """Init user interface of dialog for editing/creating pages"""
        self.mainVLayout = QVBoxLayout()
        self.pageEditSection()
        self.contentEditSection()
        self.dialogButtonsSection()
        self.setLayout(self.mainVLayout)

    def contentEditSection(self) -> None:
        """Part of UI for content editing"""
        self.contentTableView = QTableView()
        self.contentTableView.horizontalHeader().hide()
        self.contentTableView.verticalHeader().hide()
        self.contentTableView.verticalHeader().sectionResizeMode(self.contentTableView.verticalHeader().Fixed)
        self.contentTableView.verticalHeader().setDefaultSectionSize(40)
        self.contentTableView.setSizeAdjustPolicy(self.contentTableView.sizeAdjustPolicy().AdjustToContents)
        self.contentTableView.horizontalHeader().setSectionResizeMode(self.contentTableView.horizontalHeader().Stretch)
        self.contentTableView.setItemDelegate(ContentTableViewItemDelagate(self))
        self.contentTableView.setSelectionBehavior(self.contentTableView.SelectRows)

        contentLabel = QLabel('Page contents')
        contentLabel.setStyleSheet("""
                            font-weight: bold;
                            margin: 10px 0px 5px 0px; """)

        self.contentButtonGroup = QHBoxLayout()
        newContentButton = QPushButton('New content')
        deleteContentButton = QPushButton('Delete content')
        newContentButton.setProperty('class', 'success')
        deleteContentButton.setProperty('class', 'danger')

        newContentButton.clicked.connect(self.createContent)
        deleteContentButton.clicked.connect(self.deleteContent)
        self.contentButtonGroup.addWidget(newContentButton)
        self.contentButtonGroup.addWidget(deleteContentButton)

        self.mainVLayout.addWidget(contentLabel)
        self.mainVLayout.addWidget(self.contentTableView)
        self.mainVLayout.addLayout(self.contentButtonGroup)

    def deleteContent(self) -> None:
        """Delete content action"""
        selectedRow = self.contentTableView.selectionModel().currentIndex().row()
        self.contentModel.removeRow(selectedRow)
        self.contentModel.layoutChanged.emit()
        self.contentTableView.clearSelection()

    def createContent(self) -> None:
        """Create content action"""
        contentAreaItem = Item()
        contentAreaItem.setData('None')
        contentAreaItem.setData(CONTENT_AREA_TYPE, TYPE_ROLE)
        contentAreaItem.setData([area.id for area in self.page.layout.areaList], CONTENT_AREA_LIST_ROLE)
        contentItem = Item()
        contentItem.setData('BlankContent')
        contentItem.setData(Content(str(self.page.dirName) + '\\' + contentItem.data(QtCore.Qt.DisplayRole) + CONTENT_SUFFIX), CONTENT_ROLE)
        contentItem.setData(CONTENT_TYPE, TYPE_ROLE)
        self.contentModel.appendRow([contentAreaItem, contentItem])
        self.contentModel.layoutChanged.emit()

    def pageEditSection(self) -> None:
        """Part of UI for editing page details"""
        self.formLayout = QFormLayout()
        self.pageIdEdit = QLineEdit()
        self.pageIdEdit.setPlaceholderText('Page id')
        self.pageIdEdit.setMinimumWidth(400)
        self.pageIdEdit.textChanged.connect(self.pageIdChanged)

        self.visuIdCombox = QComboBox()
        self.visuIdCombox.addItems(PageManager.getProjectVis())
        self.visuIdCombox.setMinimumWidth(400)
        self.visuIdCombox.currentTextChanged.connect(self.visuIdChanged)

        self.layoutIdCombox = QComboBox()
        self.layoutIdCombox.addItems(PageManager.getProjectLayouts())
        self.layoutIdCombox.setMinimumWidth(400)
        self.layoutIdCombox.currentTextChanged.connect(self.layoutIdChanged)

        self.filePathEdit = QLineEdit()
        self.filePathEdit.setPlaceholderText('File path')
        self.filePathEdit.setMinimumWidth(400)
        self.filePathEdit.setReadOnly(True)

        self.formLayout.addRow('<b>Page id :</b>', self.pageIdEdit)
        self.formLayout.addRow('<b>Visualization id :</b>', self.visuIdCombox)
        self.formLayout.addRow('<b>Page file path: </b>', self.filePathEdit)
        self.formLayout.addRow('<b>Layout id: </b>', self.layoutIdCombox)
        self.mainVLayout.addLayout(self.formLayout)

    def dialogButtonsSection(self) -> None:
        """Dialog buttuns for save or cancel changes"""
        QBtns = QDialogButtonBox.Save | QDialogButtonBox.Cancel
        self.buttonBox = QDialogButtonBox(QBtns)
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.rejected.connect(self.reject)
        self.mainVLayout.addWidget(self.buttonBox)

    def accept(self) -> None:
        """Save changes action"""
        if self.page is not None:
            self.page.id = self.pageIdEdit.text()
            self.page.visuId = self.visuIdCombox.currentText()
            self.page.layoutId = self.layoutIdCombox.currentText()
            self.page.filePath = self.filePathEdit.text()
        # Update contents after saving
        newContentDict = {}
        for iRow in range(self.contentModel.rowCount()):
            contentArea = self.contentModel.item(iRow, 0).data(QtCore.Qt.DisplayRole)
            content = self.contentModel.item(iRow, 1).data(CONTENT_ROLE)
            newContentDict[contentArea] = content
        self.page.contentDict = newContentDict
        super().accept()

    def pageIdChanged(self, text) -> None:
        """Update page id part of page path"""
        pageDir = MAPPVIEW_PATH + '\\' + self.visuIdCombox.currentText() + '\\pages\\' + text + '\\'
        pagePath = pageDir + text + PAGE_SUFFIX
        self.filePathEdit.setText(pagePath)

    def visuIdChanged(self, text) -> None:
        """Update vusi id part of page path"""
        pageDir = MAPPVIEW_PATH + '\\' + text + '\\pages\\' + self.pageIdEdit.text() + '\\'
        pagePath = pageDir + self.pageIdEdit.text() + PAGE_SUFFIX
        self.filePathEdit.setText(pagePath)

    def layoutIdChanged(self, text) -> None:
        """Reload content after layout changed"""
        self.contentModel.clear()
        self.page.layoutId = text
        self.page.layout = self.page.getLayoutById()
        if text != self.layoutIdCombox.currentText():
            self.page.contentDict.clear()
