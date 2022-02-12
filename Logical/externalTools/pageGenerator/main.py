from constants import MAPPVIEW_PATH
from packageSystem.packageSystem import PackageSystem
from textSystem.textConfig import TextConfig
from textSystem.projectLanguages import ProjectLanguages
from xmlFile import XmlFile
from lxml import etree


def main():
    langFile = ProjectLanguages('Project.language')
    langFile.getLanguages()
    langFile.createXmlTree()
    langFile.saveFile()

    textConfiFile = TextConfig('..\\..\\..\\Physical\\Config1\\X20CP1586\\TextSystem\\TC.textconfig')
    textConfiFile.textConfigWatcher(printChanges=True)
    packageSystem = PackageSystem()
    packageSystem.packageWatcher()


if __name__ == '__main__':
    main()
