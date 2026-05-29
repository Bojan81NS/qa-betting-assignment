# Bug Report Summary

| ID | Title | Severity |
|----|------|----------|
| BUG-001 | Receipt displays reversed team order | High |
| BUG-002 | Potential payout in receipt shows wrong value | High |
| BUG-003 | Selection info not displayed in receipt | High |
| BUG-004 | Balance is not refreshed after successful bet placement | High |
| BUG-005 | Multiple clicks on "place bet" button, duplicate bet placement | Critical |
| BUG-006 | "Showing matches" number is always the same regardless of the filter setup and actual list of displayed matches | Medium |
| BUG-007 | Incorrect balance calculation results in negative user balance | Critical |
| BUG-008 | Currency mismatch between API response and UI (USD vs EUR) | High |



# BUG-001 – Receipt displays reversed team order

## Severity
High

## Steps to Reproduce
1. Set odds to desired match
2. Enter stake - calculation in Bet Slips shows correct Potential Payout
3. Click on button "place bet"

## Actual Result
Displayed receipt shows wrong order of teams, they are switched.

## Expected Result
Displayed receipt shows correct order of teams.

## Business Impact:
Incorrect match representation in receipt reduces user trust and can cause confusion when verifying placed bets, especially for high-volume users checking bet history.

## Screenshot / Evidence
![Bug-001](BugReports/001_order_reversed.png)

---

# BUG-002 – Potential payout in receipt shows wrong value

## Severity
High

## Steps to Reproduce
1. Set odds for desired match
2. Enter stake - calculation in Bet Slips shows correct Potential Payout
3. Click on button "place bet"

## Actual Result
Receipt displays a payout value different from the value returned in the backend API response.

## Expected Result
Receipt should display payout value exactly as returned from backend API response.

## Business Impact: 
Incorrect payout calculation can lead to financial disputes and loss of user trust, as users rely on displayed values to understand potential winnings.

## Screenshot / Evidence
![Bug-002](BugReports/ui_vs_api_payout.png)

---

# BUG-003 – Selection info not displayed in receipt

## Severity
High

## Steps to Reproduce
1. Set odds for match
2. Enter stake and place bet
3. Check receipt

## Actual Result
Selection is not displayed on receipt.

## Expected Result
Receipt should display the selected outcome.

## Business Impact: 
Missing selection details in receipt prevents users from verifying bet content, increasing risk of disputes and reducing transparency of betting transactions.

## Screenshot / Evidence
![Bug-003](BugReports/no_selection_info.png)

---

# BUG-004 – Balance is not refreshed after successful bet placement

## Severity
High

## Steps to Reproduce
1. Set odds and stake for desired match
2. Place bet
3. After successful bet, close receipt and check Balance

## Actual Result
Balance is not refreshed immediately after successful bet placement and requires manual page refresh to display updated value.
API returned updated balance but UI did not reflect it.

## Expected Result
Balance is updated immediately after successful bet placement and reflects correct deducted amount.

## Business Impact:
Delayed balance update creates inconsistency between user actions and account state, leading to confusion and potential repeated betting attempts based on outdated balance information.

## Screenshot / Evidence
-
---

# BUG-005 – Multiple clicks on "place bet" button, duplicate bet placement

## Severity
Critical

## Steps to Reproduce
1. Set odds and stake
2. Click on button "place bet"
3. During loading process, click once again on button "place bet"

## Actual Result
Duplicate API requests result in multiple bets being placed and double balance deduction.

## Expected Result
Clicking on "place bet" button while one process is in progress, no additional requests are sent.
When process is done only one deduction is performed on user balance.

## Business Impact:
Duplicate bet placement can cause unintended financial loss for users and directly impacts core betting integrity due to accidental multiple deductions.

## Screenshot / Evidence
![Bug-005](BugReports/two_times_same_bet.png)

---

# BUG-006 – "Showing matches" number is always the same regardless of the filter setup and actual list of displayed matches

## Severity
Medium

## Steps to Reproduce
1. Set filters for date and odds
2. Check displayed number of matches

## Actual Result
The number of displayed matches does not change when filters are applied.

## Expected Result
Displayed number of matches updates dynamically based on applied filters.

## Business Impact:
Incorrect match count reduces usability and trust in filtering functionality, leading to poor user experience and potential misunderstanding of available betting options.

## Screenshot / Evidence
![Bug-006](BugReports/num_matches.png)

---

# BUG-007 – Incorrect balance calculation results in negative user balance

## Severity
Critical

## Steps to Reproduce
1. Simulate bet in UI
2. Intercept the /api/place-bet request and modify the stake value to exceed available balance, bypassing client-side validation
3. Execute request
4. Refresh application UI

## Actual Result
User balance becomes negative after the manipulated request is processed.
Negative balance state blocks further betting actions and compromise account integrity.

## Expected Result
Backend must reject bet requests where stake exceeds available balance.
User balance must never go below zero.

## Business Impact:
Allows system to enter invalid financial state, causing blocked user accounts and breaking core balance integrity rules of the betting system.

## Screenshot / Evidence
![Bug-007](BugReports/negative_balance.png)

---

# BUG-008 – Currency mismatch between API response and UI (USD vs EUR)

## Severity
High

## Steps to Reproduce
1. Simulate bet
2. Open DevTools → Network tab
3. Inspect /api/place-bet or /api/balance response
4. Compare currency field with displayed on UI for Balance

## Actual Result
Currency is not the same in UI and API.

## Expected Result
Currency must be consistent across all layers:
- API response: EUR
- UI display: EUR
All financial calculations must use EUR.

## Business Impact:
Currency inconsistency in a betting system leads to:
- incorrect user perception of funds
- potential financial misinterpretation
- loss of trust in platform accuracy

## Screenshot / Evidence
![Bug-008](BugReports/eur_usd.png)

---
