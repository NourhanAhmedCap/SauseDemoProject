
from playwright.sync_api import Page, expect
from methods.BasicsMethods import BasicsMethods
from methods.Assertion import Assertion


class CheckoutPage(Assertion, BasicsMethods):

    Cancel = "#cancel"
    Conitinue ="#continue"
    Firstname="#first-name"
    Lastname = "#last-name"
    AdressZip ="#postal-code"
    Finish = "#finish"
    CompleteHeaderMsg = ".complete-header"
    CompleteTextMsg = ".complete-text"

    def __init__(self, page):
        super().__init__(page)

