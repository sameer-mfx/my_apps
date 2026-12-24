# One2many Position Insert — User Guide

## Purpose

The module lets users add a One2many line exactly where it belongs instead of
adding it at the bottom and manually dragging it into position.

## Insert a line

1. Open a form containing a compatible ordered One2many list.
2. Find the row that should come immediately before the new line.
3. Select the **+** icon beside that row's delete icon.
4. Complete the new inline row using the normal Odoo fields and onchanges.
5. Save the parent form.

The new line is stored directly below the chosen row. Existing business data is
preserved while later rows move down in the sequence.

## Automatic availability

The feature works automatically after the module is installed. No separate
application module, inherited view, or module-specific XML marker is required.

The plus action is shown only on native Odoo One2many lists that are inline
editable, writable, ordered by an integer handle, and allow standard creation
and row deletion. It remains hidden for readonly, non-editable, unordered,
create-disabled, delete-disabled, standalone, and Many2many lists.

## Standard behavior retained

Users can continue to edit, delete, drag, sort, and save lines with Odoo's
normal controls. Required fields and onchanges behave normally, and **Add a
line** remains available for adding at the bottom.

## Unsaved parent forms

The inserted row remains a native virtual One2many record until the parent is
saved. The module never creates a child record early on the server, so new
parent forms use the standard Odoo command flow.
