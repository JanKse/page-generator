from packageSystem.packageObject import PackageObject
from xmlFile import XmlFile


class Package(XmlFile):
    packageObjects: list[PackageObject]

    def __init__(self, filePath):
        super().__init__(filePath)
        self.PackageObject = []