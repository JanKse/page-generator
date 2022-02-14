from constants import MAPPVIEW_PATH
from xmlFile import XmlFile
from pathlib import Path


class Page(XmlFile):
    id: str
    layoutId: str
    visuId: str
    contentList: list[str]
    # layout: Layout

    def __init__(self, filePath: str) -> None:
        super().__init__(filePath)
        self.id = ''
        self.layoutId = ''
        self.visuId = ''
        self.contentList = []

    def createPageDir(self):
        try:
            path = MAPPVIEW_PATH + '\\' + self.visuId + '\\pages\\' + self.id
            pageDir = Path(path)
            pageDir.mkdir()
            if pageDir.exists():
                print(f'Succesfully create page directory: {path}')
        except FileExistsError as e:
            print(e)

    def createXmlTree(self):
        pass

    @staticmethod
    def visuExists(visuDir) -> bool:
        if Path(MAPPVIEW_PATH + '\\' + visuDir).exists():
            return True
        print(f'Visualazation with name {visuDir} doesn\'t exists')
        return False

    def createXmlTree():
        pass