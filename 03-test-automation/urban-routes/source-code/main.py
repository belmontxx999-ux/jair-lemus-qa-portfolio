from selenium import webdriver

import data
from pages import UrbanRoutesPage


class TestUrbanRoutes:
    driver = None

    def setup_method(self):
        options = webdriver.ChromeOptions()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        self.driver = webdriver.Chrome(options=options)

    def open_page(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        return UrbanRoutesPage(self.driver)

    def prepare_route(self, page):
        page.set_route(data.ADDRESS_FROM, data.ADDRESS_TO)

    def prepare_comfort(self, page):
        self.prepare_route(page)
        page.select_taxi()
        page.select_comfort()

    def prepare_phone(self, page):
        self.prepare_comfort(page)
        page.enter_phone_number(data.PHONE_NUMBER)

    def prepare_card(self, page):
        self.prepare_phone(page)
        page.add_credit_card(data.CARD_NUMBER, data.CARD_CODE)

    def test_set_route(self):
        page = self.open_page()
        self.prepare_route(page)
        assert page.get_from() == data.ADDRESS_FROM
        assert page.get_to() == data.ADDRESS_TO

    def test_select_comfort_plan(self):
        page = self.open_page()
        self.prepare_comfort(page)
        assert page.get_current_selected_plan() == "Comfort"

    def test_enter_phone_number(self):
        page = self.open_page()
        self.prepare_phone(page)
        assert page.get_phone() == data.PHONE_NUMBER

    def test_add_credit_card(self):
        page = self.open_page()
        self.prepare_phone(page)
        page.add_credit_card(data.CARD_NUMBER, data.CARD_CODE)
        assert page.get_current_payment_method() == "Tarjeta"

    def test_enter_driver_message(self):
        page = self.open_page()
        self.prepare_card(page)
        page.enter_driver_message(data.MESSAGE_FOR_DRIVER)
        assert page.get_message_for_driver() == data.MESSAGE_FOR_DRIVER

    def test_request_blanket_and_tissues(self):
        page = self.open_page()
        self.prepare_card(page)
        page.request_blanket_and_tissues()
        assert page.is_blanket_selected()

    def test_request_two_ice_creams(self):
        page = self.open_page()
        self.prepare_card(page)
        page.request_ice_creams(2)
        assert page.get_amount_of_ice_cream() == 2

    def test_order_modal(self):
        page = self.open_page()
        self.prepare_card(page)
        page.enter_driver_message(data.MESSAGE_FOR_DRIVER)
        page.request_blanket_and_tissues()
        page.request_ice_creams(2)
        page.order_taxi()
        assert page.wait_for_order_modal().is_displayed()

    def teardown_method(self):
        if self.driver is not None:
            self.driver.quit()

