One2many Position Insert
========================

Purpose
-------

One2many Position Insert automatically lets users create a new inline
One2many row directly below any existing row. It removes the extra step of
adding at the bottom and dragging the line into place.

Main features
-------------

* automatic support for every compatible ordered inline-editable One2many;
* precise insertion below saved and virtual rows;
* saved and unsaved parent-form support;
* native Odoo 17 defaults, onchanges, validation, commands, and saving;
* normal deletion, drag handles, sorting, and bottom-line creation preserved;
* safeguards for readonly, non-inline, create-disabled, delete-disabled,
  Many2many, standalone, and missing-handle configurations;
* no per-application module, inherited view, or module-specific XML marker.

Requirements
------------

The target field must be an inline-editable One2many tree with a stored integer
ordering field rendered through the standard ``handle`` widget.

No configuration
----------------

A standard Odoo 17 architecture works as-is::

    <field name="line_ids">
        <tree editable="bottom">
            <field name="sequence" widget="handle"/>
            <field name="name"/>
        </tree>
    </field>

Compatible lists are detected automatically from Odoo's native renderer and
relational-list metadata.

User workflow
-------------

Open the parent form, select the plus icon beside the row that should precede
the new line, complete the inline fields, and save normally. The module stores
the line at the selected position and resequences the ordering field.

Compatibility and support
-------------------------

This release targets Odoo 17.0 and depends only on ``web``. Support is provided
by the module publisher through the Odoo Apps purchase and support channel.
