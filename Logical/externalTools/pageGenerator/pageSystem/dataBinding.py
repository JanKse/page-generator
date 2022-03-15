from xmlFile import XmlFile
from lxml.builder import ElementMaker
from lxml import etree


class DataBinding(XmlFile):
    id: str

    def __init__(self, filePath: str) -> None:
        super().__init__(filePath)
        self.id = self.filePath.stem

    def createXmlTree(self):
        """Create blank file for data binding file"""
        nsmap = {None: 'http://www.br-automation.com/iat2015/binding/engineering/v2',
                 'bt': 'http://www.br-automation.com/iat2015/bindingListTypes/engineering/v2',
                 'be': 'http://www.br-automation.com/iat2015/bindingListEmbedded/engineering/v2',
                 'xsi': 'http://www.w3.org/2001/XMLSchema-instance'}
        E = ElementMaker(nsmap=nsmap)

        dataBindingTree = (E.BindingsSet(
            E.Bindings(), id=self.id))

        self.xmlTree = etree.ElementTree(dataBindingTree)
