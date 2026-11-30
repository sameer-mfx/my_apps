# Sameer Odoo 19 Addons

This workspace contains Odoo 19 addons using the `sam_` technical prefix.

## Activity Reply Thread

`sam_activity_reply_thread` adds participant-only conversations to scheduled
activities. Users can reply from activity cards or the activity form and keep
the complete conversation attached to its activity.

## One2many Position Insert

`sam_one2many_position_insert` adds an opt-in plus action to inline-editable
One2many lists. It inserts a new record directly below the selected row and
uses the list's integer handle field to preserve ordering.

Enable it with the schema-safe list class:

```xml
<list editable="bottom" class="o_sam_one2many_position_insert">
    <field name="sequence" widget="handle"/>
    <field name="name"/>
</list>
```

Both addons target Odoo 19.0 and declare the LGPL-3 license.
