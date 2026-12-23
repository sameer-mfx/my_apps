# Installation and Configuration

## Requirements

- Odoo 18.0 Community or Enterprise.
- Odoo.sh or a self-hosted/on-premise server that accepts custom Python
  add-ons.
- Installed Time Off, Contracts, Invoicing, and Discuss dependencies.
- Administrator access for installation and configuration.

The module is not compatible with Odoo Online (SaaS), where custom Python
add-ons cannot be installed.

## Install

1. Copy the complete `sam_leave_encashment` directory into an Odoo add-ons
   path.
2. Restart Odoo if the server does not discover add-ons dynamically.
3. Open **Apps** and update the Apps list.
4. Search for **Leave Encashment**.
5. Select **Install**.

Do not rename the technical module directory during an upgrade. Its name is
part of the existing module identity and is referenced by XML identifiers and
configuration keys.

## Assign access

Open the relevant user from **Settings → Users & Companies → Users** and assign
one of these groups:

- **Leave Encashment Officer** for users who create and maintain their own
  requests or requests belonging to direct reports.
- **Leave Encashment Manager** for users who review all requests and approve
  or reject submitted requests.

Users who must view or change the journal and account fields also need
Accounting Manager or System Administrator access.

## Enable eligible leave types

1. Open **Time Off → Configuration → Time Off Types**.
2. Open a type that may be converted into cash.
3. Enable **Allow Encashment**.
4. Save the leave type.

Only enabled types are available on an encashment request.

## Configure accounting defaults

1. Open **Settings**.
2. Select the **Employees** settings area.
3. Find **Leave Encashment Defaults**.
4. Choose a general journal.
5. Choose the employer expense account used for the debit.
6. Choose the employee payable account used for the credit.
7. Save the settings.

These values populate new requests. Approval is blocked if any required
accounting value is missing.

## Prepare employee data

Each requesting employee needs:

- an Odoo user linked to the employee when self-service access is required;
- a manager linked to an internal user when manager activity notification is
  required;
- a running contract with a monthly wage;
- a work schedule on the contract or employee; and
- a validated allocation for an encashable leave type with enough remaining
  days.

## Validation checklist

Use non-production data for the first validation:

1. Create a draft request and confirm the contract, wage, work days, rate, and
   amount are calculated.
2. Confirm the request cannot exceed the available leave balance.
3. Submit the request and verify its state becomes **Submitted**.
4. Verify the employee's manager receives an activity when manager data is
   configured.
5. Approve with a Leave Encashment Manager.
6. Confirm the request becomes **Approved**, the allocation is reduced by the
   approved days, and a balanced draft journal entry is linked.
7. Review and post the entry using the normal accounting process only after
   confirming the configured accounts are correct.

Approval changes leave allocation data and creates an accounting record, so
perform that step only with suitable test data during validation.

## Upgrade

1. Back up the database and filestore.
2. Replace the module source while retaining the directory name
   `sam_leave_encashment`.
3. Restart Odoo.
4. Update the Apps list.
5. Upgrade **Leave Encashment**.
6. Repeat the relevant validation checks.

## Uninstall

Uninstall **Leave Encashment** from Apps before deleting its source directory.
Export or back up encashment records that must be retained, and review linked
journal entries before uninstalling from a live database.
