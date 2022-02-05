from pathlib import Path
from constants import PROGRAM_SUFFIX


class Directory():

    @staticmethod
    def hasSuffix(filePath: str, suffix: str, printMsg=False) -> bool:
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

    @staticmethod
    def isProgramPackage(path: str) -> bool:
        """ Check if directory contains file with suffix .prg,
            if yes it is program package
        """
        return Directory.hasSuffix(path, PROGRAM_SUFFIX)