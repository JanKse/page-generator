from constants import PROJECT_ROOT_PATH
from packageSystem.packageSystem import PackageSystem
from pageSystem.pageSystem import PageSystem
from textSystem.textConfig import TextConfig
from configFile.configFile import ConfigFile


def main():
    configFile = ConfigFile('config\\config.xml')
    configFile.loadXmlFile()
    configFile.objectify()

    pageSystem = PageSystem(configFile.pageList, configFile.contentList)
    pageSystem.createPages()
    pageSystem.createContents()
    pageSystem.createDataBindings()
    pageSystem.createEventBindings()
    pageSystem.createTmxFiles()
    pageSystem.visFileWatcher(PROJECT_ROOT_PATH + '\\Physical\\Config1\\X20CP1586\\mappView\\visualization\\visualization.vis')

    textConfiFile = TextConfig('..\\..\\..\\Physical\\Config1\\X20CP1586\\TextSystem\\TC.textconfig')
    packageSystem = PackageSystem()

    if configFile.allowTextConfigWatcher:
        textConfiFile.textConfigWatcher(printChanges=True)
    if configFile.allowPackageWatcher:
        packageSystem.packageWatcher()


if __name__ == '__main__':
    main()
