# Technical Guide

## Architecture

The module patches the Odoo 17 `ListRenderer` and extends its existing record
row template. It does not replace the renderer, the One2many field component,
or the standard delete action.

The plus action is rendered inside the same action cell and immediately before
the standard delete button. It is enabled only when Odoo's native One2many
delete action is enabled, so the insert and delete controls share the same
readonly and access conditions.

## Insertion flow

1. Flush pending changes from the currently edited line.
2. Ensure the integer handle field is the active positional order when the
   embedded tree has not declared an explicit order.
3. Ask the embedded relational list to create a normal virtual row at the
   bottom using `addNewRecord`.
4. Ask the same list to `resequence` that virtual row after the selected row.
5. Let the standard parent onchange and One2many command flow persist the
   result when the parent form is saved.

Both methods are standard Odoo 17 relational-list operations and accept virtual
record identifiers. No child record is created early on the server, so the flow
works with an unsaved parent form.

## Visibility contract

The plus action requires all of the following:

- `o_sam_one2many_position_insert` is present in the embedded `<tree>` class;
- the renderer is displaying a One2many field (not a Many2many field);
- inline editing is enabled;
- the One2many field is not readonly;
- create access is available;
- delete access is available;
- the configured field is the tree's active integer handle field.

If any condition is false, the module leaves the standard row unchanged.

## Sequence behavior

Odoo's resequence operation recalculates the handle values required to maintain
the visible order. Existing business fields are not copied or rewritten. Only
the configured ordering field can change on affected rows.

## Paging and sorting

Use the handle field as the primary order. When no order is active, the module
selects the handle field before inserting; an explicit `default_order` may
also be used. Arbitrary user sorting by another column is switched back to the
handle order before the positional insertion is applied.

## Automated coverage

Odoo 17 QUnit tests cover:

- insertion after the selected saved row;
- unsaved parent and virtual child records;
- disabled delete access;
- readonly fields;
- missing create access;
- missing handle configuration;
- repeated renderings of the same One2many field with different tree options;
- Many2many exclusion;
- trees that do not opt in.

The sellable build was additionally exercised in a live Odoo 17 browser with
saved and unsaved parents, save/reload verification, repeated field renderings,
and the readonly/create/delete/no-handle safeguards.
