# Technical Guide

## Package identity

- Technical name: `sam_leave_encashment`
- Odoo version: 19.0
- License: OPL-1
- Main model: `hr.leave.encashment`
- Inherited models: `hr.leave.type`, `res.config.settings`

## Dependencies

- `hr_holidays` supplies leave types, balances, allocations, and Employee
  Version integration.
- `account` supplies journals, accounts, and journal entries.
- `mail` supplies chatter and activity tracking.

## Main model

`hr.leave.encashment` inherits `mail.thread` and `mail.activity.mixin`. It
stores the employee, active Employee Version, leave type, requested days,
calculated rate and amount, approval details, accounting configuration, linked
journal entry, company, and workflow state.

The model retains the module's original business methods and validation flow.
The package rename changes only module-qualified external references and
configuration keys.

## Inherited models

`hr.leave.type` receives the `is_encashable` setting used by the request's
leave-type domain.

`res.config.settings` exposes company-independent configuration parameters for
the default journal, employer expense account, and employee payable account.
The parameters use the `sam_leave_encashment` namespace.

## Workflow

1. A request is created in draft with a sequence-generated reference.
2. Onchanges and computed fields derive employee, balance, rate, and amount
   values from native Odoo records.
3. Submission validates the employee version and available balance and creates
   a manager activity.
4. Approval repeats the balance validation, deducts the leave allocation,
   creates a balanced draft journal entry, records the approver and date, and
   completes the activity.
5. Rejection records the state and completes the activity without creating an
   accounting entry.

## Security

The module defines Officer and Manager groups under an Odoo 19 privilege.
Access-control entries grant model operations, while record rules restrict
Officer visibility and allow Managers to work with all encashment requests.
Approval and rejection also perform server-side manager checks.

## Data and views

- `data/sequence_data.xml` defines the request reference sequence.
- `data/account_data.xml` supplies the module's accounting-related data.
- `views/hr_leave_encashment_views.xml` defines list, form, search, and actions.
- `views/hr_leave_type_views.xml` adds the leave-type eligibility control.
- `views/res_config_settings_views.xml` adds accounting defaults to Settings.
- `views/menu_views.xml` adds employee and manager navigation under Time Off.

## Tests

The test package covers request calculation and validation, submission,
manager authorization, approval, rejection, journal-entry creation, activity
handling, and access behavior. Run it with the standard Odoo test runner using
the `sam_leave_encashment` module tag or by installing the module in a test
database with tests enabled.

## Extension guidance

- Extend `hr.leave.encashment` with `_inherit` instead of replacing its
  workflow methods.
- Reuse existing state actions when adding notifications or integrations.
- Keep journal entries in draft unless a separate, explicit accounting policy
  requires posting.
- Preserve company consistency and the dual balance validation when extending
  the approval flow.
