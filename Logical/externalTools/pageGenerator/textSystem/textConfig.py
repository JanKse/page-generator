from glob import glob
from lxml.builder import E
from lxml import etree
from constants import AS_ELEMENT, MAPPVIEW_PATH
from xmlFile import XmlFile
from textSystem.projectLanguages import ProjectLanguages


class TextConfig(XmlFile):
    tmxPaths: list[str]
    defaultLanguage: str
    fallbackLanguage: str
    targetLanguages: list[str]

    def __init__(self, fileName: str, filePath: str) -> None:
        super().__init__(fileName, filePath)
        self.defaultLanguage = ''
        self.fallbackLanguage = ''
        self.targetLanguages = []
        self.tmxPaths = []

    def getLangConfig(self):
        # [ ] TODO  Refactor to load from file
        projectLanguagesFile = ProjectLanguages('Test', '')
        projectLanguagesFile.getLanguages()
        self.defaultLanguage = projectLanguagesFile.projectLanguages[0].id
        self.fallbackLanguage = projectLanguagesFile.projectLanguages[1].id
        for language in projectLanguagesFile.projectLanguages:
            self.targetLanguages.append(language.id)

    def updateTmxPaths(self) -> None:

        # Load .textconfig xml tree from file
        self.loadXmlFile()
        xmlTree = self.xmlTree.getroot()

        # Clear old .tmx paths
        self.tmxPaths.clear()
        targetFilesE = xmlTree[0][2]
        targetFileProperties = targetFilesE.findall('Property')
        for targetFileProperty in targetFileProperties:
            targetFilesE.remove(targetFileProperty)

        # Load new .tmx paths
        self.getTmxPaths(MAPPVIEW_PATH)
        i = 1
        for tmxPath in self.tmxPaths:
            targetFilesE.append(etree.Element('Property', ID='TargetFile[' + str(i) + ']', Value=tmxPath))
            i = i + 1

        # Set xml tree with new .tmx paths
        self.xmlTree = etree.ElementTree(xmlTree)

    def getTmxPaths(self, dirPath: str, tmxFormat: bool = True) -> None:

        # [ ] TODO  Refactor to path library 
        tmxPaths = glob(dirPath + '*.tmx', recursive=True)
        if tmxFormat:
            tmxPaths = [file.replace('..\\', '') for file in tmxPaths]
            tmxPaths = [file.replace('\\', '.') for file in tmxPaths]
        self.tmxPaths = tmxPaths

    def createXmlTree(self) -> None:
        # Create configuration tree of file
        xmlTree = (
            E.Configuration(
                E.Element(
                    E.Group(ID='Languages'),
                    E.Group(ID='TargetLanguages'),
                    E.Group(ID='TargetFiles'),
                    ID='TextConfig', Type='TextConfig')))
        xmlTree.addprevious(AS_ELEMENT)

        languagesE = xmlTree[0][0]
        targetLanguagesE = xmlTree[0][1]
        targetFilesE = xmlTree[0][2]

        # Add langauge properties to main configuration tree
        self.getLangConfig()
        languagesE.append(etree.Element('Property', ID="UserDefaultLanguage", value=self.defaultLanguage))
        languagesE.append(etree.Element('Property', ID="UserFallbackLanguage", value=self.fallbackLanguage))
        i = 1
        for targetLanguage in self.targetLanguages:
            targetLanguagesE.append(etree.Element('Property', ID='TargetLanguage[' + str(i) + ']', Value=targetLanguage))
            i = i + 1

        # Add .tmx files to main configuration tree
        self.getTmxPaths(MAPPVIEW_PATH)
        i = 1
        for tmxPath in self.tmxPaths:
            targetFilesE.append(etree.Element('Property', ID='TargetFile[' + str(i) + ']', Value=tmxPath))
            i = i + 1

        self.xmlTree = etree.ElementTree(xmlTree)
