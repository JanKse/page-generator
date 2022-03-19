from xmlFile import XmlFile
from lxml.builder import ElementMaker
from lxml import etree


class EventBinding(XmlFile):
    id: str

    def __init__(self, filePath: str) -> None:
        super().__init__(filePath)
        self.id = self.filePath.stem

    def createXmlTree(self):
        """Create blank file for event binding file"""
        nsmap = {None: 'http://www.br-automation.com/iat2014/eventbinding/v2',
                 'types': 'http://www.br-automation.com/iat2015/widgetTypes/v2',
                 'xsi': 'http://www.w3.org/2001/XMLSchema-instance'}
        E = ElementMaker(nsmap=nsmap)

        eventBindingTree = (E.EventBindingSet(
            E.Bindings(), id=self.id))

        self.xmlTree = etree.ElementTree(eventBindingTree)
