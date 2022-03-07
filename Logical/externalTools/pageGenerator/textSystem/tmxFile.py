from constants import TMX_CREATION_TOOL_VERSION, TMX_NOTE, TMX_VERSION
from xmlFile import XmlFile
from lxml.builder import E
from lxml import etree


class TmxFile(XmlFile):
    nameSpace: str

    def __init__(self, filePath: str) -> None:
        super().__init__(filePath)
        self.nameSpace = 'IAT/' + self.dirName.name + '/' + self.filePath.stem

    def createXmlTree(self) -> None:
        """Create blank file for tmx file"""
        tmxFileTree = (E.tmx(
            E.header(
                E.note(TMX_NOTE),
                E.prop(self.nameSpace, type="x-BR-TS:Namespace"),
                creationtool="B&R Automation Studio", creationtoolversion=TMX_CREATION_TOOL_VERSION, datatype="unknown", segtype="sentence",
                adminlang="en-US", srclang="en", **{'o-tmf': 'TMX'}),
            E.body(), version=TMX_VERSION))

        self.xmlTree = etree.ElementTree(tmxFileTree)
        print(etree.tostring(tmxFileTree, pretty_print=True))
