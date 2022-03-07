''' Project constants '''
from lxml import etree
from textSystem.language import Language

AS_ELEMENT = etree.ProcessingInstruction('AutomationStudio', 'FileVersion="4.9"')

LANGUAGES = [Language('en', 'English', 'English', True),
             Language('cs', 'Czech', 'čeština', False),
             Language('de', 'German', 'Deutsch', False)]

MAPPVIEW_PATH = '..\\..\\mappView'
PROJECT_ROOT_PATH = '..\\..\\..'
# file suffixes
PROGRAM_SUFFIX = '.prg'
PACKAGE_SUFFIX = '.pkg'
TEXT_FILE_SUFFIX = '.tmx'
PACKAGE_DEFAULT_NAME = 'Package.pkg'
PAGE_SUFFIX = '.page'
CONTENT_SUFFIX = '.content'
LAYOUT_SUFFIX = '.layout'
DATA_BINDING_SUFFIX = '.binding'
EVENT_BINDING_SUFFIX = '.eventbinding'

GLOBAL_CONTENT_PREFFIX = 'Global'
PACKAGE_INGORE_DIRS = {'Temp', 'Diagnosis', 'Binaries', 'as', '.git', '__pycache__', '.vscode', '.obsidian', 'Libraries'}

# package types
PROGRAM_PACKAGE_TYPE = 'Program'
AREA_CONTENT_PACKAGE_TYPE = 'AreaContentsPackage'
PAGE_PACKAGE_TYPE = 'PagePackage'

# Versions
TMX_VERSION = '1.4'
TMX_CREATION_TOOL_VERSION = '4.2'
TMX_NOTE = 'Change the empty value of the following prop-element to the namespace where this text module should be located within the logical structure of your texts (e.g.: MyTexts/Alarms)'
