# Leave Encashment — User Guide

## Purpose

The module converts eligible unused leave days into a monetary amount through
a controlled request and approval process. Odoo calculates the amount, checks
the available balance, reduces approved allocations, and prepares a draft
journal entry for accounting review.

## Create a request

1. Open **Time Off → Leave Encashment → My Requests**.
2. Select **New**.
3. Choose the employee when the field is available to you.
4. Choose an eligible leave type.
5. Review the displayed available balance.
6. Enter **Days to Encash** and an optional reason.
7. Review the calculated daily rate and encashment amount.
8. Select **Submit**.

The employee needs a running contract. The number of requested days must be
positive and cannot exceed the current available balance.

## Calculation

The module calculates the average working days per month from the unique work
days in the employee's contract or employee work schedule:

`working days per month = working days per week × 52 ÷ 12`

It then calculates:

`daily rate = monthly contract wage ÷ working days per month`

`encashment amount = days to encash × daily rate`

If no schedule is available, the module uses its configured fallback of 22
working days per month.

## Review a submitted request

A Leave Encashment Manager can open **Pending Approvals**, review the employee,
leave type, balance, calculation, reason, and accounting values, then select:

- **Approve** to reduce the leave allocation and create a draft journal entry;
  or
- **Reject** to return a rejected result without deducting leave or creating a
  journal entry.

The balance is checked again during approval. Approval is stopped if the
employee used leave after submitting and no longer has enough days.

## Accounting follow-up

An approved request contains a **Journal Entry** smart button. The linked entry
is created in draft with:

- a debit to the configured employer expense account; and
- a credit to the configured employee payable account.

An accountant must review and post it. The module does not automatically post,
pay, or reconcile the entry.

## Correct a request

A submitted or rejected request can be reset to draft. Update the employee,
leave type, days, or reason as needed, then submit it again.

An approved request cannot be reset by the standard workflow because its leave
allocation and accounting entry have already been created. Handle any required
correction using approved HR and accounting procedures.

## Find requests

The list and search views support filtering by request state and grouping by
employee, department, leave type, status, or request month. Managers also have
dedicated **All Requests** and **Pending Approvals** menu entries.

## Common messages

### No active contract found

Confirm the employee has a contract in **Running** state.

### Requested days exceed the available balance

Reduce the request or verify the employee's validated allocation and consumed
leave for the selected type.

### Accounting configuration is missing

Ask an Accounting Manager or System Administrator to complete the journal and
account fields on the request or configure the defaults in Settings.

### Manager activity was not created

Confirm the employee has a manager and that the manager is linked to an
internal Odoo user. This notification does not replace the manager's access
group or the Pending Approvals menu.
