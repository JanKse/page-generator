from packageSystem.packageObject import PackageObject
from xmlFile import XmlFile


class Package(XmlFile):
    packageObjects: list[PackageObject]

    def __init__(self, filePath):
        super().__init__(filePath)
        self.PackageObject = []
    
    def getObjects(self):
        # [ ] TODO getObject() method
        pass

    def __getIndexByName(self):
        # [ ] TODO getIndexByName() method
        pass

    def updateXmlTree(self):
        # [ ] TODO updateXmlTree() method
        pass

    def createXmlTree(self):
        # [ ] TODO createXmlTree() method
        pass