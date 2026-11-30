# Activity Reply Thread for Odoo 19

`sam_activity_reply_thread` adds secure, activity-level conversations to Odoo
scheduled activities. The activity creator and current assignee can reply from
the chatter card, review the complete thread in the activity form, and keep
short follow-ups attached to the work item that prompted them.

## Main features

- Reply action on native Odoo activity cards.
- Rich-text reply wizard inside the current business document.
- Author and timestamp shown for every response.
- Participant-only access enforced by record rules and server validation.
- Reply history retained when an activity is completed.
- No external services, API keys, or configuration.

## Typical uses

- Clarify the expected result of a scheduled call or meeting.
- Record a brief progress update before an activity is completed.
- Keep approvals and follow-up decisions beside the originating activity.
- Preserve a compact conversation without creating a separate Discuss thread.

## Requirements and installation

- Odoo 19.0.
- Standard `mail` module.

Copy the module into an add-ons path, refresh the Apps list, and install
**Activity Reply Thread**. See `docs/INSTALLATION.md` for administration and
upgrade guidance and `docs/USER_GUIDE.md` for the complete user workflow.

## Data and privacy

Replies are stored in the Odoo database. The module does not transmit activity
or reply data to an external service.

## License

LGPL-3, as declared in the manifest.
