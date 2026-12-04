One2many Position Insert
========================

Purpose
-------

One2many Position Insert lets users create a new inline One2many row directly
below any existing row. It removes the extra step of adding at the bottom and
then dragging the line into place.

Main features
-------------

* precise insertion below saved and virtual One2many rows;
* support for saved and unsaved parent forms;
* native Odoo 17 create, onchange, sequence, and save behavior;
* automatic handling of lists without an active sequence sort;
* safeguards for readonly, create-disabled, delete-disabled, Many2many, and
  missing-handle configurations;
* opt-in activation, leaving every other tree unchanged.

Requirements
------------

The target field must be an inline-editable One2many tree with a stored integer
ordering field rendered through the ``handle`` widget.

Configuration
-------------

Add the opt-in class to the target tree::

    <field name="line_ids">
        <tree editable="bottom" class="o_sam_one2many_position_insert">
            <field name="sequence" widget="handle"/>
            <field name="name"/>
        </tree>
    </field>

User workflow
-------------

Open the parent form, select the plus icon beside the row that should precede
the new line, complete the inline fields, and save normally. The module stores
the line at the selected position and resequences the ordering field.

Compatibility and support
-------------------------

This release targets Odoo 17.0. Support is provided by the module publisher
through the Odoo Apps purchase and support channel.
