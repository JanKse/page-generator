from pathlib import Path
from pageSystem.page import Page
from pageSystem.content import Content


class PageSystem():
    pageList: list[Page]
    contentList: list[Content]

    def __init__(self, pageList: list[Page], contentList: list[Content]) -> None:
        self.pageList = pageList
        self.contentList = contentList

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

            if not contentDir.exists():
                contentDir.mkdir()

            content.createXmlTree()
            if not content.filePath.is_file():
                content.saveFile()
