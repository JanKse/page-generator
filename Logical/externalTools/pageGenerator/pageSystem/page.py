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
    layout: Layout
    contentDict: dict[str, str]

    def __init__(self, filePath: str, id: str, layoutId: str, visuId: str) -> None:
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
            E.Assignments(), layoutRefId=self.layoutId, id=self.id))

        AssignmentsE = pageTree[0]
        if len(self.contentDict) <= len(self.layout.areaList):
            for areaId, contentId in self.contentDict.items():
                AssignmentsE.append(etree.Element('Assignment', type='Content', areaRefId=areaId, baseContentRefId=contentId))

        self.xmlTree = etree.ElementTree(pageTree)

    @staticmethod
    def visuExists(visuDir) -> bool:
        """Check if visualization directory exists"""
        if Path(MAPPVIEW_PATH + '\\' + visuDir).exists():
            return True
        print(f'Visualazation with name {visuDir} doesn\'t exists')
        return False
