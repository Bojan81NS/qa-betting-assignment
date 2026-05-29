import requests
from utils.config import API_URL, USER_ID


def reset_balance():
    response = requests.post(
        f"{API_URL}/reset-balance",
        headers={
            "x-user-id": USER_ID
        }
    )


def place_bet(payload):
    return requests.post(
        f"{API_URL}/place-bet",
        json=payload,
        headers={
            "x-user-id": USER_ID
        }
    )

