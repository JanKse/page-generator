from glob import glob
from pathlib import Path
from lxml.builder import E
from lxml import etree
from constants import AS_ELEMENT, LANGUAGES
from textSystem.projectLanguages import ProjectLanguages


class TextConfig():

    fileName: str
    filePath: str
    tmxPaths: list[str]
    defaultLanguage: str
    fallbackLanguage: str
    targetLanguages: list[str]
    xmlTree: any

    def __init__(self, fileName: str, filePath: str) -> None:
        self.fileName = fileName + '.textconfig'
        self.filePath = filePath
        self.defaultLanguage = ''
        self.fallbackLanguage = ''
        self.targetLanguages = []
        self.tmxPaths = self.getTmxPaths('..\\mappView\\**\\')
        self.xmlTree = None

    def getLangConfig(self):
        projectLanguagesFile = ProjectLanguages('Test', '')
        projectLanguagesFile.getLanguages()
        self.defaultLanguage = projectLanguagesFile.projectLanguages[0].id
        self.fallbackLanguage = projectLanguagesFile.projectLanguages[1].id
        for language in projectLanguagesFile.projectLanguages:
            self.targetLanguages.append(language.id)

    def fileExists(self) -> bool:
        file = Path(self.filePath + self.fileName)
        return file.exists()

    def saveFile(self) -> None:
        with open(self.filePath + self.fileName, 'wb') as file:
            self.xmlTree.write(file, encoding="utf-8", xml_declaration=True, pretty_print=True)

    def updateFile(self) -> None:
        if self.fileExists() is False:
            return

        # Load .textconfig xml tree from file
        parser = etree.XMLParser(remove_blank_text=True)
        xmlTree = etree.parse(self.filePath + self.fileName, parser).getroot()

        # Clear old .tmx paths
        self.tmxPaths.clear()
        targetFilesE = xmlTree[0][2]
        targetFileProperties = targetFilesE.findall('Property')
        for targetFileProperty in targetFileProperties:
            targetFilesE.remove(targetFileProperty)

        # Load new .tmx paths
        self.tmxPaths = self.getTmxPaths('..\\mappView\\**\\')
        i = 1
        for tmxPath in self.tmxPaths:
            targetFilesE.append(etree.Element('Property', ID='TargetFile[' + str(i) + ']', Value=tmxPath))
            i = i + 1

        # Save new .textconfig xml tree in to file
        self.xmlTree = etree.ElementTree(xmlTree)
        self.saveFile()

    def getTmxPaths(self, dirPath: str, tmxFormat: bool = True) -> list[str]:
        '''Return all files with suffix .tmx in specific directory'''

        tmxPaths = glob(dirPath + '*.tmx', recursive=True)
        tmxPaths = [file.replace('..\\', '') for file in tmxPaths]
        if tmxFormat:
            tmxPaths = [file.replace('\\', '.') for file in tmxPaths]
        return tmxPaths

    def createXmlTree(self) -> None:
        '''Return default .textconfig xml tree'''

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
        i = 1
        for tmxPath in self.tmxPaths:
            targetFilesE.append(etree.Element('Property', ID='TargetFile[' + str(i) + ']', Value=tmxPath))
            i = i + 1

        self.xmlTree = etree.ElementTree(xmlTree)
