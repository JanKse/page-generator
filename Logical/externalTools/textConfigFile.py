from glob import glob
from pathlib import Path
from typing import List
import lxml.objectify as objectify
from lxml import etree
from constants import AS_ELEMENT


class TextConfigFile():

    fileName: str
    filePath: Path

    def __init__(self, fileName: str):
        self.fileName = fileName
        # self.filePath = filePath

    def getConfig(self):
        pass

    def createFile(self, tree):
        pass
    
    def updateFile(self, tree):
        pass

    def getTmxFiles(self, dirPath: str, tmxFormat: bool = False) -> List[str]:
        '''Return all files with with suffix .tmx in specific directory'''

        tmxFiles = glob(dirPath + '*.tmx', recursive=True)
        tmxFiles = [file.split('Logical\\')[1] for file in tmxFiles]
        if tmxFormat:
            tmxFiles = [file.replace('\\', '.') for file in tmxFiles]
        return tmxFiles

    def createXmlScheme(self, tmxFiles: list[str]):
        '''Return finall xml scheme of file'''

        E = objectify.ElementMaker(annotate=False)
        xmlScheme = (
            E.Configuration(
                E.Element(
                    E.Group(ID='Languages'),
                    E.Group(ID='TargetFiles'),
                    ID='TextConfig', Type='TextConfig')))
        xmlScheme.addprevious(AS_ELEMENT)

        LanguagesE = xmlScheme.Element.Group[0]
        TargetFilesE = xmlScheme.Element.Group[1]

        i = 1
        for tmxFile in tmxFiles:
            objectify.SubElement(TargetFilesE, 'Property', ID='TargetFile[' + str(i) + ']', Value=tmxFile)
            i = i + 1

        tree = etree.ElementTree(xmlScheme)
        return tree
