from constants import CONTENT_SUFFIX, DATA_BINDING_SUFFIX, EVENT_BINDING_SUFFIX, GLOBAL_CONTENT_PREFFIX, MAPPVIEW_PATH, PAGE_SUFFIX, PROJECT_ROOT_PATH, TEXT_FILE_SUFFIX
from pageSystem.dataBinding import DataBinding
from pageSystem.eventBinding import EventBinding
from pageSystem.page import Page
from textSystem.tmxFile import TmxFile
from xmlFile import XmlFile
from pageSystem.content import Content
from lxml.builder import E
from lxml import etree


class ConfigFile(XmlFile):
    filePath: str
    configPath: str
    allowPackageWatcher: bool
    allowTextConfigWatcher: bool
    pageList: list[Page]
    contentList: list[Content]

    def __init__(self, filePath: str = '') -> None:
        self.filePath = filePath
        super().__init__(self.filePath)
        self.allowPackageWatcher = False
        self.allowTextConfigWatcher = False
        self.configPath = str
        self.pageList = []
        self.contentList = []

    def objectify(self) -> None:
        """Create config file object from config.xml file"""
        configurationTree = self.xmlTree.getroot()
        # get package watcher permission
        allowPackageWatcher = configurationTree.find('.//script//settings//packageWatcher').get('allow')
        # get text config permission
        allowTextConfigWatcher = configurationTree.find('.//script//settings//textConfigWatcher').get('allow')
        # get config file path
        self.configPath = configurationTree.find('.//script//settings//configPath').get('path')

        self.allowPackageWatcher = True if allowPackageWatcher == 'True' else False
        self.allowTextConfigWatcher = True if allowTextConfigWatcher == 'True' else False

        # get page info and page related contents info
        for confPage in configurationTree.iterfind('.//pages//page'):
            if not Page.visuExists(confPage.get('visuId')):
                continue

            confPageId = confPage.get('id')
            confPageLayutId = confPage.get('layoutId')
            confPageVisuId = confPage.get('visuId')
            # Create list of page objects from config file
            pageDir = MAPPVIEW_PATH + '\\' + confPageVisuId + '\\pages\\' + confPageId + '\\'
            pagePath = pageDir + confPageId + PAGE_SUFFIX
            page = Page(pagePath, confPageId, confPageLayutId, confPageVisuId)

            # Create list of content objects which are related to page
            for confContent in confPage.iterfind('content'):
                confContentId = confContent.get('id')
                confContentAreaId = confContent.get('areaId')
                if confContentId.startswith(GLOBAL_CONTENT_PREFFIX):
                    content = Content(MAPPVIEW_PATH + '\\' + confPageVisuId + '\\pages\\AreaContents\\' + confContentId + CONTENT_SUFFIX)
                else:
                    content = Content(pageDir + confContentId + CONTENT_SUFFIX)

                page.contentDict[confContentAreaId] = content
                content.width = page.layout.areaList[page.layout.getAreaIndexByName(confContentAreaId)].width
                content.height = page.layout.areaList[page.layout.getAreaIndexByName(confContentAreaId)].height
                confDataBinding = confContent.find('dataBinding')
                confDataBindingId = confDataBinding.get('id')
                confEventBinding = confContent.find('eventBinding')
                confEventBindingId = confEventBinding.get('id')
                confTmxFile = confContent.find('tmxFile')
                confTmxFileId = confTmxFile.get('id')
                # set dataBinding
                if confDataBindingId.startswith(GLOBAL_CONTENT_PREFFIX):
                    content.dataBinding = DataBinding(PROJECT_ROOT_PATH + '\\Physical\\Config1\\X20CP1586\\mappView\\' + confPageVisuId + '\\GlobalBinding\\' + confContentId + '\\' + confDataBindingId + DATA_BINDING_SUFFIX)
                else:
                    content.dataBinding = DataBinding(PROJECT_ROOT_PATH + '\\Physical\\Config1\\X20CP1586\\mappView\\' + confPageVisuId + '\\' + confPageId + '\\' + confContentId + '\\' + confDataBindingId + DATA_BINDING_SUFFIX)
                # set eventBinding
                if confEventBindingId.startswith(GLOBAL_CONTENT_PREFFIX):
                    content.eventBinding = EventBinding(PROJECT_ROOT_PATH + '\\Physical\\Config1\\X20CP1586\\mappView\\' + confPageVisuId + '\\GlobalBinding\\' + confContentId + '\\' + confEventBindingId + EVENT_BINDING_SUFFIX)
                else:
                    content.eventBinding = EventBinding(PROJECT_ROOT_PATH + '\\Physical\\Config1\\X20CP1586\\mappView\\' + confPageVisuId + '\\' + confPageId + '\\' + confContentId + '\\' + confEventBindingId + EVENT_BINDING_SUFFIX)
                
                # set tmx file
                if confTmxFileId.startswith(GLOBAL_CONTENT_PREFFIX):
                    content.tmxFile = TmxFile(MAPPVIEW_PATH + '\\' + confPageVisuId + '\\Resources\\Texts\\GlobalTexts\\' + confTmxFileId + TEXT_FILE_SUFFIX)
                else:
                    content.tmxFile = TmxFile(MAPPVIEW_PATH + '\\' + confPageVisuId + '\\Resources\\Texts\\' + confPageId + '\\' + confTmxFileId + TEXT_FILE_SUFFIX)

                self.contentList.append(content)
            self.pageList.append(page)

    def updateConfig(self):

        configurationTree = self.xmlTree.getroot()
        # Update script settings
        configurationTree.find('.//script//settings//packageWatcher').set('allow', str(self.allowPackageWatcher))
        configurationTree.find('.//script//settings//textConfigWatcher').set('allow', str(self.allowTextConfigWatcher))
        configurationTree.find('.//script//settings//configPath').set('path', self.configPath)

    def createXmlTree(self):
        configXmlTree = (
            E.configuration(
                E.script(
                    E.settings(
                        E.packageWatcher(allow=str(self.allowPackageWatcher)),
                        E.textConfigWatcher(allow=str(self.allowTextConfigWatcher)),
                        E.configPath(path=self.configPath)))))
        self.xmlTree = etree.ElementTree(configXmlTree)
