# Activity Reply Thread — User Guide

## Purpose

Activity Reply Thread adds a small conversation to each scheduled activity. It
is useful when an activity requires clarification or a short follow-up between
the person who created it and the person responsible for completing it.

Typical uses include:

- clarifying the expected outcome of a call or meeting;
- recording a brief update before the due date;
- asking the activity creator for missing information;
- keeping a decision beside the activity that prompted it;
- reviewing the history of a completed follow-up.

## Who can participate

Only active internal users who are either:

1. the creator of the activity; or
2. the user currently assigned to the activity.

Other users cannot read or create replies, even if they know the reply record's
identifier. Public and portal users are excluded.

## Sending a reply from the chatter

1. Open a document that displays scheduled activities in its chatter.
2. Locate the activity.
3. Select **Reply**.
4. Enter the message in the reply dialog.
5. Select **Send Reply**.

The reply action appears only while the activity is active and the current user
is a participant.

## Sending a reply from the activity form

1. Open the activity.
2. Review existing messages under **Conversation**.
3. Select **Reply**.
4. Enter and send the message.

## Completed activities

Odoo 19 retains completed activities as inactive records. Existing replies stay
available for review, but the module blocks new replies after completion.

## Data stored

Each reply stores:

- the related activity;
- the author;
- the HTML-formatted message body;
- Odoo's standard creation timestamp.

The server always replaces a supplied author with the currently authenticated
user to protect author integrity.

## Security

The module combines model access controls, a participant-only record rule, and
server-side validation. Reply content remains inside the Odoo database and is
not sent to an external service.

## Functional scope

The module does not send emails or push notifications. It provides a focused
activity conversation and is not intended to replace Odoo Discuss or chatter
messages.
