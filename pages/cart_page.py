import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):

    def __init__(self, driver, product=None):
        super().__init__(driver)
        self.product = product

    @property
    def __title(self):
        return self.xpath("//span[@data-test = 'title']")

    @property
    def __cart_items(self):
        return self.lcss(".cart_item_label")

    @allure.step("Открыть страницу 'Your Cart'")
    def open_page(self):
        self.open("/cart.html")
        self.check_open_page()
        return self

    @allure.step("Проверить, что страница открылась")
    def check_open_page(self):
        assert self.__title.text == "Your Cart", \
            "Страница 'Your Cart' не открылась"
        return self

    @allure.step("Проверить кол-во каточек продуктов")
    def check_cart_items(self, count_product):
        assert len(self.__cart_items) == count_product, \
            f"Кол-во карточек не сходится \n Actual: {len(self.__cart_items)}\n Expected: {count_product}"
        return self

    @allure.step("Проверить, что цена и название товара сходится с карточкой")
    def check_first_product(self):
        name = self.__cart_items[0].find_element(By.CSS_SELECTOR, ".inventory_item_name").text
        price = self.__cart_items[0].find_element(By.CSS_SELECTOR, ".inventory_item_price").text
        assert name == self.product.name, \
            f"Название товара не сходится:\nActual: {name}\nExpected: {self.product.name}"
        assert price == self.product.price, \
            f"Цена товара не сходится:\nActual: {price}\nExpected: {self.product.price}"
        return self
