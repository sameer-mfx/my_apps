# Installation and Configuration

## Requirements

- Odoo 18.0.
- An inline-editable One2many list.
- A stored integer ordering field rendered with `widget="handle"`.

## Installation

1. Place `sam_one2many_position_insert` in an Odoo add-ons path.
2. Refresh the Apps list.
3. Search for **One2many Position Insert**.
4. Select **Install**.

The plus action becomes available automatically on compatible lists after the
module and its browser assets are loaded.

## Compatibility structure

No module-specific class or inherited view is required. An eligible embedded
list uses the standard Odoo structure below:

```xml
<field name="line_ids">
    <list editable="bottom">
        <field name="sequence" widget="handle"/>
        <field name="name"/>
    </list>
</field>
```

If the list already has this structure, install or upgrade only
`sam_one2many_position_insert`, then refresh the browser assets. A plus icon
appears immediately before the standard delete icon on eligible rows.

## Validation checklist

1. Open a saved parent record and insert below a middle row.
2. Enter all required child values and save the parent.
3. Reload and verify the new line remains in the selected position.
4. Repeat on a new, unsaved parent when that workflow is used.
5. Confirm the action is absent when the field is readonly.

## Upgrade and troubleshooting

Back up the database, replace the source, upgrade **One2many Position Insert**,
and refresh browser assets. If the plus icon is missing, verify that the list
is inline editable, the relation is One2many, create and delete are allowed,
and a stored integer handle field is present.
