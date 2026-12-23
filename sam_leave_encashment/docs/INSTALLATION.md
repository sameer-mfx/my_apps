# Installation and Administration

## Requirements

- Odoo 19.0 Community or Enterprise
- Time Off (`hr_holidays`)
- Accounting (`account`)
- Discuss (`mail`)

The dependencies are declared in the manifest and Odoo installs them when
required.

## Installation

1. Copy `sam_leave_encashment` into an Odoo add-ons path.
2. Restart Odoo if the server does not watch the add-ons directory.
3. Open **Apps** and select **Update Apps List**.
4. Search for **Leave Encashment**.
5. Select **Install**.

## Initial configuration

### Enable eligible leave types

1. Open **Time Off → Configuration → Leave Types**.
2. Open a leave type that employees may encash.
3. Enable **Allow Encashment**.
4. Save the leave type.

Only enabled leave types are available on an encashment request.

### Configure accounting defaults

1. Open **Settings → Employees**.
2. Locate **Leave Encashment Defaults**.
3. Select the default journal.
4. Select the employer expense account.
5. Select the employee payable account.
6. Save the settings.

These defaults populate new requests and can be changed on an individual
request by an authorized user.

### Verify employee information

Each employee who submits a request needs an active Employee Version with a
wage and working schedule. These values drive the automatic per-day rate.

## Access roles

- **Encashment Officer** manages their own requests and requests for direct
  reports, subject to the supplied record rules.
- **Encashment Manager** manages all requests and can approve or reject them.

Assign the appropriate role from the user's access-rights form before testing
the approval workflow.

## Upgrade

1. Back up the database.
2. Replace the existing `sam_leave_encashment` source with the new release.
3. Restart Odoo.
4. Upgrade **Leave Encashment** from Apps or with the standard Odoo upgrade
   command.
5. Verify the settings, access roles, and one complete request workflow.

## Uninstallation

Before uninstalling, back up or export any encashment records and accounting
information that must be retained. Uninstallation can remove module-owned
records and metadata.

## Troubleshooting

### A leave type is missing from the request

Confirm that **Allow Encashment** is enabled on that leave type.

### The rate is zero or submission is blocked

Confirm that the employee has an active Employee Version with a wage and a
working schedule.

### Approval cannot create a journal entry

Confirm that the journal, employer expense account, and employee payable
account are configured and valid for the request's company.

### A user cannot approve a request

Confirm that the user belongs to **Encashment Manager** and has the applicable
Time Off and Accounting permissions.
