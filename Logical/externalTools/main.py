from textSystem.textConfig import TextConfig
from textSystem.projectLanguages import ProjectLanguages


def main():
    textConfigFile = TextConfig('TC', '')
    ProjectLanguagesFile = ProjectLanguages('Test', '')
    ProjectLanguagesFile.getLanguages()
    ProjectLanguagesFile.createXmlTree()
    ProjectLanguagesFile.saveFile()

    if textConfigFile.fileExists():
        textConfigFile.updateFile()
    else:
        textConfigFile.createXmlTree()
        textConfigFile.saveFile()


if __name__ == '__main__':
    main()
