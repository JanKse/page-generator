from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QCheckBox, QGroupBox, QFileDialog, QPushButton, QLineEdit, QHBoxLayout, QLabel, QListView
import PySide6.QtCore as QtCore
from GUI.configModel import ConfigModel, Item
from GUI.pageDialog import PageDialog
from GUI.pageListItemDelagate import PageListViewItemDelagate
from configFile.configFile import ConfigFile
from constants import PAGE_ROLE, PAGE_TYPE, TYPE_ROLE


class MainWindow(QMainWindow):
    configFile: ConfigFile
    model: ConfigModel

    def __init__(self) -> None:
        super(MainWindow, self).__init__()
        self.configFile = None
        self.model = ConfigModel()
        self.setWindowTitle('Mappview page genarator')
        self.initUi()
        widget = QWidget()
        widget.setLayout(self.mainVLayout)
        self.setCentralWidget(widget)

    def initUi(self):
        """Init ui of main window"""
        self.mainVLayout = QVBoxLayout()

        self.configFileName = QLabel('Configuration file name: ')
        self.configFileName.setStyleSheet("""
                            font-weight: bold;
                            margin: 10px 0px 5px 0px; """)

        self.scriptSettingsSection()
        self.pageListSection()
        self.pageButtonsSection()
        self.configButtonsSection()

        self.mainVLayout.addWidget(self.configFileName)
        self.mainVLayout.addWidget(self.settingsGroupBox)
        self.mainVLayout.addWidget(self.pageListView)
        self.mainVLayout.addLayout(self.pageButtonHLayout)
        self.mainVLayout.addLayout(self.buttonGroupHLayout)

    def scriptSettingsSection(self) -> None:
        """Script setting section of UI"""
        self.settingsVLayout = QVBoxLayout()
        self.settingsGroupBox = QGroupBox('Script settings')

        self.allowWatchersSection()
        self.confDirManagerSection()
        self.settingsGroupBox.setLayout(self.settingsVLayout)
        self.settingsVLayout.addLayout(self.confDirManagerVLayout)

    def allowWatchersSection(self) -> None:
        """CheckBox for script watchers"""
        self.allowPkgWatcherCheckBox = QCheckBox('Allow package watcher')
        self.allowTextConfifWatcherCheckBox = QCheckBox('Allow text config watcher')

        self.allowPkgWatcherCheckBox.toggled.connect(self.allowPkgWatcherCheckBoxToggled)
        self.allowTextConfifWatcherCheckBox.toggled.connect(self.allowTextConfigWatcherCheckBoxToggled)

        self.settingsVLayout.addWidget(self.allowPkgWatcherCheckBox)
        self.settingsVLayout.addWidget(self.allowTextConfifWatcherCheckBox)

    def confDirManagerSection(self):
        """Section for selecting AS project configuration directory"""
        self.confDirManagerVLayout = QVBoxLayout()
        self.confDirManagerHLayout = QHBoxLayout()
        confDirManagerLabel = QLabel('Choose project confifuration')
        confDirManagerLabel.setAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignBottom)
        confDirManagerLabel.setStyleSheet("""
                            font-weight: bold;
                            margin: 10px 0px 5px 0px; """)

        browseButton = QPushButton('Browse')
        browseButton.clicked.connect(self.configDirDialog)

        self.configDirOutput = QLineEdit('Project configuration')
        self.configDirOutput.setReadOnly(True)
        self.configDirOutput.setMinimumWidth(500)

        self.confDirManagerVLayout.addWidget(confDirManagerLabel)
        self.confDirManagerHLayout.addWidget(browseButton)
        self.confDirManagerHLayout.addWidget(self.configDirOutput)
        self.confDirManagerVLayout.addLayout(self.confDirManagerHLayout)

    def pageListSection(self):
        """Section for page list"""
        self.pageListView = QListView()
        self.pageListView.setItemDelegate(PageListViewItemDelagate(parent=self))

    def pageButtonsSection(self):
        """Section for creating/deleting page"""
        self.pageButtonHLayout = QHBoxLayout()
        self.pageButtonHLayout.setContentsMargins(0, 10, 0, 20)
        newPageButton = QPushButton('New page')
        deletePageButton = QPushButton('Delete page')

        newPageButton.clicked.connect(self.createPage)
        deletePageButton.clicked.connect(self.deletePage)

        newPageButton.setProperty('class', 'success')
        deletePageButton.setProperty('class', 'danger')
        self.pageButtonHLayout.addWidget(newPageButton)
        self.pageButtonHLayout.addWidget(deletePageButton)

    def configButtonsSection(self):
        """Section for export/import configuration file"""
        self.buttonGroupHLayout = QHBoxLayout()
        saveButton = QPushButton('Save config file')
        loadButton = QPushButton('Load config file')
        saveAsNewButton = QPushButton('Save as new file')

        saveButton.setProperty('class', 'success')
        saveAsNewButton.setProperty('class', 'success')

        loadButton.clicked.connect(self.loadConfigDialog)
        saveButton.clicked.connect(self.saveConfig)
        saveAsNewButton.clicked.connect(self.saveAsNewConfig)

        self.buttonGroupHLayout.addWidget(loadButton)
        self.buttonGroupHLayout.addWidget(saveButton)
        self.buttonGroupHLayout.addWidget(saveAsNewButton)

    def loadConfig(self, configFilePath: str):
        """Load configuration from file and set values to UI"""
        if configFilePath:
            # Load script settings/configuration from xml file
            self.configFile = ConfigFile(configFilePath)
            self.configFile.loadXmlFile()
            self.configFile.objectify()

            self.model.allowPkgWatcher = self.configFile.allowPackageWatcher
            self.model.allowTextConfigWatcher = self.configFile.allowTextConfigWatcher
            self.model.projectConfigPath = self.configFile.configPath
            self.model.configFileName = self.configFile.fileName
            self.allowPkgWatcherCheckBox.setChecked(self.model.allowPkgWatcher)
            self.allowTextConfifWatcherCheckBox.setChecked(self.model.allowTextConfigWatcher)
            self.configDirOutput.setText(self.model.projectConfigPath)
            self.configFileName.setText('Configuration file name: ' + self.model.configFileName)
            # Reset model
            self.model.pages.clear()
            for page in self.configFile.pageList:
                pageItem = Item()
                pageItem.setData(page, PAGE_ROLE)
                pageItem.setData(PAGE_TYPE, TYPE_ROLE)
                pageItem.setData(page.id)
                self.model.pages.appendRow(pageItem)
            self.pageListView.setModel(self.model.pages)

    def deletePage(self):
        """Action for deleting page"""
        selectedPage = self.pageListView.currentIndex()
        self.model.pages.removeRow(selectedPage.row())
        self.model.pages.layoutChanged.emit()
        self.pageListView.clearSelection()

    def createPage(self):
        """Action for creating page"""
        self.newPageDialog = PageDialog(parent=self)
        self.newPageDialog.exec()
        if self.newPageDialog.result() == self.newPageDialog.Rejected:
            return

        pageItem = Item()
        pageItem.setData(self.newPageDialog.page, PAGE_ROLE)
        pageItem.setData(self.newPageDialog.page.id)
        self.model.pages.appendRow(pageItem)
        self.model.pages.layoutChanged.emit()
        self.pageListView.setModel(self.model.pages)

    def loadConfigDialog(self):
        """Load config dialog"""
        configFile, _ = QFileDialog.getOpenFileName(self, 'Choose configuration file', 'config', 'XML files (*.xml)')
        self.loadConfig(configFile)

    def configDirDialog(self):
        """AS project configuration dialog"""
        configDir = QFileDialog.getExistingDirectory(self, 'Choose your project confifuration', '..\\..\\..\\Physical')
        self.model.projectConfigPath = configDir
        self.configDirOutput.setText(self.model.projectConfigPath)

    def saveConfig(self):
        """Action for save configuration"""
        self.configFile.allowPackageWatcher = self.model.allowPkgWatcher
        self.configFile.allowTextConfigWatcher = self.model.allowTextConfigWatcher
        self.configFile.configPath = self.model.projectConfigPath
        self.configFile.pageList = [self.model.pages.item(i).data(PAGE_ROLE) for i in range(self.model.pages.rowCount())]
        self.configFile.createXmlTree()
        # print(self.configFile.xmlTree)
        self.configFile.saveFile()
        self.loadConfig(self.configFile.filePath)

    def saveAsNewConfig(self):
        """Action for saving configuration as new file"""
        configFile, _ = QFileDialog.getSaveFileName(self, 'Create new configuration file', 'config', 'XML files (*.xml)')
        if configFile:
            self.configFile = ConfigFile(configFile)
            self.configFile.allowPackageWatcher = self.model.allowPkgWatcher
            self.configFile.allowTextConfigWatcher = self.model.allowTextConfigWatcher
            self.configFile.configPath = self.model.projectConfigPath
            self.configFile.pageList = [self.model.pages.item(i).data(PAGE_ROLE) for i in range(self.model.pages.rowCount())]
            self.configFile.createXmlTree()
            self.configFile.saveFile()
            self.loadConfig(self.configFile.filePath)

    def allowPkgWatcherCheckBoxToggled(self):
        """Allow package watcher action"""
        self.model.allowPkgWatcher = self.allowPkgWatcherCheckBox.isChecked()

    def allowTextConfigWatcherCheckBoxToggled(self):
        """Allow text configuration action"""
        self.model.allowTextConfigWatcher = self.allowTextConfifWatcherCheckBox.isChecked()
