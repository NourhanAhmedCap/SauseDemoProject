from pages.LoginPage import LoginPage
from pages.DashBoard import DashBoard
from pages.BasePage import BasePage
from pages.Menu import Menu

from methods.BasicsMethods import BasicsMethods
from methods.Assertion import Assertion


class Pages:
    def __init__(self, page):
        # Page objects
        self.login = LoginPage(page)
        self.base = BasePage(page)
        self.dashboard = DashBoard(page)
        self.menu = Menu(page)
        self.basics = BasicsMethods(page)
        self.assertions = Assertion(page)

def init_pages(page):
    return Pages(page)