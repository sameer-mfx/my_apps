# One2many Position Insert for Odoo 17

`sam_one2many_position_insert` adds an opt-in **+** action immediately before the
standard delete icon in editable One2many tree views. Clicking the action
creates a normal One2many record below the selected row and resequences the
configured ordering field with Odoo's native relational-list operations.

## Features

- Explicitly enabled per embedded tree through XML.
- Inserts below saved or unsaved One2many rows.
- Supports saved and unsaved parent forms.
- Uses the standard One2many create, onchange, command, and resequence flow.
- Preserves inline editing, deletion, drag handles, sorting, and form saving.
- Follows the standard delete action's access and visibility.
- Automatically hides for readonly fields, non-editable trees, missing create
  access, disabled delete access, and invalid sequence configuration.
- Does not affect trees that do not opt in.

## Requirements

- Odoo 17.0.
- An editable One2many `<tree>`.
- A stored integer ordering field rendered with `widget="handle"`.

Persistent positional ordering requires a sequence field on the child model.
The module does not alter arbitrary business-model schemas at runtime.

## XML configuration

Add the schema-safe opt-in class to the embedded tree. The module automatically
uses that tree's active handle field:

```xml
<field name="line_ids">
    <tree editable="bottom" class="o_sam_one2many_position_insert">
        <field name="sequence" widget="handle"/>
        <field name="name"/>
    </tree>
</field>
```

Using the standard `class` attribute keeps the view valid against Odoo 17's
server-side tree-view schema. The existing handle declaration documents the
ordering field and no custom XML attribute is required.

## Sales Order example

Sales Order Lines already provide a `sequence` handle field. Enable the action
from a small view inheritance in a Sales customization module:

```xml
<record id="sale_order_form_position_insert" model="ir.ui.view">
    <field name="name">sale.order.form.position.insert</field>
    <field name="model">sale.order</field>
    <field name="inherit_id" ref="sale.view_order_form"/>
    <field name="arch" type="xml">
        <xpath expr="//field[@name='order_line']/tree" position="attributes">
            <attribute name="class" add="o_sam_one2many_position_insert" separator=" "/>
        </xpath>
    </field>
</record>
```

That customization depends on `sam_one2many_position_insert` and the relevant
Sales modules. No custom JavaScript is required.

## Models without an ordering field

Add one stored integer field to the child model and order the model by it:

```python
sequence = fields.Integer(default=10, index=True)
_order = "sequence, id"
```

Render it with `widget="handle"`, then add the opt-in class to the embedded
tree. This schema change is necessary for the selected position to survive a
reload.

## Supported scope

The action is intentionally limited to inline-editable One2many trees with a
valid handle field. It is not displayed in standalone tree views, Many2many
fields, readonly forms, non-inline One2many trees, or trees without persistent
ordering.

## License

Odoo Proprietary License v1.0 (OPL-1), as declared in the manifest.
