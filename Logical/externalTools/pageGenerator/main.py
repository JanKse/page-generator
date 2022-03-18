from constants import DEFAULT_TEXT_CONFIG_FILE
from packageSystem.packageSystem import PackageSystem
from pageSystem.pageSystem import PageManager
from textSystem.textConfig import TextConfig
from configFile.configFile import ConfigFile
import argparse
from PySide6.QtWidgets import QApplication
from GUI.mainWindow import MainWindow
from qt_material import apply_stylesheet


def main():
    argParser = argparse.ArgumentParser()
    argParser.add_argument("--gui", help="Show graphical interface", action=argparse.BooleanOptionalAction, type=bool)
    args = argParser.parse_args()

    if args.gui:
        app = QApplication([])
        apply_stylesheet(app, theme='dark_amber.xml')
        window = MainWindow()
        window.show()
        app.exec()
    else:
        configFile = ConfigFile('config\\config.xml')
        configFile.loadXmlFile()
        configFile.objectify()

        pageSystem = PageManager(configFile.pageList)
        pageSystem.createPages()
        # pageSystem.createContents()
        # pageSystem.createDataBindings()
        # pageSystem.createEventBindings()
        # pageSystem.createTmxFiles()

        #Maybe unnecessary
        #pageSystem.visFileWatcher(PROJECT_ROOT_PATH + '\\Physical\\Config1\\X20CP1586\\mappView\\visualization\\visualization.vis')

        textConfiFile = TextConfig(configFile.configPath + '\\TextSystem\\' + DEFAULT_TEXT_CONFIG_FILE)
        packageSystem = PackageSystem()

        if configFile.allowTextConfigWatcher:
            textConfiFile.textConfigWatcher(printChanges=True)
        if configFile.allowPackageWatcher:
            packageSystem.packageWatcher()


if __name__ == '__main__':
    main()
