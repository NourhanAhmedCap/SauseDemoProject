
from playwright.sync_api import Page, expect
from methods.BasicsMethods import BasicsMethods
from methods.Assertion import Assertion
import re




class DashBoard(BasicsMethods, Assertion):
    Menu = "#react-burger-menu-btn"
    Items = '.inventory_item'
    Cart = ".shopping_cart_link"
    Filter = ".product_sort_container"
    Tweeter= '.social_twitter'
    FB = '.social_facebook'
    Linkedin = '.social_linkedin'
    Footer= '.footer_copy'
    AddToCarts = '[id*="add-to-cart"]'
    ShopingCart= ".shopping_cart_badge"
    Rmove = '[id*="remove"]'
    
    

    def __init__(self, page: Page):
        super().__init__(page)

    def AssertDashboardVisible(self):
        self.AssertVisible(".app_logo")
    
    def AddToCart(self, number):
        Button = self.page.locator(self.AddToCarts)
        count = Button.count()
        self.page.locator(self.AddToCarts).nth(number).click()

    def VerifyItems(self,count):
        expect(self.page.locator(self.ShopingCart)).to_have_text(count)

    def AddAllItems(self):
        Button = self.page.locator(self.AddToCarts)
        while Button.count() > 0:
            Button.first.click()
    def AddspecificItems(self, itemname):
        self.page.locator(f"[name='{itemname}']").click()
    
    def VerifyRemoveItemsButton(self, count):
       expect(self.page.locator(self.Rmove)).to_have_count(6)