# QA Engineer Home Assignment – Single Bet Placement

This repository contains manual QA test cases and an automated testing framework (UI + API) for a simplified sports betting application.

The project demonstrates:
- Test design and prioritization
- UI automation with Selenium WebDriver
- API testing using Python requests
- Basic test framework structure using pytest

---

# Tech Stack

- Python 3.x
- Pytest
- Selenium WebDriver
- Requests
- Chrome Browser (latest)
- WebDriver Manager

---

# Setup Instructions

## 1. Clone repository

git clone <repo-url>

cd <repo-folder>

---

## 2. Create virtual environment

python -m venv venv

Activate:

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

---

## 3. Install dependencies

pip install -r requirements.txt

---

## 4. Run tests

Run all tests:

pytest

Run UI tests only:

pytest tests/ui

Run API tests only:

pytest tests/api

Verbose mode:

pytest -v -s

---

# 1Test Structure

```text
tests/
├── ui/
│   └── test_duplicate_bet_prevention.py
│
├── data/
│   └── application_data.py
│
├── api/
│   └── test_invalid_stake_rejected.py
│
└── conftest.py
```

---

# Framework Structure

```text
utils/
├── api_client.py
├── config.py
└── helpers.py

pages/
└── betting_page.py
```
---

# Application Under Test

UI:
https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>

API Docs:
/api/docs

---

# Test Strategy Summary

Focus Areas:
- Bet placement correctness
- Financial integrity (balance updates)
- Input validation (stake boundaries)
- Backend security (authentication checks)
- Prevention of duplicate transactions

---

# Key Automated Tests

UI Test:
- Prevent duplicate bet submission on rapid clicks

API Test:
- Invalid stake rejection (business rule validation)

---

# Configuration

Edit utils/config.py:

BASE_URL = "https://qae-assignment-tau.vercel.app/?user-id=YOUR_USER_ID"

API_URL = "https://qae-assignment-tau.vercel.app/api"

USER_ID = "YOUR_USER_ID"

---

# Notes / Known Issues

- UI balance may require refresh to reflect backend state updates
- Some race conditions may appear in rapid click scenarios

---

# Author Notes

This project was built as part of a QA Engineer assignment focusing on:
- Risk-based test design
- Automation coverage of critical flows
- Clean and maintainable test structure