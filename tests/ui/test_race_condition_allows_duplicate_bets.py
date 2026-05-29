
"""
This test demonstrates a race condition where rapid consecutive
bet submissions may result in multiple bets being accepted.

It is intentionally designed as a negative test.
"""


from pages.betting_page import BettingPage
from utils.helpers import parse_balance
from tests.data.application_data import VALID_STAKE
from utils.config import BASE_URL


def test_race_condition_allows_duplicate_bets(driver, reset_balance_fix):

    stake = VALID_STAKE
    betting_page = BettingPage(driver)
    betting_page.open(BASE_URL)
    betting_page.wait_for_balance_to_load()

    initial_balance = parse_balance(betting_page.get_balance_value())

    betting_page.select_match_odds()
    betting_page.enter_stake(stake)

    betting_page.click_place_bet()
    betting_page.click_place_bet()

    betting_page.wait_for_receipt()

    assert betting_page.receipt_visible()

    driver.refresh()
    betting_page.wait_for_balance_to_load()
    updated_balance = parse_balance(betting_page.get_balance_value())

    assert updated_balance == initial_balance - stake
