
from playwright.sync_api import Page, expect
from methods.BasicsMethods import BasicsMethods
from methods.Assertion import Assertion



class DashBoard(BasicsMethods, Assertion):
    Menu = "#react-burger-menu-btn"
    Items = '.inventory_item'
    Cart = ".shopping_cart_link"
    Filter = ".product_sort_container"
    Tweeter= '.social_twitter'
    FB = '.social_facebook'
    Linkedin = '.social_linkedin'
    Footer= '.footer_copy'
    

    def __init__(self, page: Page):
        super().__init__(page)

    def AssertDashboardVisible(self):
        self.AssertVisible(".app_logo")
