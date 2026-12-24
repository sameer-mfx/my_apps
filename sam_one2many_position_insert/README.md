# One2many Position Insert for Odoo 17

`sam_one2many_position_insert` automatically adds a compact **+** action before
the standard delete icon in every compatible inline-editable One2many tree.
Selecting it creates a normal virtual One2many record, opens that record in
inline edit mode, and moves it immediately below the selected row using Odoo's
native relational-list operations.

## Features

- Works automatically after installation.
- Supports saved and virtual One2many rows.
- Supports saved and unsaved parent forms.
- Preserves normal defaults, onchanges, required-field validation, commands,
  editing, deletion, drag handles, sorting, and saving.
- Uses the list's native integer handle field for persistent positioning.
- Prevents duplicate insertion from repeated clicks.
- Requires no per-application module, inherited view, model registration,
  custom XML attribute, or module-specific XML class.
- Leaves incompatible, readonly, unordered, non-editable, standalone, and
  Many2many lists unchanged.

## Compatibility requirements

The action appears only when Odoo reports all of the following:

- the renderer belongs to a One2many relation;
- the embedded tree is inline editable;
- the field is writable and record creation is permitted;
- the standard row delete action is available;
- the tree has an active integer field rendered with `widget="handle"`;
- the relational list supports native record creation and resequencing.

## No XML configuration

A normal Odoo 17 One2many tree works without any module-specific marker:

```xml
<field name="line_ids">
    <tree editable="bottom">
        <field name="sequence" widget="handle"/>
        <field name="name"/>
    </tree>
</field>
```

Install the module and refresh the backend assets. Compatible lists are
detected from Odoo's native renderer and relational-list metadata.

## Standard Sales Order Lines

Odoo 17 Sales Order Lines already use an inline-editable One2many tree with an
integer `sequence` handle and standard create/delete actions. When Sales is
installed, the insertion icon therefore appears automatically. This module
does not depend on Sales and does not modify the Sales Order view.

## Models without an ordering field

Persistent positioning requires the child model to provide a stored integer
ordering field, for example:

```python
sequence = fields.Integer(default=10, index=True)
_order = "sequence, id"
```

Render that existing field with `widget="handle"` in the embedded tree. No
module-specific class or attribute is needed.

## Supported scope

The action is intentionally limited to ordered inline-editable One2many trees.
It remains hidden in standalone tree views, Many2many fields, readonly forms,
non-inline trees, create-disabled or delete-disabled trees, and trees without a
valid integer handle field.

## License

Odoo Proprietary License v1.0 (OPL-1), as declared in the manifest.
