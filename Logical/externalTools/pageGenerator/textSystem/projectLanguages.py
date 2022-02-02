from constants import LANGUAGES, AS_ELEMENT
from textSystem.language import Language
from lxml.builder import E
from lxml import etree
from xmlFile import XmlFile


class ProjectLanguages(XmlFile):
    projectLanguages: list[Language]

    def __init__(self, fileName: str, filePath: str) -> None:
        super().__init__(fileName, filePath)
        self.projectLanguages = []

    def getLanguages(self) -> None:
        self.projectLanguages = LANGUAGES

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
