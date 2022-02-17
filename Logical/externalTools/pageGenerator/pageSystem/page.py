from constants import LAYOUT_SUFFIX, MAPPVIEW_PATH
from lxml.builder import E, ElementMaker
from lxml import etree
from xmlFile import XmlFile
from pageSystem.layout import Layout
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

    def createPageDir(self) -> None:
        try:
            path = MAPPVIEW_PATH + '\\' + self.visuId + '\\pages\\' + self.id
            pageDir = Path(path)
            pageDir.mkdir()
            if pageDir.exists():
                print(f'Succesfully create page directory: {path}')
        except FileExistsError as e:
            print(e)

    def getLayout(self) -> None:
        layotPath = MAPPVIEW_PATH + '\\' + self.visuId + '\\layouts\\' + self.layoutId + LAYOUT_SUFFIX
        layout = Layout(layotPath)
        layout.loadXmlFile()
        layout.objectify()

    def createXmlTree(self) -> None:
        pdef = ElementMaker(namespace='http://www.br-automation.com/iat2015/pageDefinition/v2',
                            nsmap={'pdef': 'http://www.br-automation.com/iat2015/pageDefinition/v2'})
        pageTree = (pdef.Page(
            E.Assignments(), layoutRefId=self.layoutId))

        print(etree.tostring(pageTree, pretty_print=True))

    @staticmethod
    def visuExists(visuDir) -> bool:
        if Path(MAPPVIEW_PATH + '\\' + visuDir).exists():
            return True
        print(f'Visualazation with name {visuDir} doesn\'t exists')
        return False
