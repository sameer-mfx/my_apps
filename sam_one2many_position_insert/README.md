# One2many Position Insert for Odoo 18

`sam_one2many_position_insert` automatically adds a **+** action immediately
before the standard delete icon in compatible editable One2many list views.
Clicking the action creates a normal One2many record below the selected row and
resequences the active ordering field with Odoo's native relational-list
operations.

## Features

- Works automatically on compatible One2many lists after installation.
- Requires no per-app module, inherited view, or custom XML class.
- Inserts below saved or unsaved One2many rows.
- Supports saved and unsaved parent forms.
- Uses the standard One2many create, onchange, command, and resequence flow.
- Preserves inline editing, deletion, drag handles, sorting, and form saving.
- Follows the standard delete action's availability.
- Automatically hides for readonly fields, non-editable lists, missing create
  access, disabled delete access, and invalid sequence configuration.
- Leaves incompatible, readonly, non-editable, and Many2many lists unchanged.

## Requirements

- Odoo 18.0.
- An editable One2many `<list>`.
- A stored integer ordering field rendered with `widget="handle"`.

Persistent positional ordering requires a sequence field on the child model.
The module does not alter arbitrary business-model schemas at runtime.

## Automatic compatibility

No module-specific XML is required. The module detects the standard Odoo handle
field in an inline-editable One2many list:

```xml
<field name="line_ids">
    <list editable="bottom">
        <field name="sequence" widget="handle"/>
        <field name="name"/>
    </list>
</field>
```

The existing handle declaration identifies the ordering field. If a business
view already has this structure, installing the module is enough.

## Sales Order example

Odoo 18 Sales Order Lines already use an inline-editable One2many list with the
integer `sequence` field rendered as a handle. The plus action therefore
appears automatically after installing this module. No Sales-specific
dependency or view inheritance is needed.

## Models without an ordering field

Add one stored integer field to the child model and order the model by it:

```python
sequence = fields.Integer(default=10, index=True)
_order = "sequence, id"
```

Render it with `widget="handle"` in an inline-editable embedded list. This
schema change is necessary for the selected position to survive a reload.

## Supported scope

The action is automatically limited to inline-editable One2many lists with a
valid integer handle field and standard create/delete row actions. It is not
displayed in standalone list views, Many2many fields, readonly forms,
non-inline One2many lists, or lists without persistent ordering.

## License

OPL-1, as declared in the manifest.
