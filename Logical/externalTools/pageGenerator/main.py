from packageSystem.packageSystem import PackageSystem
from textSystem.textConfig import TextConfig
from textSystem.projectLanguages import ProjectLanguages


def main():
    packageSystem = PackageSystem()
    packageSystem.packageWatcher()

if __name__ == '__main__':
    main()
