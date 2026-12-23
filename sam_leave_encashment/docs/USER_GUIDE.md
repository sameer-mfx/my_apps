# Leave Encashment — User Guide

## Purpose

Leave Encashment lets employees request monetary compensation for eligible
unused leave. Odoo calculates the rate from the employee's wage and working
schedule, validates the available balance, routes the request for approval,
and creates a draft accounting entry after approval.

## Employee workflow

1. Open **Time Off → Leave Encashment → My Requests**.
2. Select **New**.
3. Choose an eligible leave type.
4. Enter the number of days to encash.
5. Review the available balance, per-day rate, and encashment amount.
6. Add a reason when appropriate.
7. Select **Submit**.

The request moves from **Draft** to **Submitted**, and a manager activity is
created for review.

## Manager workflow

1. Open **Time Off → Leave Encashment → Pending Approvals**.
2. Open the request and verify the employee, leave type, days, balance,
   calculated amount, and accounting fields.
3. Select **Approve** or **Reject**.

On approval, the module deducts the encashed leave and creates a draft journal
entry for accounting review. On rejection, the request remains recorded with
its audit trail and no journal entry is created.

## Request states

- **Draft** — editable request that has not been submitted.
- **Submitted** — awaiting manager review.
- **Approved** — approved, leave deducted, and draft journal entry created.
- **Rejected** — declined by the manager.

An eligible request can be reset to draft when the available action permits it.

## Automatic calculation

The module uses:

`Per-Day Rate = Monthly Wage ÷ Working Days per Month`

`Encashment Amount = Days to Encash × Per-Day Rate`

The wage and work schedule come from the employee's active Employee Version.
Users do not enter the calculated rate or total manually.

## Balance protection

The available balance is checked both when the employee submits the request
and when the manager approves it. This prevents approval when the balance has
changed or is no longer sufficient.

## Accounting follow-up

Approved requests display the linked journal entry. The entry is created in
draft so an authorized accountant can review and post it through the normal
Odoo accounting process.

## Audit trail

The chatter records tracked changes to the request. Submission also creates a
manager activity, which is completed when the request is approved or rejected.
