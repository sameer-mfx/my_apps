# Technical Guide

## Architecture

The module adds the persistent model `hr.leave.encashment` and extends two
standard Odoo models:

- `hr.leave.type` receives the `is_encashable` flag.
- `res.config.settings` receives default journal, expense account, and payable
  account settings.

The main model inherits `mail.thread` and `mail.activity.mixin`, so requests
use Odoo's standard chatter, tracking, and scheduled activity facilities.

## Dependencies

| Technical module | Purpose |
| --- | --- |
| `hr_holidays` | Leave types, allocations, employees, and Time Off menus |
| `hr_contract` | Running contracts, wage, and work schedules |
| `account` | Journals, accounts, and draft journal entries |
| `mail` | Chatter, tracking, and manager activities |

## Stored identity

- Technical module: `sam_leave_encashment`
- Main model: `hr.leave.encashment`
- Sequence code: `hr.leave.encashment`
- Configuration namespace: `sam_leave_encashment.*`
- XML identifier namespace: `sam_leave_encashment.*`

These identifiers are part of the installed database contract. Renaming them
without an explicit migration can disconnect configuration, access records,
views, sequence data, and existing records.

## Request data

Each request stores the employee, related department and company, computed
running contract, eligible leave type, requested days, calculated compensation,
request and approval metadata, accounting setup, journal entry link, and state.

The reference is allocated through `ir.sequence` when the record is created.
Its configured format is `ENC/<year>/<sequence>`.

## Contract and rate calculation

The running contract is the first matching `hr.contract` in the `open` state.
The calendar comes from that contract and falls back to the employee calendar.
Unique attendance weekdays determine the average monthly working days using:

`days per week × 52 ÷ 12`

When no calendar is available, the implementation falls back to 22 working
days per month. The daily rate and total amount are then computed from the
contract wage and requested days.

## Balance calculation and deduction

The displayed balance is calculated from validated allocations for the
employee and selected leave type:

`sum(allocation days) - sum(leaves taken)`

Submission and approval both compare the requested days with this current
balance. On approval, validated allocations are processed from newest to
oldest and reduced until the requested total is deducted. Each affected
allocation receives a chatter message identifying the encashment reference.

## State and action contract

| Action | Required state | Result |
| --- | --- | --- |
| Submit | Draft | Validates contract and balance, then schedules a manager activity when possible |
| Approve | Submitted | Revalidates balance and accounts, deducts allocations, creates a draft move, records approver and date |
| Reject | Submitted | Marks the request rejected and completes related to-do activities |
| Reset to Draft | Submitted or Rejected | Returns the request to draft for editing |

Approval and rejection are exposed only to the Leave Encashment Manager group
in the form view and are also guarded by server-side state checks.

## Accounting entry

Approval creates one draft `account.move` through the selected general journal.
It contains two lines of equal value:

- debit: employer expense account;
- credit: employee payable account.

Posting, payment, reconciliation, reversal, and payroll integration remain
standard accounting responsibilities outside this module's automatic flow.

## Configuration parameters

The settings fields persist these keys through `ir.config_parameter`:

- `sam_leave_encashment.default_journal_id`
- `sam_leave_encashment.default_debit_account_id`
- `sam_leave_encashment.default_credit_account_id`

New requests read these defaults. Existing request values are not rewritten
when settings change.

## Security model

The Officer access list grants create, read, and write without delete. Its
record rule covers the user's employee and employees whose direct manager is
the user's employee. The Manager group implies Officer, has full model access,
and receives an unrestricted record rule.

The accounting group restriction in the form controls visibility of journal
and account fields. Approval still validates those values on the server.

## Automated coverage

The module contains 14 transaction tests covering:

- encashable leave type configuration;
- sequence generation;
- working-day, daily-rate, and amount calculations;
- positive-day validation;
- submission and approval state transitions;
- missing contract and insufficient balance checks;
- balanced journal entry creation;
- rejection and reset-to-draft behavior; and
- prevention of approval from an invalid state.

Run the tests in a disposable Odoo 18 test database using the deployment's
normal module-test process. Approval tests intentionally modify allocations and
create accounting entries inside the test transaction.
