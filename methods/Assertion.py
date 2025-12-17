from playwright.sync_api import Page, expect


class Assertion:
    def __init__(self, page):
        self.page = page


    def AssertVisible(self, Locator:str ):
        expect(self.page.locator(Locator)).to_be_visible()

    def AsserttohavenamewithFilter(self, items_locator, filter_text: str):
        expect(self.page.locator(items_locator).filter(has_text=filter_text)).to_be_visible()

    def AssetHaveCount(self, Locator:str, count):
            expect(self.page.locator(Locator)).to_have_count(count)
    def AssetHasValue(self, Locator:str, text):
            expect(self.page.locator(Locator)).to_contain_text(text)

    