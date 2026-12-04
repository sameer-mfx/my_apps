# Technical Guide

## Architecture

The module patches the Odoo 19 `ListRenderer` and extends its existing record
row template. It does not replace the renderer, the One2many field component,
or the standard delete action.

The plus action is rendered inside the same action cell and immediately before
the standard delete button. The standard per-record `hasDeleteButton` result is
reused, so a delete control's `invisible` expression governs both actions. Its
`o_sam_one2many_position_insert` class styles only the generated button and is
never an XML activation marker.

Odoo 19 business widgets can select a primary-inherited record-row template,
as Sales Order Lines does. Primary templates created before this module's base
template extension do not inherit later changes. A renderer lifecycle fallback
therefore synchronizes the same button into those native action cells after
mount and patch. It only acts when a real standard delete button and every
compatibility condition are present; it does not register business widgets or
depend on their modules.

## Insertion flow

1. Recheck compatibility and guard the selected record against repeated clicks.
2. Flush pending changes and ask Odoo to leave the currently edited row without
   abandoning invalid values.
3. Resolve the selected record again from the currently rendered list.
4. Ask the embedded relational list to create a normal virtual row at the
   bottom using `addNewRecord`.
5. Ask the same list to `resequence` that virtual row after the selected row.
6. Let the standard parent onchange and One2many command flow persist the
   result when the parent form is saved.

Both methods are standard Odoo 19 relational-list operations and accept virtual
record identifiers. No child record is created early on the server, so the flow
works with an unsaved parent form.

## Visibility contract

The plus action requires all of the following:

- the renderer is displaying a One2many field (not a Many2many field);
- inline editing is enabled;
- the One2many field is not readonly;
- create access is available;
- the configured field is the list's active integer handle field;
- native record creation and resequencing operations are available;
- the selected record belongs to the currently rendered relational list;
- the standard delete action is visible for the row.

If any condition is false, the module leaves the standard row unchanged.

## Sequence behavior

Odoo's resequence operation recalculates the handle values required to maintain
the visible order. Existing business fields are not copied or rewritten. Only
the configured ordering field can change on affected rows.

## Paging and sorting

Use the handle field as the primary order. Odoo automatically derives the
embedded list order from a handle field; an explicit `default_order` may also
be used when needed. Arbitrary user sorting by another column disables reliable
positional meaning and should not be combined with row insertion.

## Automated coverage

Frontend tests cover:

- insertion after the selected saved row;
- unsaved parent and virtual child records;
- per-record delete invisibility;
- disabled delete access;
- readonly fields;
- missing create access;
- missing handle configuration;
- Many2many exclusion;
- automatic activation without custom XML;
- non-inline and standalone list exclusion;
- required-field validation and onchange retention;
- saved order persistence and rapid-click protection.
