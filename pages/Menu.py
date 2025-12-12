
from playwright.sync_api import Page, expect

class Menu:
    AllItems = "#inventory_sidebar_link"
    About = "#about_sidebar_link"
    LogOut = "#logout_sidebar_link"
    Reset = "#reset_sidebar_link"

    def __init__(self, page: Page):
        self.page = page