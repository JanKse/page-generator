from textSystem.textConfig import TextConfig


def main():
    textConfigFile = TextConfig('TC', '')

    if textConfigFile.fileExists():
        textConfigFile.updateFile()
    else:
        textConfigFile.createXmlTree()
        textConfigFile.saveFile()


if __name__ == '__main__':
    main()
