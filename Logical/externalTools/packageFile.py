from pathlib import Path
from lxml.builder import E
from lxml import etree


class PackageFile():

    fileName: str = 'Package.pkg'
    filePath: Path

    def __init__(self, filePath):
        self.filePath = Path(filePath)

    def createPackageFile(self):
        try:
            packageElement = etree.ProcessingInstruction('AutomationStudio', 'FileVersion="4.9"')
            packageXmlScheme = (
                E.Package(
                    E.Objects(), xmlns="http://br-automation.co.at/AS/Package"))

            packageXmlScheme.addprevious(packageElement)
            fileNames = list(self.filePath.glob('*'))

            for fileName in fileNames:
                if fileName.name != 'Package.pkg':
                    type = 'File' if fileName.is_file() else 'Package'
                    etree.SubElement(packageXmlScheme[0], "Object", Type=type).text = fileName.name

            tree = etree.ElementTree(packageXmlScheme)
            with open(self.filePath / self.fileName, 'wb') as PackageFile:
                tree.write(PackageFile, encoding="utf-8", xml_declaration=True, pretty_print=True)

        except FileNotFoundError:
            print('No such file or directory:', str(self.filePath) + '\\' + self.fileName)
