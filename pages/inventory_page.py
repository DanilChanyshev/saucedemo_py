import allure
from selenium.webdriver.common.by import By

from models.product import Product
from pages.cart_page import CartPage
from pages.header_container_page import ContainerPage


class InventoryPage(ContainerPage):

    def __init__(self, driver):
        super().__init__(driver)
        self.product = None

    @allure.step("Открыть стартовую страницу")
    def open_page(self):
        self.open("/inventory.html")
        return self

    @allure.step("Проверить, что страница открылась")
    def check_open_page(self):
        self.wait_until(".inventory_list")
        return self

    @allure.step("Нажать на кнопку 'Add to cart' продукт {product}")
    def click_add_to_cart(self, product):

        if self.__shopping_cart().get_attribute("aria-label") == "Cart, empty":
            count_in_shop_cart = 0
        else:
            count_in_shop_cart = int(self.__shopping_cart().text)

        self.__set_product(product)
        self.__add_button(product).click()
        assert self.__remove_button(product).is_displayed(), \
            "После добавления товара, кнопка 'remove' не появилась"
        assert int(self.__shopping_cart().text) == (count_in_shop_cart + 1), \
            f"Кол-во товаров в корзине не сходится:\nActual: {self.__shopping_cart().text},\nExpected: {count_in_shop_cart + 1}"
        return self

    @allure.step("Перейти в корзину покупателя")
    def move_shopping_cart(self):
        self.__shopping_cart().click()
        return CartPage(self.driver, self.product).check_open_page()

    @allure.step("Проверка построения по основныи локаторам")
    def check_base_locator(self):
        self.locator(By.ID, "header_container")
        self.locator(By.NAME, "add-to-cart-sauce-labs-backpack")
        self.locator(By.CLASS_NAME, "header_secondary_container")
        self.locator(By.TAG_NAME, "header")
        self.locator(By.LINK_TEXT, "Sauce Labs Backpack")
        self.locator(By.PARTIAL_LINK_TEXT, "Bike")
        return self

    @allure.step("Проверка построения по css")
    def check_css_selector(self):
        self.css(".inventory_list")
        self.css(".btn.btn_primary")
        self.css(".inventory_item .inventory_item_description")
        self.css("#item_4_img_link")
        self.css("header")
        self.css("div .primary_header")
        self.css("[id = react-burger-menu-btn]")
        self.css("[class ~= btn_small]")
        self.css("[data-test |= add]")
        self.css("[id ^= item_4]")
        self.css("[id $= img_link]")
        self.css("[id *= menu-btn]")
        return self

    @allure.step("Проверка построения по xpath")
    def check_xpath_selector(self):
        self.xpath("//a[@data-test = 'item-4-title-link']")
        self.xpath("//div[text() = 'Sauce Labs Backpack']")
        self.xpath("//div[contains(text(),  'Bike')]")
        self.xpath("(//a[contains(@data-test,  'item-0')])[1]")
        self.xpath("//div[text() = 'Sauce Labs Bike Light']/ancestor::div[@data-test = 'inventory-item']")
        self.xpath("//div[@data-test = 'inventory-item']/descendant::a[@data-test = 'item-4-img-link']")
        self.xpath("(//div[@data-test = 'inventory-item-price']/following::button)[2]")
        self.xpath("//button[@id = 'add-to-cart-sauce-labs-backpack']/parent::*")
        self.xpath(
            "//button[@id = 'add-to-cart-sauce-labs-backpack']/preceding::div[@data-test = 'inventory-item-price']")
        self.xpath("//div[@data-test = 'inventory-item-price' and text() = '29.99']")
        return self

    def __inventory_item(self, item):
        return self.xpath(f"//div[@data-test = 'inventory-item'][.//div[text() = '{item}']]")

    def __add_button(self, product):
        return self.__inventory_item(product).find_element(By.XPATH, ".//button[text() = 'Add to cart']")

    def __remove_button(self, product):
        return self.__inventory_item(product).find_element(By.XPATH, ".//button[text() = 'Remove']")

    def __shopping_cart(self):
        return self.xpath("//a[@data-test = 'shopping-cart-link']")

    def __set_product(self, item):
        product_name = self.__inventory_item(item).find_element(By.CSS_SELECTOR, ".inventory_item_name").text
        price = self.__inventory_item(item).find_element(By.CSS_SELECTOR, ".inventory_item_price").text
        self.product = Product(product_name, price)
        return self
