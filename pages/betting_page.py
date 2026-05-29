
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BettingPage:

    BALANCE = (By.CSS_SELECTOR, "header[id='app-header'] span:nth-child(2)")
    PLACE_BET_BUTTON = (By.CSS_SELECTOR, "#bet-slip-place-bet")
    RECEIPT_MODAL = (By.CSS_SELECTOR, ".modalBody")
    STAKE_INPUT = (By.CSS_SELECTOR, "#bet-slip-stake-input")
    ODDS_SELECTION = (By.CSS_SELECTOR, "#odds-la-liga-real-barca-draw")


    def __init__(self, driver):
        self.driver = driver


    def open(self, url):
        self.driver.get(url)


    def select_match_odds(self):

        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.ODDS_SELECTION)
        )

        element.click()


    def enter_stake(self, stake):
        self.driver.find_element(*self.STAKE_INPUT).clear()
        self.driver.find_element(*self.STAKE_INPUT).send_keys(str(stake))


    def click_place_bet(self):
        self.driver.find_element(*self.PLACE_BET_BUTTON).click()


    def get_balance_value(self):
        return self.driver.find_element(*self.BALANCE).text


    def receipt_visible(self):
        try:
            return self.driver.find_element(*self.RECEIPT_MODAL).is_displayed()
        except:
            return False


    def wait_for_receipt(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.RECEIPT_MODAL)
        )

    def balance_loaded(self, driver):

        return "€0.00" not in self.get_balance_value()

    def wait_for_balance_to_load(self):

        WebDriverWait(self.driver, 10).until(
            self.balance_loaded
        )
