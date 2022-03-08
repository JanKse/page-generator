from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QCheckBox, QGroupBox, QFileDialog, QPushButton, QLineEdit, QHBoxLayout, QLabel
from PySide6.QtGui import QStandardItem
import PySide6.QtCore as QtCore
from lxml import etree
from GUI.configModel import ConfigModel
from configFile.configFile import ConfigFile


class MainWindow(QMainWindow):
    configFile: ConfigFile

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

        self.mainVLayout = QVBoxLayout()
        self.settingsVLayout = QVBoxLayout()
        self.buttonGroupHLayout = QHBoxLayout()
        self.confDirManagerVLayout = QVBoxLayout()
        self.confDirManagerHLayout = QHBoxLayout()

        self.configFileName = QLabel('Configuration file name: ')

        self.configFileName.setStyleSheet("""
                            font-weight: bold;
                            margin: 10px 0px 5px 0px; """)

        settingsGroupBox = QGroupBox('Script settings')
        self.allowWatchers()
        self.confDirManager()
        self.buttonGroup()
        self.confDirManagerVLayout.addLayout(self.confDirManagerHLayout)
        self.settingsVLayout.addLayout(self.confDirManagerVLayout)
        settingsGroupBox.setLayout(self.settingsVLayout)
        self.mainVLayout.addWidget(self.configFileName)
        self.mainVLayout.addWidget(settingsGroupBox)
        self.mainVLayout.addLayout(self.buttonGroupHLayout)

    def allowWatchers(self) -> None:
        self.allowPkgWatcherCheckBox = QCheckBox('Allow package watcher')
        self.allowTextConfifWatcherCheckBox = QCheckBox('Allow text config watcher')

        self.allowPkgWatcherCheckBox.toggled.connect(self.allowPkgWatcherCheckBoxToggled)
        self.allowTextConfifWatcherCheckBox.toggled.connect(self.allowTextConfigWatcherCheckBoxToggled)

        self.settingsVLayout.addWidget(self.allowPkgWatcherCheckBox)
        self.settingsVLayout.addWidget(self.allowTextConfifWatcherCheckBox)

    def allowPkgWatcherCheckBoxToggled(self):
        self.model.allowPkgWatcher = self.allowPkgWatcherCheckBox.isChecked()

    def allowTextConfigWatcherCheckBoxToggled(self):
        self.model.allowTextConfifWatcher = self.allowTextConfifWatcherCheckBox.isChecked()

    def confDirManager(self):
        confDirManagerLabel = QLabel('Choose project confifuration')
        confDirManagerLabel.setAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignBottom)
        confDirManagerLabel.setStyleSheet("""
                            font-weight: bold;
                            margin: 10px 0px 5px 0px; """)

        browseButton = QPushButton('Browse')
        browseButton.clicked.connect(self.openDirDialog)

        self.configDirOutput = QLineEdit('Project configuration')
        self.configDirOutput.setReadOnly(True)
        self.configDirOutput.setMinimumWidth(500)

        self.confDirManagerVLayout.addWidget(confDirManagerLabel)
        self.confDirManagerHLayout.addWidget(browseButton)
        self.confDirManagerHLayout.addWidget(self.configDirOutput)

    def buttonGroup(self):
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

    def __loadConfig(self, configFilePath: str):
        if configFilePath:
            # Load script settings/configuration from xml file
            configFile = ConfigFile(configFilePath)
            configFile.loadXmlFile()
            configFile.objectify()

            self.model.allowPkgWatcher = configFile.allowPackageWatcher
            self.model.allowTextConfifWatcher = configFile.allowTextConfigWatcher
            self.model.projectConfigPath = configFile.configPath

            for page in configFile.pageList:
                pageItem = QStandardItem(page.fileName)
                for contentAreaId in page.contentDict:
                    contentItem = QStandardItem(page.contentDict[contentAreaId].id)
                    contentItem.appendRow(QStandardItem(page.contentDict[contentAreaId].dataBinding.id))
                    contentItem.appendRow(QStandardItem(page.contentDict[contentAreaId].eventBinding.id))
                    contentItem.appendRow(QStandardItem(page.contentDict[contentAreaId].tmxFile.fileName))
                    pageItem.appendRow(contentItem)
                self.model.pages.appendRow(pageItem)

    def loadConfigDialog(self):
        configFile, _ = QFileDialog.getOpenFileName(self, 'Choose configuration file', 'config', 'XML files (*.xml)')
        self.__loadConfig(configFile)

    def openDirDialog(self):
        self.configDir = QFileDialog.getExistingDirectory(self, 'Choose your project confifuration', '..\\..\\..\\Physical')
        self.configDirOutput.setText(self.configDir)
    
    def saveConfig(self):
        self.configFile.updateConfig()
        self.configFile.saveFile()
    
    def saveAsNewConfig(self):
        configFile, _ = QFileDialog.getSaveFileName(self, 'Create new configuration file', 'config', 'XML files (*.xml)')
        self.configFile = ConfigFile(configFile)
        self.configFile.allowPackageWatcher = self.allowPkgWatcherCheckBox.isChecked()
        self.configFile.allowTextConfigWatcher = self.allowTextConfifWatcherCheckBox.isChecked()
        self.configFile.configPath = self.configDir

        self.configFile.createXmlTree()
        self.configFile.saveFile()
        self.__loadConfig(self.configFile.filePath)
        print(self.configFile.fileName)
       

       
