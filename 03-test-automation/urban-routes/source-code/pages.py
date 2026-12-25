
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from helpers import retrieve_phone_code


class UrbanRoutesPage:
    from_field = (By.ID, "from")
    to_field = (By.ID, "to")
    taxi_button = (By.CSS_SELECTOR, "button.button.round")
    comfort_option = (By.XPATH, "//div[contains(@class, 'tcard-title') and normalize-space()='Comfort']")
    phone_button = (By.CLASS_NAME, "np-button")
    phone_field = (By.ID, "phone")
    next_button = (By.CSS_SELECTOR, "button.button.full")
    phone_code_field = (By.CSS_SELECTOR, "input#code.input")
    confirm_code_button = (By.XPATH, "//button[contains(@class, 'button') and normalize-space()='Confirmar']")
    payment_method = (By.CLASS_NAME, "pp-text")
    card_inputs = (By.CLASS_NAME, "card-input")
    card_code_field = (By.CSS_SELECTOR, "input#code.card-input")
    card_add_buttons = (By.XPATH, "//button[contains(@class, 'button') and contains(@class, 'full')]")
    close_buttons = (By.CSS_SELECTOR, "button.close-button.section-close")
    message_field = (By.ID, "comment")
    blanket_toggle = (By.CSS_SELECTOR, "span.slider.round")
    ice_cream_plus = (By.CLASS_NAME, "counter-plus")
    order_button = (By.CSS_SELECTOR, "button.smart-button")
    order_modal = (By.CLASS_NAME, "order-body")
    active_plan_title = (By.CSS_SELECTOR, ".tcard.active .tcard-title")
    phone_text = (By.CLASS_NAME, "np-text")
    payment_value = (By.CLASS_NAME, "pp-value-text")
    credit_card_option = (By.XPATH, "//div[@class='pp-title' and text()='Agregar tarjeta']")
    blanket_switch_input = (By.CLASS_NAME, "switch-input")
    ice_cream_counter = (By.CLASS_NAME, "counter-value")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def _visible_element(self, locator):
        def find_visible(driver):
            try:
                element = driver.find_element(*locator)
            except NoSuchElementException:
                return False
            return element if element is not None and element.is_displayed() else False

        return self.wait.until(find_visible)

    def set_route(self, from_address, to_address):
        self._visible_element(self.from_field).send_keys(from_address)
        self._visible_element(self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property("value")

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property("value")

    def select_taxi(self):
        self.wait.until(EC.element_to_be_clickable(self.taxi_button)).click()

    def select_comfort(self):
        self.wait.until(EC.element_to_be_clickable(self.comfort_option)).click()

    def enter_phone_number(self, phone_number):
        self.wait.until(EC.element_to_be_clickable(self.phone_button)).click()
        self.wait.until(EC.visibility_of_element_located(self.phone_field)).send_keys(phone_number)
        self.wait.until(EC.element_to_be_clickable(self.next_button)).click()
        code = retrieve_phone_code(self.driver)
        self.wait.until(EC.visibility_of_element_located(self.phone_code_field)).send_keys(code)
        self.wait.until(EC.element_to_be_clickable(self.confirm_code_button)).click()
        self.wait.until(EC.invisibility_of_element_located(self.phone_code_field))

    def add_credit_card(self, card_number_value, card_code_value):
        self.wait.until(EC.element_to_be_clickable(self.payment_method)).click()
        self.wait.until(EC.element_to_be_clickable(self.credit_card_option)).click()

        card_number = self.wait.until(
            EC.visibility_of_all_elements_located(self.card_inputs)
        )[0]
        card_number.send_keys(card_number_value)

        cvv = self.wait.until(EC.visibility_of_element_located(self.card_code_field))
        cvv.send_keys(card_code_value)
        cvv.send_keys(Keys.TAB)

        def enabled_add_button(driver):
            buttons = driver.find_elements(*self.card_add_buttons)
            return next(
                (
                    button for button in buttons
                    if button.is_displayed()
                    and button.is_enabled()
                    and button.text.strip().casefold() == "agregar"
                ),
                False,
            )

        add_button = self.wait.until(enabled_add_button)
        add_button.click()
        self.wait.until(EC.invisibility_of_element_located(self.card_code_field))

        def visible_close_button(driver):
            buttons = driver.find_elements(*self.close_buttons)
            return next(
                (
                    button for button in reversed(buttons)
                    if button.is_displayed() and button.is_enabled()
                ),
                False,
            )

        close_button = self.wait.until(visible_close_button)
        close_button.click()
        self.wait.until(EC.invisibility_of_element_located(self.close_buttons))

    def enter_driver_message(self, message):
        field = self.wait.until(EC.visibility_of_element_located(self.message_field))
        field.send_keys(message)

    def request_blanket_and_tissues(self):
        visible_toggle = self.wait.until(
            lambda driver: next(
                (
                    toggle for toggle in driver.find_elements(*self.blanket_toggle)
                    if toggle.is_displayed()
                ),
                False,
            )
        )
        visible_toggle.click()

    def request_ice_creams(self, amount):
        for _ in range(amount):
            def first_enabled(driver):
                buttons = driver.find_elements(*self.ice_cream_plus)
                return next(
                    (button for button in buttons if button.is_displayed() and button.is_enabled()),
                    False,
                )

            self.wait.until(first_enabled).click()

    def get_current_selected_plan(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.active_plan_title)
        ).text

    def get_phone(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.phone_text)
        ).text

    def get_current_payment_method(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.payment_value)
        ).text

    def get_message_for_driver(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.message_field)
        ).get_property("value")

    def is_blanket_selected(self):
        switches = self.wait.until(
            EC.presence_of_all_elements_located(self.blanket_switch_input)
        )
        return switches[0].get_property("checked")

    def get_amount_of_ice_cream(self):
        counters = self.wait.until(
            EC.presence_of_all_elements_located(self.ice_cream_counter)
        )
        return int(counters[0].text)

    def order_taxi(self):
        self.wait.until(EC.element_to_be_clickable(self.order_button)).click()

    def wait_for_order_modal(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.order_modal)
        )
