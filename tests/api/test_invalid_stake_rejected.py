"""
This test verifies that the backend correctly rejects
invalid bet requests, ensuring data integrity and financial safety
even when client-side validation is bypassed.
"""

from utils.api_client import place_bet
from tests.data.application_data import *


def test_invalid_stake_rejected():

    payload = {
        "matchId": MATCH_ID,
        "selection": "HOME",
        "stake": INVALID_STAKE_MIN
    }

    response = place_bet(payload)
    print(response.json())

    assert response.status_code in [400, 422]

    body = response.json()
    assert "error" in body and "message" in body
    assert body["error"] == INVALID_STAKE_ERROR_MIN
    assert body["message"] == INVALID_STAKE_MESSAGE_MIN
