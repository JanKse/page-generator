from directory import Directory
from pathlib import Path
from lxml import etree
from lxml.builder import E
from constants import AS_ELEMENT, CONTENT_SUFFIX, PACKAGE_SUFFIX, PAGE_SUFFIX
from packageSystem.packageObject import PackageObject
from xmlFile import XmlFile


class Package(XmlFile):
    packageObjects: list[PackageObject]
    packageType: str

    def __init__(self, filePath) -> None:
        super().__init__(filePath)
        self.packageObjects = []
        self.packageType = ''

    def getObjects(self) ->None:
        """Get list of objects (files) of directory"""
        try:
            dirPath = Path(self.dirName)
            for file in dirPath.iterdir():
                if file.suffix == PACKAGE_SUFFIX:
                    continue
                fileType = 'File' if file.is_file() else 'Package'
                self.packageObjects.append(PackageObject(file.name, fileType))
        except FileNotFoundError as err:
            print(err)

    def __isPagePackage(self) -> bool:
        packageDir = Directory()
        if packageDir.containsSuffix(self.dirName, PAGE_SUFFIX):
            self.packageType = 'PagePackage'
            return True
        return False

    def __isAreaContentPackage(self) -> bool:
        packageDir = Directory()
        if packageDir.containsSuffix(self.dirName, CONTENT_SUFFIX) and not packageDir.containsSuffix(self.dirName, PAGE_SUFFIX):
            self.packageType = 'AreaContentsPackage'
            return True
        return False

    def __getIndexByName(self, name: str) -> int:
        """Get index of objects (files) list of directory"""
        for i, package in enumerate(self.packageObjects):
            if package.name == name:
                return i
        return -1

    def updateXmlTree(self, printChanges: bool = False) ->None:
        """Update xml tree If the contents of the directory change"""
        # load xml data/tree from file
        self.loadXmlFile()
        if self.xmlTree is None:
            self.createXmlTree()
            return

        xmlTree = self.xmlTree.getroot()
        objectsE = xmlTree[0]
        packageObjects = {object.text for object in objectsE}

        # load files as object from directory
        self.getObjects()
        dirObjects = {object.name for object in self.packageObjects}

        allObjects = set(packageObjects | dirObjects)
        i, j = 0, 0
        for object in allObjects:
            if object in dirObjects:
                if object in packageObjects:
                    continue
                etree.SubElement(objectsE, 'Object', Type=self.packageObjects[self.__getIndexByName(object)].type).text = object
                i += 1
            else:
                objs = objectsE.xpath('*[contains(text(),"' + object + '")]')
                [objectsE.remove(obj) for obj in objs]
                j += 1

        if printChanges:
            if i > 0 or j > 0:
                print('-' * 20)
                print(f'{self.filePath} : added {i} records | removed {j} records')
        self.xmlTree = etree.ElementTree(xmlTree)

    def createXmlTree(self) -> None:
        """Create xml tree for .pkg file"""
        self.getObjects()
        packageTree = (
            E.Package(
                E.Objects(), xmlns="http://br-automation.co.at/AS/Package"))
        packageTree.addprevious(AS_ELEMENT)
        if self.__isPagePackage():
            packageTree.set('SubType', self.packageType)
            packageTree.set('PackageType', self.packageType)

        if self.__isAreaContentPackage():
            packageTree.set('SubType', self.packageType)
            packageTree.set('PackageType', self.packageType)

        objectsE = packageTree[0]

        for object in self.packageObjects:
            etree.SubElement(objectsE, 'Object', Type=object.type).text = object.name
        self.xmlTree = etree.ElementTree(packageTree)
