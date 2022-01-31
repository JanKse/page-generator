from textSystem.textConfig import TextConfig
from textSystem.projectLanguages import ProjectLanguages


def main():
    textConfigFile = TextConfig('TC.textconfig', '')
    ProjectLanguagesFile = ProjectLanguages('Test.language', '')
    ProjectLanguagesFile.getLanguages()
    ProjectLanguagesFile.createXmlTree()
    ProjectLanguagesFile.saveFile()

    if textConfigFile.fileExists():
        textConfigFile.updateTmxPaths()
    else:
        textConfigFile.createXmlTree()
        textConfigFile.saveFile()


if __name__ == '__main__':
    main()
