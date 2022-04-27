from lxml import etree
from pageManager.dataBinding import DataBinding
from pageManager.eventBinding import EventBinding
from textManager.tmxFile import TmxFile
from xmlFile import XmlFile
from lxml.builder import ElementMaker


class Content(XmlFile):
    id: str
    height: int
    width: int
    areaId: str
    dataBinding: DataBinding
    eventBinding: EventBinding
    tmxFile: TmxFile

    def __init__(self, filePath: str) -> None:
        super().__init__(filePath)
        self.id = self.filePath.stem
        self.height = 0
        self.width = 0
        self.areaId = ''
        self.dataBinding = None
        self.eventBinding = None
        self.tmxFile = None

    def createXmlTree(self) -> None:
        """Create xml tree of .content file"""
        nsmap = {None: 'http://www.br-automation.com/iat2015/contentDefinition/v2',
                 'xsi': 'http://www.w3.org/2001/XMLSchema-instance',
                 'types': 'http://www.br-automation.com/iat2015/widgetTypes/v2'}

        E = ElementMaker(nsmap=nsmap)
        contentTree = (E.Content(
            E.Widgets(),
            id=self.id, height=self.height, width=self.width))

        self.xmlTree = etree.ElementTree(contentTree)
