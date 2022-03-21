from dataclasses import dataclass


@dataclass
class PackageObject():
    name: str
    type: str

    def __init__(self, name: str, type: str):
        self.name = ''
        self.type = ''
    
    def getType():
        pass