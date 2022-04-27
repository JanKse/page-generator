from constants import LANGUAGES, AS_ELEMENT
from textManager.language import Language
from lxml.builder import E
from lxml import etree
from xmlFile import XmlFile


class ProjectLanguages(XmlFile):
    projectLanguageList: list[Language]

    def __init__(self, filePath: str) -> None:
        super().__init__(filePath)
        self.projectLanguageList = []

    def getLanguages(self) -> None:
        """Get default languages"""
        self.projectLanguageList = LANGUAGES

    def createXmlTree(self) -> None:
        """Create xml tree for language configuration"""
        self.getLanguages()

        xmlTree = (E.Configuration())
        xmlTree.addprevious(AS_ELEMENT)

        for projectLanguage in self.projectLanguageList:
            ElementE = etree.SubElement(xmlTree, 'Element', ID=projectLanguage.id, Type='Language')
            ElementE.append(etree.Element('Property', ID='LanguageName', Value=projectLanguage.name))
            ElementE.append(etree.Element('Property', ID='NativeName', Value=projectLanguage.nativeName))
            if projectLanguage.isDesignLanguage:
                ElementE.append(etree.Element('Property', ID='IsDesignLanguage', Value=str(projectLanguage.isDesignLanguage).upper()))

        self.xmlTree = etree.ElementTree(xmlTree)
