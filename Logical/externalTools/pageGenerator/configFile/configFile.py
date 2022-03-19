from constants import CONTENT_SUFFIX, DATA_BINDING_SUFFIX, EVENT_BINDING_SUFFIX, GLOBAL_BINDING_DICT_NAME, GLOBAL_CONTENT_PREFFIX, MAPPVIEW_PATH, PAGE_SUFFIX, PROJECT_ROOT_PATH, TEXT_FILE_NAME_SUFFIX, TEXT_FILE_SUFFIX
from pageManager.dataBinding import DataBinding
from pageManager.eventBinding import EventBinding
from pageManager.page import Page
from pageManager.pageManager import PageManager
from textManager.tmxFile import TmxFile
from xmlFile import XmlFile
from pageManager.content import Content
from lxml.builder import E
from lxml import etree


class ConfigFile(XmlFile):
    filePath: str
    configPath: str
    allowPackageWatcher: bool
    allowTextConfigWatcher: bool
    pageList: list[Page]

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

        currProjectVis = PageManager.getProjectVis()
        currProjectLayouts = PageManager.getProjectLayouts()
        # get page info and page related contents info
        for confPage in configurationTree.iterfind('.//pages//page'):
            
            confPageLayutId = confPage.get('layoutId')
            confPageVisuId = confPage.get('visuId')
            if confPageVisuId not in currProjectVis:
                print(f'Visualazation with name {confPageVisuId} doesn\'t exists in current AS project')
                continue

            if confPageLayutId not in currProjectLayouts:
                print(f'Layout with name {confPageVisuId} doesn\'t exists in current AS project')
                continue
            # Create list of page objects from config file
            confPageId = confPage.get('id')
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
                    content.dataBinding = DataBinding(self.configPath + '\\mappView\\' + confPageVisuId + '\\' + GLOBAL_BINDING_DICT_NAME + '\\' + confContentId + '\\' + confDataBindingId + DATA_BINDING_SUFFIX)
                else:
                    content.dataBinding = DataBinding(self.configPath + '\\mappView\\' + confPageVisuId + '\\' + confPageId + '\\' + confContentId + '\\' + confDataBindingId + DATA_BINDING_SUFFIX)
                # set eventBinding
                if confEventBindingId.startswith(GLOBAL_CONTENT_PREFFIX):
                    content.eventBinding = EventBinding(self.configPath + '\\mappView\\' + confPageVisuId + '\\' + GLOBAL_BINDING_DICT_NAME + '\\' + confContentId + '\\' + confEventBindingId + EVENT_BINDING_SUFFIX)
                else:
                    content.eventBinding = EventBinding(self.configPath + '\\mappView\\' + confPageVisuId + '\\' + confPageId + '\\' + confContentId + '\\' + confEventBindingId + EVENT_BINDING_SUFFIX)
                
                # set tmx file
                if confTmxFileId.startswith(GLOBAL_CONTENT_PREFFIX):
                    content.tmxFile = TmxFile(MAPPVIEW_PATH + '\\' + confPageVisuId + '\\Resources\\Texts\\GlobalTexts\\' + confTmxFileId + TEXT_FILE_SUFFIX)
                else:
                    content.tmxFile = TmxFile(MAPPVIEW_PATH + '\\' + confPageVisuId + '\\Resources\\Texts\\' + confPageId + TEXT_FILE_NAME_SUFFIX + '\\' + confTmxFileId + TEXT_FILE_SUFFIX)

                page.contentDict[confContentAreaId] = content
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
                        E.configPath(path=self.configPath))),
                E.pages(
                    *[E.page(
                        *[E.content(
                            E.dataBinding(id=content.id + '_binding'),
                            E.eventBinding(id=content.id + '_eventBinding'),
                            E.tmxFile(id=content.id + TEXT_FILE_NAME_SUFFIX),
                            id=content.id, areaId=contentArea) for contentArea, content in page.contentDict.items()],
                    id=page.id, layoutId=page.layoutId, visuId=page.visuId) for page in self.pageList])))
            
        self.xmlTree = etree.ElementTree(configXmlTree)
