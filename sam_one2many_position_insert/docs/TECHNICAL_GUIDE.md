# Technical Guide

## Architecture

The module patches the Odoo 18 `ListRenderer` and extends its existing record
row template. It does not replace the renderer, the One2many field component,
or the standard delete action.

The plus action is rendered inside the same action cell and immediately before
the standard delete button. It is only rendered when Odoo's One2many delete
action is available, so readonly and access-related behavior remains aligned
with the standard row controls.

Compatibility is discovered from the renderer and relational-list metadata.
The module does not require business-app dependencies, per-model registrations,
or a marker class in each embedded list.

## Insertion flow

1. Flush pending changes from the currently edited line.
2. Ask the embedded relational list to create a normal virtual row at the
   bottom using `addNewRecord`.
3. Ask the same list to `resequence` that virtual row after the selected row.
4. Let the standard parent onchange and One2many command flow persist the
   result when the parent form is saved.

Both methods are standard Odoo 18 relational-list operations and accept virtual
record identifiers. No child record is created early on the server, so the flow
works with an unsaved parent form.

## Visibility contract

The plus action requires all of the following:

- the renderer is displaying a One2many field (not a Many2many field);
- inline editing is enabled;
- the One2many field is not readonly;
- create access is available;
- delete access is available;
- the configured field is the list's active integer handle field.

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
- non-inline-editable lists;
- disabled delete access;
- readonly fields;
- missing create access;
- missing handle configuration;
- Many2many exclusion;
- automatic activation on a compatible unmodified One2many list.
