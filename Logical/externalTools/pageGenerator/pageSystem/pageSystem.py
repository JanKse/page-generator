from pathlib import Path
from constants import LAYOUT_SUFFIX, MAPPVIEW_PATH, PACKAGE_SUFFIX, VISU_PACKAGE_TYPE
from packageSystem.package import Package
from pageSystem.page import Page
from pageSystem.content import Content
from pageSystem.visFile import VisFile


class PageSystem():
    pageList: list[Page]
    contentList: list[Content]
    visFile = VisFile

    def __init__(self, pageList: list[Page], contentList: list[Content]) -> None:
        self.pageList = pageList
        self.contentList = contentList
        self.visFile = None

    def createPages(self) -> None:
        """Create page files from given content list"""
        for page in self.pageList:
            if not page.filePath.is_file():
                page.createPageDir()
                page.createXmlTree()
                page.saveFile()

    def createContents(self) -> None:
        """Create content files from given content list"""
        for content in self.contentList:
            contentDir = Path(content.dirName)

            if not contentDir.is_dir():
                contentDir.mkdir()

            content.createXmlTree()
            if not content.filePath.is_file():
                content.saveFile()

    def createDataBindings(self) -> None:
        """Create data binding file for each content"""
        for content in self.contentList:
            contentBindingDir = Path(content.dataBinding.dirName)
            if not contentBindingDir.is_dir():
                contentBindingDir.mkdir(parents=True)
            content.dataBinding.createXmlTree()
            if not content.dataBinding.filePath.is_file():
                content.dataBinding.saveFile()

    def createEventBindings(self) -> None:
        """Create event binding file for each content"""
        for content in self.contentList:
            contentBindingDir = Path(content.eventBinding.dirName)
            if not contentBindingDir.is_dir():
                contentBindingDir.mkdir(parents=True)
            content.eventBinding.createXmlTree()
            if not content.eventBinding.filePath.is_file():
                content.eventBinding.saveFile()

    def createTmxFiles(self) -> None:
        """Create event binding file for each content"""
        for content in self.contentList:
            contentTextDir = Path(content.tmxFile.dirName)
            if not contentTextDir.is_dir():
                contentTextDir.mkdir(parents=True)
            content.tmxFile.createXmlTree()
            if not content.tmxFile.filePath.is_file():
                content.tmxFile.saveFile()

    @staticmethod
    def getAllVis() -> list[str]:
        visuNames = []
        for dir in Path(MAPPVIEW_PATH).iterdir():
            if dir.is_dir():
                for file in dir.iterdir():
                    if file.suffix != PACKAGE_SUFFIX:
                        continue
                    visPackage = Package(file)
                    visPackage.loadXmlFile()
                    pkgtype = visPackage.xmlTree.getroot().get('PackageType')
                    if pkgtype != VISU_PACKAGE_TYPE:
                        continue
                    visuNames.append(file.parent.name)
        return visuNames

    @staticmethod
    def getAllLayouts() -> list[str]:
        try:
            layoutFiles = Path(MAPPVIEW_PATH).rglob('*' + LAYOUT_SUFFIX)
            layoutNames = [Path(layoutFile).stem for layoutFile in layoutFiles]
            return layoutNames

        except FileNotFoundError as err:
            print(err)

    def visFileWatcher(self, filePath: str) -> None:
        """Whatching for changes in mappview config file"""
        visFile = VisFile(filePath)
        visFile.createXmlTree()
        if visFile.filePath.is_file():
            visFile.updateXmlTree()
        else:
            visFile.createXmlTree()
            pass
        visFile.saveFile()
