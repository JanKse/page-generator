from pathlib import Path
from constants import PACKAGE_DEFAULT_NAME, PACKAGE_INGORE_DIRS, PACKAGE_SUFFIX, PROGRAM_SUFFIX, PROJECT_ROOT_PATH
from packageSystem.package import Package
from xmlFile import XmlFile


class PackageSystem():
    packages: set[Package]

    def __init__(self):
        self.packages = set()

    def isProgramPackage(self, path: str):
        return XmlFile.dirHasSuffix(path, PROGRAM_SUFFIX)

    def getPackages(self, path: str):
        # [ ] TODO getPackagePaths()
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

    def packageWatcher(self):  
        # [ ] TODO packageWatcher()
        self.getPackages(PROJECT_ROOT_PATH)

        for package in self.packages:
            if package.fileExists():
                pass
                # package.updateXmlTree()
            else:
                pass
                # package.createXmlTree()
            # package.saveFile()
