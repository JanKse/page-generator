from pageSystem.page import Page


class PageSystem():
    pageList: list[Page]

    def __init__(self, pageList: list[Page]) -> None:
        self.pageList = pageList

    def createPages(self):
        for page in self.pageList:
            if not page.fileExists():
                page.createPageDir()
                page.createXmlTree()
                page.saveFile()
