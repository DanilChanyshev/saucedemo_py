import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

from pages.checkout_complete_page import CheckoutCompletePage
from pages.header_container_page import ContainerPage
from test_data.inventory_items import ItemsInventory


class CheckoutPage(ContainerPage):

    @property
    def title(self):
        return self.css(".title")
    @property
    def field_first_name(self):
        return self.css("#first-name")
    @property
    def field_last_name(self):
        return self.css("#last-name")
    @property
    def field_postal_code(self):
        return self.css("#postal-code")
    @property
    def continue_btn(self):
        return self.css("#continue")
    @property
    def inventory_item(self)-> list[WebElement]:
        return self.lcss(".cart_item_label")
    @property
    def finish_btn(self):
        return self.css("#finish")

    @allure.step("Проверить, что страница открылась")
    def check_open_page(self):
        assert self.title.text == "Checkout: Your Information"
        return self

    @allure.step("Заполнить данные пользователя")
    def fill_users_data(self, first_name: str, last_name: str, index: str):
        self.__fill_first_name(first_name)
        self.__fill_last_name(last_name)
        self.__fill_postal_code(index)
        return self

    @allure.step("Нажать на кнопку продолжить")
    def click_continue(self):
        self.continue_btn.click()
        return self

    @allure.step("Проверить содержания товаров")
    def check_inventory_item(self, items: list[ItemsInventory]):
        assert len(self.inventory_item) == len(items), "Длина ожидаемого списка не соответствует товарам в корзине"
        for item in items:
            for inventory in self.inventory_item:
                act_title = inventory.find_element(By.XPATH, "//a[@data-test = 'item-1-title-link']").text
                act_price = inventory.find_element(By.CSS_SELECTOR, ".inventory_item_price").text
                assert (
                        item.title == act_title,
                        f"Название товара не соответсвтуе ожиданию\nActual:{act_title}\nExpected:{item.title}"
                )
                assert (
                        f"${item.price}" == act_price,
                        f"Цена товара не соответствует ожиданию\nActual:{act_price}\nExpected:${item.price}"
                )
        return self

    @allure.step("Нажать на кнопку завершить")
    def click_finish(self):
        self.finish_btn.click()
        return CheckoutCompletePage(self.driver).check_open_page()

    def __fill_first_name(self, first_name: str):
        self.field_first_name.click()
        self.field_first_name.clear()
        self.field_first_name.send_keys(first_name)
        assert self.field_first_name.get_attribute("value") == first_name,\
            (f"Поле имя пользователя не заполнилось\nExpected: {first_name}\nActual: {self.field_first_name.get_attribute('value')}")
        return self

    def __fill_last_name(self, last_name: str):
        self.field_last_name.click()
        self.field_last_name.clear()
        self.field_last_name.send_keys(last_name)
        assert self.field_last_name.get_attribute("value") == last_name,\
            "Поле фамилия пользователя не заполнилось"
        return self

    def __fill_postal_code(self, postal_code: str):
        self.field_postal_code.click()
        self.field_postal_code.clear()
        self.field_postal_code.send_keys(postal_code)
        assert self.field_postal_code.get_attribute("value") == postal_code,\
            "Поле индекс не заполнилось"
        return self