from dataclasses import dataclass


class PackageObject():
    name: str
    type: str
    decs: str

    def __init__(self, name: str, type: str, desc: str = '') -> None:
        self.name = name
        self.type = type
        self.desc = desc