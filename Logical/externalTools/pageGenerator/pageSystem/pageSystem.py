from directory import Directory
from pageSystem.page import Page
from pageSystem.content import Content


class PageSystem():
    pageList: list[Page]
    contentList: list[Content]

    def __init__(self, pageList: list[Page], contentList: list[Content]) -> None:
        self.pageList = pageList
        self.contentList = contentList

    def createPages(self):
        for page in self.pageList:
            if not page.fileExists():
                page.createPageDir()
                page.createXmlTree()
                page.saveFile()
    
    def createContents(self):
        for content in self.contentList:
            contentDir = Directory()
            if not contentDir.dirExists(content.dirName):
                contentDir.createDir(content.dirName)
            
            content.createXmlTree()

            if not content.fileExists():
                content.saveFile()
