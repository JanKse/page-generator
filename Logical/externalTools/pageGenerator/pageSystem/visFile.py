from lxml import etree
from pathlib import Path
from constants import CONTENT_SUFFIX, DATA_BINDING_SUFFIX, EVENT_BINDING_SUFFIX, MAPPVIEW_PATH, PAGE_SUFFIX, PROJECT_ROOT_PATH
from xmlFile import XmlFile
from lxml.builder import E, ElementMaker
from lxml.etree import Comment


class VisFile(XmlFile):

    visuId: str
    pageList = list[str]
    contentList = list[str]
    dataBindingList = list[str]
    eventBindingList = list[str]
    mappViewVisuPath = Path
    visuConfingPath = Path

    def __init__(self, filePath: str) -> None:
        super().__init__(filePath)
        self.visuId = self.filePath.stem
        self.mappViewVisuPath = Path(MAPPVIEW_PATH + '\\' + self.visuId + '\\')
        self.visuConfingPath = Path(PROJECT_ROOT_PATH + '\\Physical\\Config1\\X20CP1586\\mappView\\' + self.visuId + '\\')
        self.pageList = self.getPageIds()
        self.contentList = self.getContentIds()
        self.dataBindingList = self.getDataBindingIds()
        self.eventBindingList = self.getEventBindingIds()
        if self.filePath.is_file():
            self.loadXmlFile()

    def getPageIds(self) -> list[str]:
        pagePaths = self.mappViewVisuPath.rglob('*' + PAGE_SUFFIX)
        pages = []
        for pagePath in pagePaths:
            page = XmlFile(pagePath)
            page.loadXmlFile()
            pages.append(page.xmlTree.getroot().get('id'))
        return pages

    def getContentIds(self) -> list[str]:
        contentPaths = self.mappViewVisuPath.rglob('*' + CONTENT_SUFFIX)
        contents = []
        for contentPath in contentPaths:
            content = XmlFile(contentPath)
            content.loadXmlFile()
            contents.append(content.xmlTree.getroot().get('id'))
        return contents

    def getDataBindingIds(self) -> list[str]:
        dataBindingPaths = self.visuConfingPath.rglob('*' + DATA_BINDING_SUFFIX)
        dataBindings = []
        for dataBindingPath in dataBindingPaths:
            dataBinding = XmlFile(dataBindingPath)
            dataBinding.loadXmlFile()
            dataBindings.append(dataBinding.xmlTree.getroot().get('id'))
        return dataBindings

    def getEventBindingIds(self):
        eventBindingPaths = self.visuConfingPath.rglob('*' + EVENT_BINDING_SUFFIX)
        eventBindings = []
        for eventBindingPath in eventBindingPaths:
            eventBinding = XmlFile(eventBindingPath)
            eventBinding.loadXmlFile()
            eventBindings.append(eventBinding.xmlTree.getroot().get('id'))
        return eventBindings

    def updatePageTree(self):
        pagesE = self.xmlTree.find('Pages')
        visPages = {visPage.get('refId') for visPage in pagesE if visPage.get('refId') is not None}
        if set(self.pageList) == visPages:
            return
        allPages = set(visPages | set(self.pageList))
        for page in allPages:
            if page in self.pageList:
                if page in visPages:
                    continue
                etree.SubElement(pagesE, 'Page', refId=page)
            else:
                pageToRemove = pagesE.find('Page[@refId="' + page + '"]')
                pagesE.remove(pageToRemove)

    def updateContentTree(self):
        contentsE = self.xmlTree.find('Contents')
        visContents = {visContent.get('refId') for visContent in contentsE if visContent.get('refId') is not None}
        if set(self.contentList) == visContents:
            return
        allContents = set(visContents | set(self.contentList))
        for content in allContents:
            if content in self.contentList:
                if content in visContents:
                    continue
                etree.SubElement(contentsE, 'Content', refId=content)
            else:
                contentToRemove = contentsE.find('Content[@refId="' + content + '"]')
                contentsE.remove(contentToRemove)

    def updateDataBindingTree(self):
        dataBindingE = self.xmlTree.find('BindingsSets')
        visDataBindings = {visDataBinding.get('refId') for visDataBinding in dataBindingE if visDataBinding.get('refId') is not None}
        if set(self.dataBindingList) == visDataBindings:
            return

        allDataBindings = set(visDataBindings | set(self.dataBindingList))
        for dataBinding in allDataBindings:
            if dataBinding in self.dataBindingList:
                if dataBinding in visDataBindings:
                    continue
                etree.SubElement(dataBindingE, 'BindingsSet', refId=dataBinding)
            else:
                dataBindingToRemove = dataBindingE.find('BindingsSet[@refId="' + dataBinding + '"]')
                dataBindingE.remove(dataBindingToRemove)

    def updateEventBindingTree(self):
        eventBindingE = self.xmlTree.find('EventBindingsSets')
        visEventBindings = {visEventBinding.get('refId') for visEventBinding in eventBindingE if visEventBinding.get('refId') is not None}
        if set(self.eventBindingList) == visEventBindings:
            return
        allEventBindings = set(visEventBindings | set(self.eventBindingList))
        for eventBinding in allEventBindings:
            if eventBinding in self.eventBindingList:
                if eventBinding in visEventBindings:
                    continue
                etree.SubElement(eventBindingE, 'EventBindingsSet', refId=eventBinding)
            else:
                eventBindingToRemove = eventBindingE.find('EventBindingsSet[@refId="' + eventBinding + '"]')
                eventBindingE.remove(eventBindingToRemove)

    def createXmlTree(self):
        visdef = ElementMaker(namespace='http://www.br-automation.com/iat2015/visualizationDefinition/v2',
                            nsmap={'visdef': 'http://www.br-automation.com/iat2015/visualizationDefinition/v2'})

        commentStarPage = Comment('<StartPage pageRefId="" />')

        visFileTree = (visdef.Visualization(
            commentStarPage,
            E.Pages(
                *[E.Page(refId=page) for page in self.pageList]
            )
        ))
        print(etree.tostring(visFileTree, pretty_print=True))

    def updateXmlTree(self):
        self.updatePageTree()
        self.updateContentTree()
        self.updateDataBindingTree()
        self.updateEventBindingTree()