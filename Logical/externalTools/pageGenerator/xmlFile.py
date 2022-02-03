from pathlib import Path
from lxml import etree


class XmlFile():
    fileName: str
    filePath: str
    xmlTree: any

    def __init__(self, filePath: str):
        self.filePath = Path(filePath)
        self.fileName = self.filePath.name
        self.dirName = self.filePath.parent
        self.xmlTree = None

    def fileExists(self) -> bool:
        file = Path(self.filePath)
        return file.exists()

    def saveFile(self) -> None:
        with open(self.filePath, 'wb') as file:
            self.xmlTree.write(file, encoding="utf-8", xml_declaration=True, pretty_print=True)

    @staticmethod
    def dirHasSuffix(filePath, suffix):
        filePath = Path(filePath)
        for file in filePath.iterdir():
            if file.suffix == suffix:
                return True
        return False


    def loadXmlFile(self) -> None:
        if self.fileExists() is False:
            print('File doesn\'t exists')
            return
        parser = etree.XMLParser(remove_blank_text=True)
        self.xmlTree = etree.parse(str(self.filePath), parser)
