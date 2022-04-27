from pathlib import Path
from constants import LAYOUT_SUFFIX, MAPPVIEW_PATH, PACKAGE_SUFFIX, VIS_FILE_SUFFIX, VISU_PACKAGE_TYPE
from packageManager.package import Package
from pageManager.page import Page
from pageManager.visFile import VisFile


class PageManager():
    pageList: list[Page]
    visFileList = list[VisFile]

    def __init__(self, pageList: list[Page]) -> None:
        self.pageList = pageList
        self.visFileList = []

    def createPages(self) -> None:
        """Create page files from given content list"""
        for page in self.pageList:
            if not page.filePath.is_file():
                page.createPageDir()
                page.createXmlTree()
                page.saveFile()

            for content in page.contentDict.values():
                if not content.dirName.is_dir():
                    content.dirName.mkdir()
                if not content.filePath.is_file():
                    content.createXmlTree()
                    content.saveFile()

                if not content.dataBinding.dirName.is_dir():
                    content.dataBinding.dirName.mkdir(parents=True)
                if not content.dataBinding.filePath.is_file():
                    content.dataBinding.createXmlTree()
                    content.dataBinding.saveFile()

                if not content.eventBinding.dirName.is_dir():
                    content.eventBinding.dirName.mkdir(parents=True)
                if not content.eventBinding.filePath.is_file():
                    content.eventBinding.createXmlTree()
                    content.eventBinding.saveFile()

                if not content.tmxFile.dirName.is_dir():
                    content.tmxFile.dirName.mkdir(parents=True)
                if not content.tmxFile.filePath.is_file():
                    content.tmxFile.createXmlTree()
                    content.tmxFile.saveFile()

    @staticmethod
    def getProjectVisu() -> list[str]:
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
    def getProjectLayouts() -> list[str]:
        try:
            layoutFiles = Path(MAPPVIEW_PATH).rglob('*' + LAYOUT_SUFFIX)
            layoutNames = [Path(layoutFile).stem for layoutFile in layoutFiles]
            return layoutNames
        except FileNotFoundError as err:
            print(err)

    def getVisFiles(self, configPath: str):
        try:
            visFiles = Path(configPath).rglob('*' + VIS_FILE_SUFFIX)
            visFilePaths = [str(Path(visFile)) for visFile in visFiles]
            for visFilePath in visFilePaths:
                self.visFileList.append(VisFile(visFilePath))
        except FileNotFoundError as err:
            print(err)

    # New update of mappview will do it for me
    def visFileWatcher(self, filePath: str) -> None:
        """Whatching for changes in mappview config file"""
        self.getVisFiles(configPath=filePath)

        for visFile in self.visFileList:
            if visFile.filePath.is_file():
                visFile.updateXmlTree()
            else:
                visFile.createXmlTree()
            visFile.saveFile()
