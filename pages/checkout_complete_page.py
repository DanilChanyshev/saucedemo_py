import allure

from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):

    @property
    def title_page(self):
        return self.css(".title")
    @property
    def comp_header(self):
        return self.css(".complete-header")
    @property
    def back_btn(self):
        return self.css("#back-to-products")

    @allure.step("Проверить открытие страницы")
    def check_open_page(self):
        assert self.title_page.text == "Checkout: Complete!",\
            "Страница Checkout: Complete - не открылась"
        return self

    @allure.step("Проверить сообщение благодарности")
    def check_complete_header(self):
        assert self.comp_header.text == "Thank you for your order!",\
            "Сообщени не соответствует"
        return self

    @allure.step("Вернуться на страницу магазина")
    def back_inventory_page(self):
        from pages.inventory_page import InventoryPage
        self.back_btn.click()
        return InventoryPage(self.driver).check_open_page()

