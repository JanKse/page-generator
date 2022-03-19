from xmlFile import XmlFile
from pageManager.layoutArea import LayoutArea


class Layout(XmlFile):
    id: str
    height: int
    width: int
    areaList: list[LayoutArea]

    def __init__(self, filePath: str) -> None:
        super().__init__(filePath)
        self.id = ''
        self.height = 0
        self.width = 0
        self.areaList = []

    def getAreaIndexByName(self, id: str) -> int:
        """Get area index by name """
        for i, area in enumerate(self.areaList):
            if area.id == id:
                return i
        return -1

    def objectify(self) -> None:
        """Create Layout object from xml tree/xml file"""
        if not self.filePath.is_file():
            print(f'Layout with name {self.fileName} doesn\'t exist in current project')
            return

        layoutRoot = self.xmlTree.getroot()
        self.id = layoutRoot.get('id')
        self.height = int(layoutRoot.get('height'))
        self.width = int(layoutRoot.get('width'))

        for area in layoutRoot.iterfind('.//Area'):
            layoutArea = LayoutArea()
            layoutArea.id = area.get('id')
            layoutArea.height = area.get('height')
            layoutArea.width = area.get('width')
            self.areaList.append(layoutArea)
