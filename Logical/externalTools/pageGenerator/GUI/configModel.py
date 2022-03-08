from PySide6.QtGui import QStandardItemModel

from pageSystem.page import Page

class ConfigModel():

    def __init__(self):
        self.allowPkgWatcher = False
        self.allowTextConfifWatcher = False
        self.projectConfigPath = ''
        self.pages = QStandardItemModel()
        

# class PageModel(QStandardItemModel):
#
 #   def __init__(self):
 #           super(PageModel, self).__init__()
 #           self.allowPkgWatcher = False
 #           self.allowTextConfifWatcher = False
 #           self.projectConfigPath = ''