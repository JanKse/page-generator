from directory import Directory
from pathlib import Path
from constants import PACKAGE_DEFAULT_NAME, PACKAGE_INGORE_DIRS, PACKAGE_SUFFIX, PROGRAM_PACKAGE_TYPE, PROJECT_ROOT_PATH
from packageSystem.package import Package


class PackageSystem():
    packages: set[Package]

    def __init__(self) -> None:
        self.packages = set()

    def getPackages(self, path: str) -> None:
        """ Get all .pkg paths of project directory where are neccesery.
            If .pkg file doesn't exists of directory, create it
        """
        rootPath = Path(path)
        for file in rootPath.iterdir():
            if file.is_dir():
                dir = Directory(file)
                if (file.name in PACKAGE_INGORE_DIRS) or (dir.getPackageType() == PROGRAM_PACKAGE_TYPE):
                    continue
                self.getPackages(file)
            if file.is_file():
                if str(file.parent) == PROJECT_ROOT_PATH:
                    continue
                dir = Directory(file.parent)
                if dir.containsSuffix(PACKAGE_SUFFIX):
                    if file.suffix == PACKAGE_SUFFIX:
                        self.packages.add(Package(str(file)))
                else:
                    self.packages.add(Package(str(file.parent) + '\\' + PACKAGE_DEFAULT_NAME))

    def packageWatcher(self) -> None:
        """Whatching for changes of project file system"""
        self.getPackages(PROJECT_ROOT_PATH)
        for package in self.packages:
            if package.filePath.is_file():
                package.updateXmlTree()
            else:
                package.createXmlTree()
            package.saveFile()
