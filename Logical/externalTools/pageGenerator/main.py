from constants import DEFAULT_TEXT_CONFIG_FILE
from packageManager.packageManager import PackageManager
from pageManager.pageManager import PageManager
from textManager.textConfig import TextConfig
from pathlib import Path
import os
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
        filePath = Path(__file__)
        os.chdir(filePath.parent)
        configFile = ConfigFile('config\\config.xml')
        configFile.loadXmlFile()
        configFile.objectify()

        pageManager = PageManager(configFile.pageList)
        pageManager.createPages()

        pageManager.visFileWatcher(configFile.configPath)

        textConfiFile = TextConfig(configFile.configPath + '\\textSystem\\' + DEFAULT_TEXT_CONFIG_FILE)
        packageManager = PackageManager()

        if configFile.allowTextConfigWatcher:
            textConfiFile.textConfigWatcher(printChanges=True)
        if configFile.allowPackageWatcher:
             packageManager.packageWatcher()


if __name__ == '__main__':
    main()
