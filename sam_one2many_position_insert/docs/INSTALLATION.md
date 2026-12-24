# Installation and Configuration

## Requirements

- Odoo 17.0.
- The `web` module.
- For each automatically supported field: an inline-editable One2many tree
  with a stored integer ordering field rendered through `widget="handle"`.

## Installation

1. Place `sam_one2many_position_insert` in an Odoo add-ons path.
2. Refresh the Apps list.
3. Search for **One2many Position Insert**.
4. Select **Install**.
5. Refresh the browser assets.

The feature works automatically after installation. No per-application module,
inherited view, model registry, custom attribute, or module-specific XML class
is required.

## Compatible tree example

This standard Odoo 17 architecture is sufficient:

```xml
<field name="line_ids">
    <tree editable="bottom">
        <field name="sequence" widget="handle"/>
        <field name="name"/>
    </tree>
</field>
```

The module detects compatibility from Odoo's native renderer metadata. It does
not alter incompatible lists.

## Validation checklist

1. Open a saved parent record and insert below a middle row.
2. Complete all required child fields and save the parent.
3. Reload and verify the new line remains in the selected position.
4. Repeat on a new, unsaved parent form when that workflow is used.
5. Confirm the icon is absent in readonly and non-inline states.
6. Confirm normal deletion, drag handles, sorting, and **Add a line** remain
   available.

## Upgrade and troubleshooting

Back up the database, replace the source, upgrade **One2many Position Insert**,
and refresh browser assets. If the plus icon is missing, verify that the field
is an inline-editable One2many, create and delete actions are allowed, and a
stored integer field is rendered with `widget="handle"`.

No Sales, Purchase, Inventory, or other business application dependency is
needed.
