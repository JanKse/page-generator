from pathlib import Path
from constants import AREA_CONTENT_PACKAGE_TYPE, DATA_OBJECT_PACKAGE_TYPE, DATA_OBJECT_SUFFIX, PAGE_PACKAGE_TYPE, PROGRAM_PACKAGE_TYPE, PROGRAM_SUFFIX, PAGE_SUFFIX, CONTENT_SUFFIX


class Directory():
    path = Path

    def __init__(self, dirPath: str) -> None:
        try:
            self.path = Path(dirPath)
        except FileNotFoundError as err:
            print(err)

    def containsSuffix(self, suffix: str, printMsg=False) -> bool:
        """Check if directory contains any file with certain suffix"""
        for file in self.path.iterdir():
            if file.suffix == suffix:
                return True
        if printMsg:
            print(f'File with suffix {suffix} doesn\'t exists in directory: {self.dirPath}')
        return False

    def getPackageType(self) -> str:
        """Retrun string represetation of package/directory type"""

        for suffix in DATA_OBJECT_SUFFIX:
            if self.containsSuffix(suffix):
                return DATA_OBJECT_PACKAGE_TYPE
                
        # is page package
        if self.containsSuffix(PAGE_SUFFIX):
            return PAGE_PACKAGE_TYPE
        # directory contains only content
        elif self.containsSuffix(CONTENT_SUFFIX) and not self.containsSuffix(PAGE_SUFFIX):
            return AREA_CONTENT_PACKAGE_TYPE
        # is program package
        elif self.containsSuffix(PROGRAM_SUFFIX):
            return PROGRAM_PACKAGE_TYPE
        else:
            return ''
