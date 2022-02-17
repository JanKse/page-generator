from xmlFile import XmlFile
from pageSystem.layoutArea import LayoutArea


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

    def objectify(self) -> None:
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
