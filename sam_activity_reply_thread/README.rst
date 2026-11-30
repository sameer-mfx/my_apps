Activity Reply Thread
=====================

Activity Reply Thread gives every scheduled activity a focused conversation
between its creator and assignee. Teams can clarify requirements, record short
updates, and keep decisions beside the action that prompted them.

Key features
------------

* Adds a **Reply** action to activity cards in the chatter.
* Shows the full reply thread in the activity form.
* Displays the author, avatar, timestamp, and rich-text message for every reply.
* Restricts the thread to the activity creator and current assignee.
* Prevents replies to closed activities and rejects empty messages.
* Works with activities on any Odoo model that supports scheduled activities.
* Uses responsive backend styling and Odoo's standard dialog workflow.

Typical uses
------------

* Sales representatives can clarify a follow-up before contacting a lead.
* Project teams can discuss the exact next action without creating a separate
  channel.
* Managers can ask for a status update directly on an assigned activity.
* Operations teams can preserve concise handover notes with the task context.

Installation
------------

Install **Activity Reply Thread** from Apps. The standard ``mail`` dependency is
installed automatically when required. No configuration is needed.

How to use
----------

1. Open any record with a chatter, such as a contact, opportunity, or task.
2. Schedule an activity and assign it to an internal user.
3. Click **Reply** on the activity card.
4. Enter a message and click **Send Reply**.
5. Open the activity to review the complete conversation.

Access and privacy
------------------

Only active internal users who created the activity or are currently assigned
to it may read or add replies. Message authors are assigned by the server and
cannot be spoofed. Replies are read-only after posting.

Activity lifecycle
------------------

Replies follow the lifecycle of their parent activity. When an activity type is
configured to keep completed activities, its reply thread remains attached to
the archived activity. When Odoo deletes a completed activity, its associated
reply thread is also removed.

Compatibility
-------------

* Odoo 17.0 Community and Enterprise
* Backend user interface
* Dependency: Mail / Discuss framework

License
-------

LGPL-3

