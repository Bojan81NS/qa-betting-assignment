# Test Plan – Single Bet Placement Feature

## Overview

This test plan covers the Single Bet Placement feature for a football betting application. The focus is on validating core betting functionality, financial integrity and input validation rules across UI and API layers.

Test scenarios are prioritized based on business risk, financial impact and likelihood of user-facing failures.

---

## TC-001 – Successful Bet Placement

**Priority:** Critical

**Risk Rationale:**
Core business flow - if the user cannot successfuly place a bet, the primary functionality of app fails.

**Steps:**
1. Open betting application
2. Select odds for desired match - selection appears in "Bet Slip"
3. Enter valid stake
4. Click "Place Bet"

**Expected Result:**
- Bet is successfully placed
- Potential payout is correctly calculated based on stake and selected odds
- Stake is deducted from user balance
- Success receipt modal appears and contains all neccessary info (Bet ID, Match details, Selection, Stake, Odds at placement, Potential payout and Placement timestamp)
- Closing receipt modal clears active selection from Bet Slip

---

## TC-002 – Prevent Multiple Match Selection

**Priority:** Critical

**Risk Rationale:**
Allowing multiple selections in a single bet violates core product rules and may lead to incorrect bet validation and payout calculation.

**Steps:**
1. Select odds for match X - match appears in "Bet Slip"
2. Select odds for match Y

**Expected Result:**
- Previously selected match is replaced with last selection
- "Bet slip" shows only last selection (no multiple selection in "Bet Slip")

---

## TC-003 – Prevent Duplicate Bet Placement On Multiple Rapid Clicks

**Priority:** Critical

**Risk Rationale:**
Multiple rapid submissions may create duplicate bets and incorrect balance deductions, causing financial inconsistencies and duplicate transactions.

**Steps:**
1. Open betting application
2. Select odds for desired match
3. Enter valid stake
4. Rapidly click "Place Bet" multiple times

**Expected Result:**
- "Place Bet" button enters loading state during processing
- Additional clicks are ignored while request is in progress
- Only one bet is created
- Stake is deducted only once
- Only one success receipt modal is displayed
- System prevents duplicate submissions during processing

---

## TC-004 – Insufficient Balance Handling

**Priority:** High

**Risk Rationale:**
Prevents users from placing bets they cannot afford, ensuring financial integrity of the system.

**Steps:**
1. Select match and set odds
2. Enter stake greater than current user available balance
3. Attempt to place bet

**Expected Result:**
- Bet is rejected
- Error message shown
- No balance deduction occurs

---

## TC-005 – Stake Boundary Validations

**Priority:** High

**Risk Rationale:**
Incorrect enforcement of stake limits can result in invalid bet submissions and potential inconsistencies in bet validation rules.

**Steps:**
1. Select match and enter odds
2. Enter stake values:
 - 0.99
 - 1.00 
 - 100.00
 - 100.01
3. Attempt to place bet

**Expected Result:**
- Bet place is not possible for values under or above boundaries
- Validation message is shown with info about minimum/maximum stake


## TC-006 – Invalid Stake Validation

**Priority:** High

**Risk Rationale:**
Lack of proper input validation for stake values can result in invalid bet submissions, incorrect financial calculations, and backend processing errors.

**Steps:**
1. Select match and set odds
2. Enter invalid stake value:
   - letters (e.g. "abc")
   - special characters (e.g. "#,@")
   - negative numbers
   - more than 2 decimal places (e.g. 10.999)
3. Attempt to place bet

**Expected Result:**
- Input for invalid values is not allowed
- Clear validation error is shown
- Bet place button is disabled

---

## TC-007 – Backend Validation for Invalid Bet Payload

**Priority:** High

**Risk Rationale:**
Backend must reject invalid or manipulated requests even if client-side validation is bypassed, ensuring betting and financial integrity.

**Steps:**
1. Open betting application
2. Select odds and enter valid stake
3. Intercept bet placement API request
4. Modify request payload:
   - remove odds selection or
   - send invalid stake value
5. Submit modified request

**Expected Result:**
- Backend rejects invalid request
- Appropriate validation error is returned
- No bet is created
- No balance deduction occurs

---
