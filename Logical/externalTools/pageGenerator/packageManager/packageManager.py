from directory import Directory
from pathlib import Path
from constants import DATA_OBJECT_PACKAGE_TYPE, PACKAGE_DEFAULT_NAME, PACKAGE_INGORE_DIRS, PACKAGE_SUFFIX, PROGRAM_PACKAGE_TYPE, PROJECT_ROOT_PATH
from packageManager.package import Package


class PackageManager():
    packageSet: set[Package]

    def __init__(self) -> None:
        self.packageSet = set()

    def getPackages(self, path: str) -> None:
        """ Get all .pkg paths of project directory where are neccesery.
            If .pkg file doesn't exists of directory, create it
        """
        rootPath = Path(path)
        for file in rootPath.iterdir():
            if file.is_dir():
                dir = Directory(file)
                if (file.name in PACKAGE_INGORE_DIRS) or (dir.getPackageType() == PROGRAM_PACKAGE_TYPE) or (dir.getPackageType() == DATA_OBJECT_PACKAGE_TYPE):
                    continue
                if dir.containsSuffix(PACKAGE_SUFFIX):
                    dirPath = Path(file)
                    for dirFile in dirPath.iterdir():
                        if dirFile.suffix == PACKAGE_SUFFIX:
                            self.packageSet.add(Package(str(dirFile)))
                else:
                    self.packageSet.add(Package(str(file) + '\\' + PACKAGE_DEFAULT_NAME))
                self.getPackages(file)

    def packageWatcher(self) -> None:
        """Whatching for changes of project file system"""
        self.getPackages(PROJECT_ROOT_PATH)
        for package in self.packageSet:
            if package.filePath.is_file():
                package.updateXmlTree()
            else:
                package.createXmlTree()
            package.saveFile()
