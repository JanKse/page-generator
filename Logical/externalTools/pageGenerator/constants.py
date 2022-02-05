''' Project constants '''
from lxml import etree
from textSystem.language import Language

AS_ELEMENT = etree.ProcessingInstruction('AutomationStudio', 'FileVersion="4.9"')

LANGUAGES = [Language('en', 'English', 'English', True),
             Language('cs', 'Czech', 'čeština', False),
             Language('de', 'German', 'Deutsch', False)]

MAPPVIEW_PATH = '..\\..\\mappView'
PROJECT_ROOT_PATH = '..\\..\\..'
PROGRAM_SUFFIX = '.prg'
PACKAGE_SUFFIX = '.pkg'
TEXT_FILE_SUFFIX = '.tmx'
PACKAGE_DEFAULT_NAME = 'Package.pkg'
PACKAGE_INGORE_DIRS = {'Temp', 'Diagnosis', 'Binaries', 'as', '.git', '__pycache__', '.vscode', '.obsidian', 'Libraries'}