# Leave Encashment for Odoo 18

Leave Encashment gives employees and HR teams a controlled way to convert
eligible, unused leave days into monetary compensation. It combines contract-
based calculations, manager approval, leave allocation deduction, accounting,
activities, and chatter in one Odoo workflow.

## Highlights

- Mark individual Time Off types as eligible for encashment.
- Calculate the daily rate from the employee's running contract and work
  schedule.
- Validate the available balance when a request is submitted and approved.
- Notify the employee's manager with a scheduled activity.
- Deduct approved days from validated leave allocations.
- Create a balanced draft journal entry for accountant review.
- Configure default journal and accounts from Odoo Settings.
- Keep request changes and communication in the chatter.
- Separate employee/officer access from manager approval access.

## Workflow

1. An employee or officer creates a draft encashment request.
2. Odoo displays the available balance and calculates the amount.
3. The request is submitted for approval.
4. A Leave Encashment Manager approves or rejects the request.
5. Approval deducts the leave days and creates a draft journal entry.
6. An accountant reviews and posts the journal entry using the normal Odoo
   accounting process.

The state flow is **Draft → Submitted → Approved / Rejected**. A submitted or
rejected request can be reset to draft when it needs correction.

## Before using the module

- Enable **Allow Encashment** on each eligible leave type.
- Give each requesting employee a running contract with a wage and work
  schedule.
- Make sure the employee has a validated allocation with enough remaining
  balance.
- Configure a general journal, employer expense account, and employee payable
  account under **Settings → Employees → Leave Encashment Defaults**.
- Assign the appropriate Leave Encashment security group to each user.

See [Installation and Configuration](docs/INSTALLATION.md) for the complete
setup and validation checklist.

## Security

| Group | Record scope | Permissions |
| --- | --- | --- |
| Leave Encashment Officer | Own requests and requests from direct reports | Create, read, and write |
| Leave Encashment Manager | All encashment requests | Create, read, write, delete, approve, and reject |

Journal and account fields are shown only to Accounting Managers and System
Administrators. Approval remains server-validated even when defaults were used
to populate those fields.

## Accounting behavior

Approval creates a balanced journal entry in **draft**. The module does not
post the entry or make a payment automatically. An accountant remains in
control of review, posting, reconciliation, and payment.

The debit uses the configured employer expense account and the credit uses the
configured employee payable account. The approved request links directly to
its journal entry.

## Compatibility

- Odoo 18.0 Community and Enterprise
- Odoo.sh and self-hosted/on-premise deployments
- Dependencies: `hr_holidays`, `hr_contract`, `account`, and `mail`
- License: OPL-1

This add-on contains Python code and cannot be installed on Odoo Online (SaaS).

## Installation

Copy `sam_leave_encashment` into an Odoo add-ons directory, update the Apps
list, search for **Leave Encashment**, and click **Install**. Complete the
configuration checklist before processing the first live request.

## Upgrade

Back up the database, replace the existing module directory with the new
release, restart Odoo, update the Apps list, and upgrade **Leave Encashment**.
Keep the technical module name and existing model and field identifiers intact
so stored requests and configuration remain available.

## Uninstallation

Uninstall the module from the Apps screen before removing its source directory.
Uninstallation removes the module's encashment records and custom metadata;
back up or export any information that must be retained. Review linked journal
entries and accounting records before uninstalling from a production database.

## Documentation

- [Installation and Configuration](docs/INSTALLATION.md)
- [User Guide](docs/USER_GUIDE.md)
- [Technical Guide](docs/TECHNICAL_GUIDE.md)
- [Changelog](CHANGELOG.md)

## Technical identity

- Technical module name: `sam_leave_encashment`
- Main model: `hr.leave.encashment`
- Current version: `18.0.1.1.0`
- Reference format: `ENC/<year>/<sequence>`
- Author and maintainer: Sameer

## Support

For reproducible defects in advertised functionality, use the support or order
discussion available from the Odoo Apps purchase page. Include the Odoo build,
hosting type, reproduction steps, and relevant server traceback where
available. Customizations, deployment work, and migrations to other Odoo
versions are outside the standard module scope.
