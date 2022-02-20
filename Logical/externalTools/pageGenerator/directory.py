from pathlib import Path
from constants import PROGRAM_SUFFIX


class Directory():

    def containsSuffix(self, filePath: str, suffix: str, printMsg=False) -> bool:
        """Check if directory contains any file with certain suffix"""
        try:
            filePath = Path(filePath)
            for file in filePath.iterdir():
                if file.suffix == suffix:
                    return True
            if printMsg:
                print(f'File with suffix {suffix} doesn\'t exists in directory: {filePath}')
            return False
        except FileNotFoundError as err:
            print(err)

    def dirExists(self, path: str) -> bool:
        try:
            dirPath = Path(path)
            return dirPath.is_dir()
        except FileNotFoundError as err:
            print(err)

    def createDir(self, path: str) -> None:
        try:
            dirPath = Path(path)
            dirPath.mkdir()
        except FileNotFoundError as err:
            print(err)

    def isProgramPackage(self, path: str) -> bool:
        """ Check if directory contains file with suffix .prg,
            if yes it is program package
        """
        return self.containsSuffix(path, PROGRAM_SUFFIX)