from dataclasses import dataclass


@dataclass
class Language():
    id: str
    name: str
    nativeName: str
    isDesignLanguage: bool
