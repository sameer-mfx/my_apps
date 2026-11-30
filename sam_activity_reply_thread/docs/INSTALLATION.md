# Installation and Administration

## Requirements

- Odoo 19.0
- The standard Odoo `mail` module
- Internal users who work with scheduled activities

## Installation

1. Place `sam_activity_reply_thread` in an Odoo add-ons path.
2. Refresh the Apps list.
3. Search for **Activity Reply Thread**.
4. Select **Install**.

The `mail` dependency is declared in the module manifest and will be installed
automatically when required.

## Configuration

No setup is required. The reply action becomes available on scheduled activity
cards and in the activity form for eligible participants.

## Upgrade checklist

1. Back up the database.
2. Replace the module source with the new release.
3. Upgrade **Activity Reply Thread** from Apps.
4. Clear browser assets if the updated reply action is not immediately visible.
5. Verify the activity card, reply dialog, and conversation section.

## Uninstallation

Uninstalling the module removes its custom reply records and interface changes.
Export or back up any conversation data that must be retained before uninstalling.

## Troubleshooting

### The Reply action is not visible

Confirm that the activity is active and that the current user is either its
creator or assignee.

### A user cannot read an existing conversation

Confirm that the user is still an activity participant and has read access to
the underlying activity and document.

### The interface has not changed after an upgrade

Refresh the browser without cache and ensure the module upgrade completed
successfully so the backend asset bundle is rebuilt.
