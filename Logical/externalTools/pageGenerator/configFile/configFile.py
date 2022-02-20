from constants import MAPPVIEW_PATH, PAGE_SUFFIX
from pageSystem.page import Page
from xmlFile import XmlFile



class ConfigFile(XmlFile):
    allowPackageWatcher: bool
    allowTextConfigWatcher: bool
    pageList: list[Page]
    # contentList: list[Content]

    def __init__(self, filePath: str) -> None:
        super().__init__(filePath)
        self.allowPackageWatcher = False
        self.allowPackageWatcher = False
        self.pageList = []

    def objectify(self) -> None:
        configurationTree = self.xmlTree.getroot()
        allowPackageWatcher = configurationTree.find('.//script//settings//packageWatcher').get('allow')
        allowTextConfigWatcher = configurationTree.find('.//script//settings//textConfigWatcher').get('allow')
        self.allowPackageWatcher = True if allowPackageWatcher == 'True' else False
        self.allowTextConfigWatcher = True if allowTextConfigWatcher == 'True' else False

        for confPage in configurationTree.iterfind('.//pages//page'):
            if not Page.visuExists(confPage.get('visuId')):
                continue

            # Create page objects from config file
            pagePath = MAPPVIEW_PATH + '\\' + confPage.get('visuId') + '\\pages\\' + confPage.get('id') + '\\' + confPage.get('id') + PAGE_SUFFIX
            page = Page(pagePath, confPage.get('id'), confPage.get('layoutId'), confPage.get('visuId'))

            # Create content list which belongs to certain page
            for content in confPage.iterfind('content'):
                page.contentDict[content.get('areaId')] = content.get('id')
            self.pageList.append(page)
