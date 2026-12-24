# Technical Guide

## Architecture

The module patches the Odoo 17 `ListRenderer` and extends
`web.ListRenderer.RecordRow`. It does not replace the renderer, the One2many
field component, the relational model, or the standard delete action.

The plus button is inserted immediately before the normal delete button. Its
`o_sam_one2many_position_insert` class is used only for button styling and DOM
selection; it is never required in a list architecture.

## Odoo 17 APIs used

For embedded x2many trees, Odoo 17 uses `StaticList`. The renderer provides its
own active column metadata, while the list derives `handleField` from the
standard handle-widget metadata and provides `addNewRecord`, `leaveEditMode`,
`sortBy`, `canResequence`, and `resequence`. The module requires the renderer's
single active `widget="handle"` column to match the list's `handleField`. This
renderer-level check prevents handle metadata from leaking when the same
One2many field is displayed more than once. The renderer also exposes the
active relation type, inline-editable state, readonly state, create permission,
and standard row actions.

The module checks these native values at render time and does not maintain a
business-model registry.

## Automatic visibility contract

The plus action requires all of the following:

- the renderer belongs to an x2many field whose action type is `one2many`;
- inline editing is enabled and the field is not readonly;
- create access and the standard delete/unlink row action are available;
- `handleField` is active and references an integer field;
- `addNewRecord` and `resequence` are available on the relational list;
- the selected record belongs to the currently rendered list.

This naturally excludes readonly fields, non-inline trees, Many2many fields,
standalone list views, disabled create/delete actions, and trees without a
valid integer handle.

## Insertion flow

1. Recheck eligibility when the user selects the icon.
2. Mark and disable the button to block repeated clicks.
3. Flush pending local changes from any edited line.
4. Leave edit mode without abandoning an invalid required row.
5. Re-resolve the selected record in the current list.
6. If needed, activate the handle field as the list's positional order.
7. Create a normal virtual row at the bottom in edit mode with
   `addNewRecord`.
8. Move that virtual row directly after the selected row with `resequence`.
9. Re-enable the button in a `finally` block.

No child record is created directly on the server. Defaults, onchanges,
validation, and parent One2many commands continue through Odoo's normal flow.

## Sequence and sorting behavior

Odoo's resequence operation changes only the integer ordering values needed to
persist the visible order. Existing business fields are not copied or
rewritten. If another sort is active, the module switches back to the handle
field before applying positional insertion.

## Standard Sales Order Lines

The Odoo 17 Sales Order form uses an inline-editable `order_line` One2many with
an integer `sequence` handle and standard create/delete actions. It is detected
automatically when Sales is present. This module keeps `web` as its only
dependency and does not inherit or alter the Sales view.

## Automated coverage

Odoo 17 frontend tests cover saved insertion, saved order, unsaved parents,
virtual rows, non-inline and readonly states, disabled create/delete actions,
automatic activation, missing handles, Many2many and standalone rejection,
required-field validation, repeated clicks, consecutive insertion, and
per-renderer handle isolation.
