# from alarms.alarmCnfFile import mpAlarmXCoreFile
# from alarms.alarmExcelParser import AlarmExcelParserf
from textConfigFile import TextConfigFile


def main():
    textConfigFile = TextConfigFile("TC.textconfig")
    tmxFile = textConfigFile.getTmxFiles('..\\ASProject\\Logical\\mappView\\Resources\\Texts\\**\\', tmxFormat=True)
    textConfigFile.createXmlScheme(tmxFile)


if __name__ == '__main__':
    main()
