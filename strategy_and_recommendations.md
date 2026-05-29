# Strategy & Recommendations

## Why these 2 tests were selected for automation

The two automated tests were selected based on **business criticality, risk exposure, and execution repeatability**.

### 1. UI Test – Duplicate Bet Prevention
This scenario was automated because it validates a **critical financial integrity rule**. Preventing duplicate bet submissions ensures that users are not charged multiple times due to rapid interactions or UI issues. It is a high-risk user journey that is frequently executed and prone to race conditions, making it ideal for automation.

### 2. API Test – Invalid Stake Rejection
This test validates backend enforcement of **core business rules (stake boundaries)**. Since API validation is the last line of defense against invalid or malicious input, automating this ensures system reliability independent of UI behavior. It is stable, fast, and highly deterministic, making it suitable for API-level automation.

---

## What was intentionally left as manual only

Due to assignment constraints, only two high-priority scenarios were automated. The remaining test cases from the test plan were executed manually as part of exploratory and functional validation.

These scenarios were not automated because they either:
- overlap with already automated high-risk cases,
- or were lower priority within the constraint of selecting only two automation candidates.

Automation was focused on:
- preventing duplicate financial transactions (UI risk)
- enforcing backend business rules for stake validation (API risk)
---

## Recommendations for scaling the project

### 1. CI/CD Integration
Introduce a CI pipeline (e.g., Jenkins) to automatically run:
- API tests on every commit  
- UI smoke tests on pull requests  

This ensures early detection of regressions and improves deployment confidence.

---

### 2. Test Layer Expansion
Introduce a **test pyramid structure**:
- Unit tests (business logic validation at code level)
- API tests (core business rules and validation)
- UI tests (critical user journeys only)

This reduces reliance on UI tests and improves execution speed and stability.

---

### 3. Test Data Management Strategy
Move from static test data to:
- dynamic payload factories
- environment-based configuration (e.g., `.env`)
- reusable test builders for bets and users

This improves maintainability and reduces test duplication.

---

### Summary

The automation approach focuses on **high-value, high-risk, and stable test scenarios**, while manual testing covers exploratory, UI-heavy, and low-automation ROI areas. The recommendations aim to improve scalability, reliability, and maintainability of the testing framework as the system grows.