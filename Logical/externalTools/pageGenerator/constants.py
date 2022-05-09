''' Project constants '''
from lxml import etree
from textManager.language import Language
from PySide6.QtGui import QStandardItem
from pathlib import Path
import PySide6.QtCore as QtCore

AS_ELEMENT = etree.ProcessingInstruction('AutomationStudio', 'FileVersion="4.9"')

LANGUAGES = [Language('en', 'English', 'English', True),
             Language('cs', 'CzAAech', 'čeština', False),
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
LAYOUT_SUFFIX = '.layout'
GLOBAL_CONTENT_PREFFIX = 'Global'
GLOBAL_BINDING_DICT_NAME = 'GlobalBinding'
DEFAULT_TEXT_CONFIG_FILE = 'TC.textconfig'
TEXT_FILE_NAME_SUFFIX = 'Texts'
VIS_FILE_SUFFIX = '.vis'

PACKAGE_INGORE_DIRS = {'Temp', 'Diagnosis', 'Binaries', 'as', '.git', '__pycache__', '.vscode', '.obsidian', 'Libraries', 'Motion', 'SafeLOGIC-1', '.venv'}
DATA_OBJECT_SUFFIX = {'.apt', '.ax', '.ett', '.dat', '.dob'}
# package types
PROGRAM_PACKAGE_TYPE = 'Program'
AREA_CONTENT_PACKAGE_TYPE = 'AreaContentsPackage'
PAGE_PACKAGE_TYPE = 'PagePackage'
VISU_PACKAGE_TYPE = 'VisualizationPackage'
DATA_OBJECT_PACKAGE_TYPE = 'DataObject'
PACKAGE_OBJECT_FILE_TYPE = 'File'
PACKAGE_OBJECT_DATA_OBJECT_TYPE = 'DataObject'
PACKAGE_OBJECT_DIRECTORY_TYPE = 'Package'
# Versions
TMX_VERSION = '1.4'
TMX_CREATION_TOOL_VERSION = '4.2'
TMX_NOTE = 'Change the empty value of the following prop-element to the namespace where this text module should be located within the logical structure of your texts (e.g.: MyTexts/Alarms)'


PAGE_TYPE = QStandardItem.UserType + 0
CONTENT_TYPE = QStandardItem.UserType + 1
CONTENT_AREA_TYPE = QStandardItem.UserType + 2
PAGE_ROLE = QtCore.Qt.UserRole + 0
CONTENT_AREA_ROLE = QtCore.Qt.UserRole + 2
CONTENT_AREA_LIST_ROLE = QtCore.Qt.UserRole + 3
CONTENT_ROLE = QtCore.Qt.UserRole + 1
TYPE_ROLE = QtCore.Qt.UserRole + 1000
