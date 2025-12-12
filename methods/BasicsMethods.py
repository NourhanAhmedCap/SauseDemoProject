from playwright.sync_api import Page


class BasicsMethods:
    def __init__(self, page: Page):
         self.page = page

    def clickwithid(self, Locator:str ):
        self.page.locator(Locator).click()
