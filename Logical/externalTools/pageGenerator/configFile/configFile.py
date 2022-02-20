from constants import CONTENT_SUFFIX, GLOBAL_CONTENT_PREFFIX, MAPPVIEW_PATH, PAGE_SUFFIX
from pageSystem.page import Page
from xmlFile import XmlFile
from pageSystem.content import Content



class ConfigFile(XmlFile):
    allowPackageWatcher: bool
    allowTextConfigWatcher: bool
    pageList: list[Page]
    contentList: list[Content]

    def __init__(self, filePath: str) -> None:
        super().__init__(filePath)
        self.allowPackageWatcher = False
        self.allowPackageWatcher = False
        self.pageList = []
        self.contentList = []

    def objectify(self) -> None:
        configurationTree = self.xmlTree.getroot()
        allowPackageWatcher = configurationTree.find('.//script//settings//packageWatcher').get('allow')
        allowTextConfigWatcher = configurationTree.find('.//script//settings//textConfigWatcher').get('allow')
        self.allowPackageWatcher = True if allowPackageWatcher == 'True' else False
        self.allowTextConfigWatcher = True if allowTextConfigWatcher == 'True' else False

        for confPage in configurationTree.iterfind('.//pages//page'):
            if not Page.visuExists(confPage.get('visuId')):
                continue
            
            confPageId = confPage.get('id')
            confPageLayutId = confPage.get('layoutId')
            confPageVisuId = confPage.get('visuId')
            # Create page objects from config file
            pageDir = MAPPVIEW_PATH + '\\' + confPageVisuId  + '\\pages\\' + confPageId + '\\'
            pagePath = pageDir + confPageId + PAGE_SUFFIX
            page = Page(pagePath, confPageId, confPageLayutId, confPageVisuId )

            # Create content list which belongs to certain page
            for confContent in confPage.iterfind('content'):
                confContentId = confContent.get('id')
                confContentAreaId = confContent.get('areaId')
                page.contentDict[confContentAreaId] = confContentId
                if confContentId.startswith(GLOBAL_CONTENT_PREFFIX):
                    content = Content(MAPPVIEW_PATH + '\\' + confPageVisuId + '\\pages\\AreaContents\\' + confContentId + CONTENT_SUFFIX)
                else:
                    content = Content(pageDir + confContentId + CONTENT_SUFFIX)
                content.id = confContentId
                content.width = page.layout.areaList[page.layout.getAreaIndexByName(confContentAreaId)].width
                content.height = page.layout.areaList[page.layout.getAreaIndexByName(confContentAreaId)].height
                self.contentList.append(content)

            self.pageList.append(page)
