
from packageSystem.package import Package


class PackageSystem():
    packages: list[Package]

    def __init__(self):
        self.packages = []