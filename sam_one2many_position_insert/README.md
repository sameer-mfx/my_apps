# One2many Position Insert for Odoo 19

`sam_one2many_position_insert` automatically adds a **+** action immediately
before the standard delete icon in every compatible editable One2many list.
Selecting it creates a normal One2many record below that row and resequences
the active ordering field with Odoo's native relational-list operations.

## Features

- Works automatically after installation.
- Requires no per-app module, inherited view, custom XML attribute, or
  module-specific list class.
- Inserts below saved or unsaved One2many rows.
- Supports saved and unsaved parent forms.
- Uses the standard One2many create, onchange, command, and resequence flow.
- Preserves inline editing, deletion, drag handles, sorting, and form saving.
- Follows the standard delete icon's record-level visibility.
- Automatically hides for readonly fields, non-editable lists, missing create
  access, disabled delete access, and invalid sequence configuration.
- Leaves incompatible lists, standalone lists, and Many2many relations
  unchanged.

## Requirements

- Odoo 19.0
- An editable One2many `<list>`.
- A stored integer ordering field rendered with `widget="handle"`.

Persistent positional ordering requires a sequence field on the child model.
The module does not alter arbitrary business-model schemas at runtime.

## Automatic compatibility

No module-specific XML is needed. A normal ordered One2many list is detected
from Odoo's native renderer metadata:

```xml
<field name="line_ids">
    <list editable="bottom">
        <field name="sequence" widget="handle"/>
        <field name="name"/>
    </list>
</field>
```

The action appears only when this is an editable One2many relation, creation
and standard row actions are available, and `sequence` is the active integer
handle field.

## Sales Order example

Odoo 19 Sales Order Lines already provide an inline-editable One2many list, an
integer `sequence` field, a handle widget, creation, and standard row actions.
The plus action therefore works automatically when Sales is installed. This
module neither depends on Sales nor changes its views.

## Models without an ordering field

Add one stored integer field to the child model and order the model by it:

```python
sequence = fields.Integer(default=10, index=True)
_order = "sequence, id"
```

Render it with `widget="handle"`. This business-model schema is necessary for
the selected position to survive a reload; this module never adds fields to
business models dynamically.

## Supported scope

The action is limited to inline-editable One2many lists with a valid integer
handle field. It is not displayed in standalone list views, Many2many fields,
readonly forms, non-inline One2many lists, lists with creation or row actions
disabled, or lists without persistent ordering.

## License

OPL-1, as declared in the manifest.
