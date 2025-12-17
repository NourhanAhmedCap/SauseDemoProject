from pages.pages_setup import init_pages
import allure
from methods.decorators import pw_artifacts
@pw_artifacts(trace=True, video=True, screenshot_on_fail=True)

def AddAllItemsandVerifyTheCount (config, test_data, page_max_Chromium):
    page = page_max_Chromium
    pages = init_pages(page)
    user = test_data["login"]["valid_user"]
    with allure.step("Open Swag Labs"):
        pages.login.open(config["base_url"])
    with allure.step("Login with valid credentials"):    
        pages.login.login(username=user["username"],password=user["password"])
    with allure.step("Add All 6 Items"):
        pages.dashboard.AddAllItems()
    with allure.step("Verify all 6 items are aadded to cart"):
        pages.dashboard.VerifyItems("6") 
    with allure.step("Log Out"):
        pages.basics.clickwithid( pages.dashboard.Menu)
        pages.basics.clickwithid( pages.menu.LogOut)

def test_VerifyItemsinCart (config, test_data, page_max_Chromium):
    page = page_max_Chromium
    pages = init_pages(page)
    user = test_data["login"]["valid_user"]
    Items = test_data["products"]["items"]
    with allure.step("Open Swag Labs"):
        pages.login.open(config["base_url"])
    with allure.step("Login with valid credentials"):    
        pages.login.login(username=user["username"],password=user["password"])
    with allure.step("Add All 6 Items"):
        pages.dashboard.AddAllItems()
    with allure.step("Go to Cart "):
        pages.basics.clickwithid(pages.dashboard.ShopingCart)
    with allure.step("Go to Cart and Verify that Sauce Labs Backpack is present"):
        pages.cartpages.CheckItemsInCart(Items["ItemBag"])
        pages.cartpages.CheckCartData(Items["ItemBag"],pages.cartpages.Quantity,"1" )
        pages.cartpages.CheckCartData(Items["ItemBag"],pages.cartpages.Price,"$29.99" )
        pages.cartpages.CheckCartData(Items["ItemBag"],pages.cartpages.Description,"carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection." )
    with allure.step("Go to Cart and Verify that Sauce Labs Bike Light is present"):
        pages.cartpages.CheckItemsInCart(Items["ItemBike"])
        pages.cartpages.CheckCartData(Items["ItemBike"],pages.cartpages.Quantity,"1" )
        pages.cartpages.CheckCartData(Items["ItemBike"],pages.cartpages.Price,"$9.99" )
        pages.cartpages.CheckCartData(Items["ItemBike"],pages.cartpages.Description,"A red light isn't the desired state in testing but it sure helps when riding your bike at night. Water-resistant with 3 lighting modes, 1 AAA battery included." )
    with allure.step("Go to Cart and Verify that Sauce Labs Fleece Jacket is present"):
        pages.cartpages.CheckItemsInCart(Items["ItemJacket"])
        pages.cartpages.CheckCartData(Items["ItemJacket"],pages.cartpages.Quantity,"1" )
        pages.cartpages.CheckCartData(Items["ItemJacket"],pages.cartpages.Price,"$49.99" )
        pages.cartpages.CheckCartData(Items["ItemJacket"],pages.cartpages.Description,"It's not every day that you come across a midweight quarter-zip fleece jacket capable of handling everything from a relaxing day outdoors to a busy day at the office." )
    with allure.step("Go to Cart and Verify that Sauce Labs Bolt T-Shirt is present"):
        pages.cartpages.CheckItemsInCart(Items["ItemTShirt"])
        pages.cartpages.CheckCartData(Items["ItemTShirt"],pages.cartpages.Quantity,"1" )
        pages.cartpages.CheckCartData(Items["ItemTShirt"],pages.cartpages.Price,"$15.99" )
        pages.cartpages.CheckCartData(Items["ItemTShirt"],pages.cartpages.Description,"Get your testing superhero on with the Sauce Labs bolt T-shirt. From American Apparel, 100% ringspun combed cotton, heather gray with red bolt." )
    with allure.step("Go to Cart and Verify that Sauce Labs Onesie is present"):
        pages.cartpages.CheckItemsInCart(Items["ItemOnesie"])
        pages.cartpages.CheckCartData(Items["ItemOnesie"],pages.cartpages.Quantity,"1" )
        pages.cartpages.CheckCartData(Items["ItemOnesie"],pages.cartpages.Price,"$7.99" )
        pages.cartpages.CheckCartData(Items["ItemOnesie"],pages.cartpages.Description,"Rib snap infant onesie for the junior automation engineer in development. Reinforced 3-snap bottom closure, two-needle hemmed sleeved and bottom won't unravel." )
    with allure.step("Go to Cart and Verify that Test.allTheThings() T-Shirt (Red) is present"):
        pages.cartpages.CheckItemsInCart(Items["Item1TshirtRed"])
        pages.cartpages.CheckCartData(Items["Item1TshirtRed"],pages.cartpages.Quantity,"1" )
        pages.cartpages.CheckCartData(Items["Item1TshirtRed"],pages.cartpages.Price,"$15.99" )
        pages.cartpages.CheckCartData(Items["Item1TshirtRed"],pages.cartpages.Description,"This classic Sauce Labs t-shirt is perfect to wear when cozying up to your keyboard to automate a few tests. Super-soft and comfy ringspun combed cotton." )
    with allure.step("Log Out"):
        pages.basics.clickwithid( pages.dashboard.Menu)
        pages.basics.clickwithid( pages.menu.LogOut)

def test_CheckOut(config, test_data, page_max_Chromium):
    page =page_max_Chromium
    pages = init_pages(page)
    user = test_data["login"]["valid_user"]
    Data = test_data["personalData"]["data"]
    with allure.step("Open Swag Labs"):
        pages.login.open(config["base_url"])
    with allure.step("Login with valid credentials"): 
        pages.login.login(username=user["username"],password=user["password"])
    with allure.step("Add All 6 Items"):
        pages.dashboard.AddAllItems()
    with allure.step("Go to Cart "):
        pages.basics.clickwithid(pages.dashboard.ShopingCart)
    with allure.step("Verify that Continue Shopping is present"):
        pages.assertions.AssertVisible(pages.cartpages.ContinueShoppingButn)
    with allure.step("CheckoutProcess"):
        pages.basics.clickwithid(pages.cartpages.CheckOut)
        pages.assertions.AssertVisible(pages.checkout.Cancel)
        pages.assertions.AssertVisible(pages.checkout.Conitinue)
        page.locator(pages.checkout.Firstname).fill(Data["FirstName"])
        page.locator(pages.checkout.Lastname).fill(Data["LastName"])
        page.locator(pages.checkout.AdressZip).fill(Data["AddressZip"])
        pages.basics.clickwithid(pages.checkout.Conitinue)
        pages.basics.clickwithid(pages.checkout.Finish)
    with allure.step("Verify Order has been Placed"):
        pages.assertions.AssertVisible(pages.checkout.CompleteHeaderMsg)
        pages.assertions.AssertVisible(pages.checkout.CompleteTextMsg)
    with allure.step("Log Out"):
        pages.basics.clickwithid( pages.dashboard.Menu)
        pages.basics.clickwithid( pages.menu.LogOut)

def test_CheckItemsinCheckoutPage(config, test_data, page_max_Chromium):
    page =page_max_Chromium
    pages = init_pages(page)
    user = test_data["login"]["valid_user"]
    Data = test_data["personalData"]["data"]
    Items = test_data["products"]["items"]
    with allure.step("Open Swag Labs"):
                pages.login.open(config["base_url"])
    with allure.step("Login with valid credentials"): 
        pages.login.login(username=user["username"], password=user["password"])
    with allure.step("Add 3 Items"):
        pages.dashboard.AddspecificItems("add-to-cart-sauce-labs-backpack")
        pages.dashboard.AddspecificItems("add-to-cart-sauce-labs-bike-light")
        pages.dashboard.AddspecificItems("add-to-cart-sauce-labs-fleece-jacket")
    with allure.step("Add 3 Items"):
        pages.dashboard.VerifyItems("3")
    with allure.step("Go to Cart "):
        pages.basics.clickwithid(pages.dashboard.ShopingCart)
    with allure.step("CheckoutProcess"):
        pages.basics.clickwithid(pages.cartpages.CheckOut)
        page.locator(pages.checkout.Firstname).fill(Data["FirstName"])
        page.locator(pages.checkout.Lastname).fill(Data["LastName"])
        page.locator(pages.checkout.AdressZip).fill(Data["AddressZip"])
        pages.basics.clickwithid(pages.checkout.Conitinue)
    with allure.step("Go to Cart and Verify that Sauce Labs Backpack is present"):
        pages.cartpages.CheckItemsInCart(Items["ItemBag"])
        pages.cartpages.CheckCartData(Items["ItemBag"],pages.cartpages.Quantity,"1" )
        pages.cartpages.CheckCartData(Items["ItemBag"],pages.cartpages.Price,"$29.99" )
        pages.cartpages.CheckCartData(Items["ItemBag"],pages.cartpages.Description,"carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection." )
    with allure.step("Go to Cart and Verify that Sauce Labs Bike Light is present"):
        pages.cartpages.CheckItemsInCart(Items["ItemBike"])
        pages.cartpages.CheckCartData(Items["ItemBike"],pages.cartpages.Quantity,"1" )
        pages.cartpages.CheckCartData(Items["ItemBike"],pages.cartpages.Price,"$9.99" )
        pages.cartpages.CheckCartData(Items["ItemBike"],pages.cartpages.Description,"A red light isn't the desired state in testing but it sure helps when riding your bike at night. Water-resistant with 3 lighting modes, 1 AAA battery included." )
    with allure.step("Go to Cart and Verify that Sauce Labs Fleece Jacket is present"):
        pages.cartpages.CheckItemsInCart(Items["ItemJacket"])
        pages.cartpages.CheckCartData(Items["ItemJacket"],pages.cartpages.Quantity,"1" )
        pages.cartpages.CheckCartData(Items["ItemJacket"],pages.cartpages.Price,"$49.99" )
        pages.cartpages.CheckCartData(Items["ItemJacket"],pages.cartpages.Description,"It's not every day that you come across a midweight quarter-zip fleece jacket capable of handling everything from a relaxing day outdoors to a busy day at the office." )
    with allure.step("CheckoutProcess"):
        pages.basics.clickwithid(pages.checkout.Finish)
    with allure.step("Verify Order has been Placed"):
        pages.assertions.AssertVisible(pages.checkout.CompleteHeaderMsg)
        pages.assertions.AssertVisible(pages.checkout.CompleteTextMsg)
    with allure.step("Log Out"):
        pages.basics.clickwithid( pages.dashboard.Menu)
        pages.basics.clickwithid( pages.menu.LogOut)

def test_AddToCartButtonChangesToRemoveButton(config, test_data, page_max_Chromium):
    page = page_max_Chromium
    pages = init_pages(page)
    user = test_data["login"]["valid_user"]
    with allure.step("Open Swag Labs"):
        pages.login.open(config["base_url"])
    with allure.step("Login with valid credentials"):
        pages.login.login(username=user["username"], password=user["password"])
    with allure.step("Add All 6 Items"):
        pages.dashboard.AddAllItems()
    with allure.step("Verify Remove Button is present for the 6 Items"):
        pages.dashboard.VerifyRemoveItemsButton("6")
    with allure.step("Log Out"):
        pages.basics.clickwithid( pages.dashboard.Menu)
        pages.basics.clickwithid( pages.menu.LogOut)