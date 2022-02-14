from pathlib import Path
from lxml import etree


class XmlFile():
    fileName: str
    filePath: str
    xmlTree: any

    def __init__(self, filePath: str) -> None:
        self.filePath = Path(filePath)
        self.fileName = self.filePath.name
        self.dirName = self.filePath.parent
        self.xmlTree = None

    def fileExists(self, printMsg=False) -> bool:
        """Check if file exists"""
        if Path(self.filePath).exists():
            return True
        if printMsg:
            print(f'File: {self.filePath} doesn\'t exists')
        return False

    def saveFile(self) -> None:
        """Write and safe xml tree in to file, if file not exists created it"""
        if self.xmlTree is None:
            print('Nothing to write')
            return
        try:
            with open(self.filePath, 'wb') as (file):
                self.xmlTree.write(file, encoding="utf-8", xml_declaration=True, pretty_print=True)
        except PermissionError as er:
            print(er)

    def loadXmlFile(self) -> None:
        """ Load xml tree from file if exists.
            Even though is empty or has meaningless content.
        """
        if not self.fileExists():
            return
        try:
            parser = etree.XMLParser(remove_blank_text=True)
            self.xmlTree = etree.parse(str(self.filePath), parser)
        except etree.XMLSyntaxError:
            pass
