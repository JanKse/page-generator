from pathlib import Path
from constants import PACKAGE_DEFAULT_NAME, PACKAGE_INGORE_DIRS, PACKAGE_SUFFIX, PROGRAM_SUFFIX, PROJECT_ROOT_PATH
from packageSystem.package import Package
from xmlFile import XmlFile
from lxml import etree


class PackageSystem():
    packages: set[Package]

    def __init__(self) -> None:
        self.packages = set()

    def isProgramPackage(self, path: str) -> bool:
        return XmlFile.dirHasSuffix(path, PROGRAM_SUFFIX)

    def getPackages(self, path: str) -> None:
        rootPath = Path(path)
        for file in rootPath.iterdir():
            if file.is_dir():
                if (file.name not in PACKAGE_INGORE_DIRS) and (not self.isProgramPackage(file)):
                    self.getPackages(file)
            if file.is_file() and str(file.parent) != PROJECT_ROOT_PATH:
                if XmlFile.dirHasSuffix(file.parent, PACKAGE_SUFFIX):
                    if file.suffix == PACKAGE_SUFFIX:
                        self.packages.add(Package(str(file)))
                else:
                    self.packages.add(Package(str(file.parent) + '\\' + PACKAGE_DEFAULT_NAME))

    def packageWatcher(self) -> None: 
        self.getPackages(PROJECT_ROOT_PATH)

        for package in self.packages:
            if package.fileExists():
                package.updateXmlTree()
            else:
                package.createXmlTree()
            package.saveFile()
