# Activity Reply Thread

Activity Reply Thread gives scheduled activities a lightweight, secure reply
conversation. It is designed for teams that need context and follow-up directly
on an activity without moving the discussion to a separate channel.

## Highlights

- Reply directly from the chatter activity card.
- Read the complete conversation from the activity form.
- Limit replies to the activity creator and assigned internal user.
- Prevent new replies after an activity is closed.
- Support formatted, sanitized HTML messages.
- Keep the interface responsive and native to Odoo 18.

## Typical uses

- Clarify a sales follow-up before contacting a customer.
- Coordinate an approval or document review.
- Ask questions about an assigned operational task.
- Keep short handover notes attached to their scheduled action.
- Record decisions made while an activity is still in progress.

## How it works

1. Schedule an activity on any record that supports Odoo activities.
2. The activity creator or assigned internal user clicks **Reply**.
3. Enter a formatted reply and click **Send Reply**.
4. Open the activity form to review the conversation thread.

## Security

Reply records are protected by access controls and a participant-only record
rule. The server also validates participation and activity status whenever a
reply is created, so access is enforced independently of the user interface.

## Compatibility

- Odoo 18.0 Community and Enterprise
- Odoo.sh and self-hosted/on-premise deployments
- Dependency: `mail`
- License: LGPL-3

This add-on contains Python code and cannot be installed on Odoo Online (SaaS).

## Installation

Copy `sam_activity_reply_thread` into an Odoo add-ons directory, update the Apps
list, search for **Activity Reply Thread**, and click **Activate**.

After an upgrade, rebuild browser assets or perform a hard refresh if the new
Reply action is not immediately visible.

## Upgrade

Replace the existing module directory with the new release, restart Odoo,
update the Apps list, and upgrade **Activity Reply Thread**. Existing activity
replies are retained during a normal module upgrade.

## Uninstallation

Uninstall the module from the Apps screen before removing its source directory.
Uninstallation removes the module's stored activity reply records; export or
back up any replies that must be retained.

## Support

For reproducible defects in advertised functionality, use the support or order
discussion available from the Odoo Apps purchase page. Include the Odoo build,
hosting type, reproduction steps, and the relevant server traceback where
available. Customizations, migrations to other Odoo versions, and deployment
services are outside the module's standard scope.

## Important behavior

Replies belong to their activity. If Odoo permanently deletes an activity, its
replies are removed with it. Activity types configured to keep completed
activities retain the associated thread in read-only form.
