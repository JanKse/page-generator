from pathlib import Path
from constants import LANGUAGES, AS_ELEMENT
from textSystem.language import Language
from lxml.builder import E
from lxml import etree


class ProjectLanguages():
    fileName: str
    filePath: str
    projectLanguages: list[Language]
    xmlTree: any

    def __init__(self, fileName: str, filePath: str) -> None:
        self.fileName = fileName + '.language'
        self.filePath = filePath
        self.xmlTree = None

    def getLanguages(self) -> None:
        self.projectLanguages = LANGUAGES

    def fileExists(self) -> bool:
        file = Path(self.filePath + self.fileName)
        return file.exists()

    def saveFile(self) -> None:
        if self.fileExists():
            print('File already exists')
            return
            
        with open(self.filePath + self.fileName, 'wb') as file:
            self.xmlTree.write(file, encoding="utf-8", xml_declaration=True, pretty_print=True)

    def createXmlTree(self) -> None:
        xmlTree = (E.Configuration())
        xmlTree.addprevious(AS_ELEMENT)

        for projectLanguage in self.projectLanguages:
            ElementE = etree.SubElement(xmlTree, 'Element', ID=projectLanguage.id, Type='Language')
            ElementE.append(etree.Element('Property', ID='LanguageName', Value=projectLanguage.name))
            ElementE.append(etree.Element('Property', ID='NativeName', Value=projectLanguage.nativeName))
            if projectLanguage.isDesignLanguage:
                ElementE.append(etree.Element('Property', ID='IsDesignLanguage', Value=str(projectLanguage.isDesignLanguage).upper()))

        self.xmlTree = etree.ElementTree(xmlTree)
