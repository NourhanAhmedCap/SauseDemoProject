
from playwright.sync_api import Page, expect
from methods.BasicsMethods import BasicsMethods
from methods.Assertion import Assertion
import re

class CartPage(BasicsMethods, Assertion):
    Items = ".cart_item"
    Quantity = '.cart_quantity'
    Price = ".inventory_item_price"
    Description = ".inventory_item_desc"
    ContinueShoppingButn = "#continue-shopping"
    CheckOut ="#checkout"
  
    def __init__(self, page: Page):
        super().__init__(page)

    def CheckItemsInCart(self, name):
        self.page.locator(self.Items).filter(has_text=name)

    def CheckCartData(self, name, locator,value):
        ItemName=  self.page.locator(self.Items).filter(has_text=name)
        expect (ItemName.locator(locator)).to_have_text(str(value))




