from pages.pages_setup import init_pages
import allure
from methods.decorators import pw_artifacts
@pw_artifacts(trace=True, video=True, screenshot_on_fail=True)

def test_valid_login (config, test_data, page_max_Chromium):
    page = page_max_Chromium
    pages = init_pages(page)
    user = test_data["login"]["valid_user"]
    with allure.step("Open Swag Labs"):
        pages.login.open(config["base_url"])
    with allure.step("Login with valid credentials"):    
        pages.login.login(username=user["username"],password=user["password"])
    with allure.step("Verify dashboard is visible"):
        pages.dashboard.AssertDashboardVisible()
    with allure.step("Click on Menu and Log out"):
        pages.basics.clickwithid( pages.dashboard.Menu)
        pages.basics.clickwithid( pages.menu.LogOut)

    
def test_allmenueitemsPresent (config, test_data, page_max_Chromium):
    page = page_max_Chromium
    pages = init_pages(page)
    user = test_data["login"]["valid_user"]
    with allure.step("Open Swag Labs"):
        pages.login.open(config["base_url"]) 
    with allure.step("Login with valid credentials"):
        pages.login.login(username=user["username"], password=user["password"])
    with allure.step("Verify dashboard is visible"):
        pages.dashboard.AssertDashboardVisible()
    with allure.step("Click on Menu"):
        pages.basics.clickwithid( pages.dashboard.Menu)
    with allure.step("Verify All Items is present"):
        pages.assertions.AssertVisible( pages.menu.AllItems)
    with allure.step("Verify About is present"):
        pages. assertions.AssertVisible( pages.menu.About)
    with allure.step("Verify Log out is present"):
        pages. assertions.AssertVisible( pages.menu.LogOut)
    with allure.step("Verify Reset is present"):
        pages.assertions.AssertVisible( pages.menu.Reset)
    with allure.step("Log Out"):
        pages.basics.clickwithid( pages.menu.LogOut)


def test_DashboardElemnets(config, test_data, page_max_Chromium):
    page = page_max_Chromium
    pages= init_pages(page)
    user = test_data["login"]["valid_user"]
    with allure.step("Open Swag Labs"):
        pages.login.open(config["base_url"])
    with allure.step("Login with valid credentials"):
        pages.login.login(username=user["username"], password=user["password"])
    with allure.step("Verify that Cart is present"):
        pages.assertions.AssertVisible(pages.dashboard.Cart)
    with allure.step("Verify that Filter is present"):
        pages.assertions.AssertVisible(pages.dashboard.Filter)
    with allure.step("Click on Filter"):
        pages.basics.clickwithid(pages.dashboard.Filter)
    with allure.step("Verify that 'Name (A to Z' Filter is present"):
        pages.assertions.AsserttohavenamewithFilter(pages.dashboard.Filter, "Name (A to Z)")
    with allure.step("Verify that 'Name (Z to A)' Filter is present"):
        pages.assertions.AsserttohavenamewithFilter(pages.dashboard.Filter, "Name (Z to A)")
    with allure.step("Verify that 'Price (low to high' Filter is present"):
        pages.assertions.AsserttohavenamewithFilter(pages.dashboard.Filter, "Price (low to high)")
    with allure.step("Verify that 'Price (high to low)' Filter is present"):
        pages.assertions.AsserttohavenamewithFilter(pages.dashboard.Filter, "Price (high to low)")
    with allure.step("Log Out"):
        pages.basics.clickwithid( pages.dashboard.Menu)
        pages.basics.clickwithid( pages.menu.LogOut)

def test_CountOfItems(config, test_data, page_max_Chromium):
    page = page_max_Chromium
    pages = init_pages(page)
    user = test_data["login"]["valid_user"]
    with allure.step("Open Swag Labs"):
        pages.login.open(config["base_url"])
    with allure.step("Login with valid credentials"):
        pages.login.login(username=user["username"], password=user["password"]) 
    with allure.step("Verify that there are 6 Products are present"):
        pages.assertions.AssetHaveCount(pages.dashboard.Items,6)
    with allure.step("Log Out"):
        pages.basics.clickwithid( pages.dashboard.Menu)
        pages.basics.clickwithid( pages.menu.LogOut)



def test_NameOfItems(config, test_data, page_max_Chromium):
    page = page_max_Chromium
    pages = init_pages(page)
    user = test_data["login"]["valid_user"]
    Items = test_data["products"]["items"]
    with allure.step("Open Swag Labs"):
        pages.login.open(config["base_url"])   
    with allure.step("Login with valid credentials"): 
        pages.login.login(username=user["username"], password=user["password"])    
    with allure.step("Verify that Product 'Sauce Labs Backpack' is present"):
        pages.assertions.AsserttohavenamewithFilter(pages.dashboard.Items, Items["ItemBag"])
    with allure.step("Verify that Product 'Sauce Labs Bike Light' is present"):
        pages.assertions.AsserttohavenamewithFilter(pages.dashboard.Items, Items["ItemBike"])
    with allure.step("Verify that Product 'Sauce Labs Bolt T-Shirt' is present"):
        pages.assertions.AsserttohavenamewithFilter(pages.dashboard.Items, Items["ItemTShirt"])
    with allure.step("Verify that Product 'Sauce Labs Fleece Jacket' is present"):
        pages.assertions.AsserttohavenamewithFilter(pages.dashboard.Items, Items["ItemJacket"])
    with allure.step("Verify that Product 'Sauce Labs Onesie' is present"):
        pages.assertions.AsserttohavenamewithFilter(pages.dashboard.Items, Items["ItemOnesie"])
    with allure.step("Verify that Product 'Test.allTheThings() T-Shirt (Red)' is present"):
        pages.assertions.AsserttohavenamewithFilter(pages.dashboard.Items, Items["Item1TshirtRed"])
    with allure.step("Log Out"):
        pages.basics.clickwithid( pages.dashboard.Menu)
        pages.basics.clickwithid( pages.menu.LogOut)

def test_SocialMediaConected(config, test_data, page_max_Chromium):
    page= page_max_Chromium
    pages= init_pages(page)
    user = test_data["login"]["valid_user"]
    with allure.step("Open Swag Labs"):
        pages.login.open(config["base_url"])
    with allure.step("Login with valid credentials"): 
        pages.login.login(username=user["username"], password=user["password"])
    with allure.step("Verify that TweeterIcon is present"):
        pages.assertions.AssertVisible(pages.dashboard.Tweeter)
    with allure.step("Verify that FaceBookIcon is present"):
        pages.assertions.AssertVisible(pages.dashboard.FB)
    with allure.step("Verify that LinkedinIcon is present"):
        pages.assertions.AssertVisible(pages.dashboard.Linkedin)
    with allure.step("Verify that Footer has correct Value"):
        pages.assertions.AssetHasValue(pages.dashboard.Footer,"© 2025 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy")

        
