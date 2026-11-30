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
- Dependency: `mail`
- License: LGPL-3

## Installation

Copy `sam_activity_reply_thread` into an Odoo add-ons directory, update the Apps
list, search for **Activity Reply Thread**, and click **Activate**.

After an upgrade, rebuild browser assets or perform a hard refresh if the new
Reply action is not immediately visible.

## Important behavior

Replies belong to their activity. If Odoo permanently deletes an activity, its
replies are removed with it. Activity types configured to keep completed
activities retain the associated thread in read-only form.
