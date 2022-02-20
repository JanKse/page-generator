from pathlib import Path
from lxml.builder import E
from lxml import etree
from constants import AS_ELEMENT, MAPPVIEW_PATH, TEXT_FILE_SUFFIX
from xmlFile import XmlFile
from textSystem.projectLanguages import ProjectLanguages


class TextConfig(XmlFile):
    tmxFiles: set[str]
    defaultLanguage: str
    fallbackLanguage: str
    targetLanguages: set[str]

    def __init__(self, filePath: str) -> None:
        super().__init__(filePath)
        self.defaultLanguage = ''
        self.fallbackLanguage = ''
        self.targetLanguages = set()
        self.tmxFiles = set()

    def __updateIds(self, tree: any) -> any:
        """Update all tmx ids in xml tree"""
        targetFilesE = tree.find('.//Group[@ID="TargetFiles"]')
        [target.set('ID', 'TargetFile[' + str(index) + ']') for index, target in enumerate(targetFilesE)]
        return tree

    def getLangConfig(self, filePath: str) -> None:
        """Get language setting from language configuration file"""
        projectLanguagesFile = ProjectLanguages(filePath)
        if not projectLanguagesFile.filePath.is_file():
            return -1
        projectLanguagesFile.getLanguages()
        self.defaultLanguage = projectLanguagesFile.projectLanguages[0].id
        self.fallbackLanguage = projectLanguagesFile.projectLanguages[1].id
        for language in projectLanguagesFile.projectLanguages:
            self.targetLanguages.add(language.id)

    def getTmxFiles(self, dirPath: str, tmxFormat: bool = True) -> None:
        """Get all .tmx files of mappView file system"""
        try:
            tmxPaths = Path(dirPath).rglob('*' + TEXT_FILE_SUFFIX)
            tmxPaths = [file.relative_to('..\\..') for file in tmxPaths]
            if tmxFormat:
                tmxFiles = {str(tmxPath).replace('\\', '.') for tmxPath in tmxPaths}
            self.tmxFiles = tmxFiles
        except FileNotFoundError as err:
            print(err)

    def updateTmxFiles(self, printChanges: bool = False) -> None:
        """Update .tmx files in xml tree"""
        # Load .textconfig xml tree from file
        self.loadXmlFile()
        if self.xmlTree is None:
            self.createXmlTree()
            return
        xmlTree = self.xmlTree.getroot()

        # If targetFiles element doesn't exists, create it
        targetFilesE = xmlTree.find('.//Group[@ID="TargetFiles"]')
        if targetFilesE is None:
            targetFilesE = etree.SubElement(xmlTree[0], 'Group', ID='TargetFiles')

        targetFiles = {target.get('Value') for target in targetFilesE}
        # Load all .tmx files from mappview directory
        self.getTmxFiles(MAPPVIEW_PATH)
        # If mappview directory contains .tmx file which isn't in .textconfig add it
        # If .textconfig contains .tmx file which isn't in mappview directory removes it
        allFiles = set(targetFiles | self.tmxFiles)
        i, j = 0, 0
        for file in allFiles:
            if file in self.tmxFiles:
                if file not in targetFiles:
                    etree.SubElement(targetFilesE, 'Property', ID='', Value=file)
                    i += 1
            else:
                objs = targetFilesE.xpath('*[@Value="' + file + '"]')
                [targetFilesE.remove(obj) for obj in objs]
                j += 1
        if printChanges:
            if i > 0 or j > 0:
                print('-' * 20)
                print(f'{self.filePath} : added {i} tmx | removed {j} tmx')
        self.xmlTree = etree.ElementTree(self.__updateIds(xmlTree))

    def createXmlTree(self) -> None:
        """Create xml tree with basic language configuration for .textConfig file"""
        # Create configuration tree of file
        xmlTree = (
            E.Configuration(
                E.Element(
                    E.Group(
                        E.Group(ID='TargetLanguages'),
                        ID='Languages'),
                    E.Group(ID='TargetFiles'),
                    ID='TextConfig', Type='TextConfig')))
        xmlTree.addprevious(AS_ELEMENT)

        languagesE = xmlTree.find('.//Group[@ID="Languages"]')
        targetLanguagesE = xmlTree.find('.//.//Group[@ID="TargetLanguages"]')
        targetFilesE = xmlTree.find('.//Group[@ID="TargetFiles"]')
        # Add langauge properties to main configuration tree
        self.getLangConfig('Project.language')
        languagesE.append(etree.Element('Property', ID='UserDefaultLanguage', Value=self.defaultLanguage))
        languagesE.append(etree.Element('Property', ID='UserFallbackLanguage', Value=self.fallbackLanguage))
        i = 1
        for targetLanguage in self.targetLanguages:
            targetLanguagesE.append(etree.Element('Property', ID='TargetLanguage[' + str(i) + ']', Value=targetLanguage))
            i = i + 1
        # Add .tmx files to main configuration tree
        self.getTmxFiles(MAPPVIEW_PATH)
        i = 1
        for tmxFile in self.tmxFiles:
            targetFilesE.append(etree.Element('Property', ID='TargetFile[' + str(i) + ']', Value=tmxFile))
            i = i + 1
        self.xmlTree = etree.ElementTree(xmlTree)

    def textConfigWatcher(self, printChanges: bool = False) -> None:
        """Watching for new .tmx file of mappview file system"""

        if self.filePath.is_file():
            self.updateTmxFiles(printChanges)
        else:
            self.createXmlTree()
        self.saveFile()
