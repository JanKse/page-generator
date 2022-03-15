from constants import LAYOUT_SUFFIX, MAPPVIEW_PATH
from lxml.builder import E, ElementMaker
from lxml import etree
from pageSystem.content import Content
from xmlFile import XmlFile
from pageSystem.layout import Layout
from pathlib import Path


class Page(XmlFile):
    id: str
    layoutId: str
    visuId: str
    layout: Layout
    contentDict: dict[str, Content]

    def __init__(self, filePath: str = None, id: str = None, layoutId: str = None, visuId: str = None) -> None:
        super().__init__(filePath)
        self.id = id
        self.layoutId = layoutId
        self.visuId = visuId
        self.contentDict = {}
        self.layout = self.__getLayoutById()

    def createPageDir(self, printMsg: bool = False) -> None:
        """Create directory fo page"""
        try:
            path = MAPPVIEW_PATH + '\\' + self.visuId + '\\pages\\' + self.id
            pageDir = Path(path)
            pageDir.mkdir()
            if printMsg:
                if pageDir.exists():
                    print(f'Succesfully create page directory: {path}')
        except FileExistsError as e:
            print(e)

    def __getLayoutById(self) -> Layout:
        """Get layout of page"""
        layotPath = MAPPVIEW_PATH + '\\' + self.visuId + '\\layouts\\' + self.layoutId + LAYOUT_SUFFIX
        layout = Layout(layotPath)
        layout.loadXmlFile()
        layout.objectify()
        return layout

    def createXmlTree(self) -> None:
        """Create xml tree for .page file"""
        pdef = ElementMaker(namespace='http://www.br-automation.com/iat2015/pageDefinition/v2',
                            nsmap={'pdef': 'http://www.br-automation.com/iat2015/pageDefinition/v2'})
        pageTree = (pdef.Page(
            E.Assignments(
                *[E.Assignment(type='Content', areaRefId=areaId, baseContentRefId=content.id) for areaId, content in self.contentDict.items()
                    if len(self.contentDict) <= len(self.layout.areaList)]
            ), layoutRefId=self.layoutId, id=self.id))
        self.xmlTree = etree.ElementTree(pageTree)

    @staticmethod
    def visuExists(visuDir) -> bool:
        """Check if visualization directory exists"""
        if Path(MAPPVIEW_PATH + '\\' + visuDir).exists():
            return True
        print(f'Visualazation with name {visuDir} doesn\'t exists')
        return False
