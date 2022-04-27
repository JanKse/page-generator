from directory import Directory
from pathlib import Path
from lxml import etree
from lxml.builder import E
from constants import AS_ELEMENT, DATA_OBJECT_PACKAGE_TYPE, PACKAGE_OBJECT_DATA_OBJECT_TYPE, PACKAGE_OBJECT_DIRECTORY_TYPE, PACKAGE_OBJECT_FILE_TYPE, PACKAGE_SUFFIX
from packageManager.packageObject import PackageObject
from xmlFile import XmlFile


class Package(XmlFile):
    packageObjectList: list[PackageObject]
    packageType: str

    def __init__(self, filePath) -> None:
        super().__init__(filePath)
        self.packageObjectList = []
        self.packageType = Directory(self.dirName).getPackageType()

    def getObjects(self) -> None:
        """Get objects (files) list of directory"""
        try:
            dirPath = Path(self.dirName)
            fileType = ''
            for file in dirPath.iterdir():
                if file.suffix == PACKAGE_SUFFIX:
                    continue
                if file.is_file():
                    fileType = PACKAGE_OBJECT_FILE_TYPE
                if file.is_dir():
                    dir = Directory(str(dirPath))
                    if dir.getPackageType() == DATA_OBJECT_PACKAGE_TYPE:
                        fileType = PACKAGE_OBJECT_DATA_OBJECT_TYPE
                    else:
                        fileType = PACKAGE_OBJECT_DIRECTORY_TYPE
                self.packageObjectList.append(PackageObject(file.name, fileType))
        except FileNotFoundError as err:
            print(err)

    def getIndexByName(self, name: str) -> int:
        """Get object index (file) by name"""
        for i, package in enumerate(self.packageObjectList):
            if package.name == name:
                return i
        return -1

    def updateXmlTree(self, printChanges: bool = False) -> None:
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
        dirObjects = {object.name for object in self.packageObjectList}

        allObjects = set(packageObjects | dirObjects)
        i, j = 0, 0
        for object in allObjects:
            if object in dirObjects:
                if object in packageObjects:
                    continue
                etree.SubElement(objectsE, 'Object', Type=self.packageObjectList[self.getIndexByName(object)].type).text = object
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
                E.Objects(*[E.Object(object.name, Type=object.type) for object in self.packageObjectList]), xmlns="http://br-automation.co.at/AS/Package"))
        packageTree.addprevious(AS_ELEMENT)

        if self.packageType != '':
            packageTree.set('SubType', self.packageType)
            packageTree.set('PackageType', self.packageType)
        self.xmlTree = etree.ElementTree(packageTree)
