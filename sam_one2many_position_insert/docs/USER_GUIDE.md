# One2many Position Insert — User Guide

## Purpose

The module lets users add a One2many line at the point where it belongs instead
of adding it at the bottom and manually dragging it into position.

## Insert a line

1. Open a form containing a compatible ordered One2many list.
2. Find the row that should come immediately before the new line.
3. Select the **+** icon beside that row's delete icon.
4. Complete the new inline row using the normal Odoo fields and onchanges.
5. Save the parent form.

The new line is stored directly below the chosen row. Later lines retain their
business data and move down in the visible order.

## Availability

The plus action follows the standard row controls. It is not shown when the
One2many is readonly, inline editing is disabled, creation or row actions are
not available, or the list has no valid integer handle field. Standalone list
views and Many2many relations are unchanged.

## Standard behavior retained

Users can continue to edit, delete, drag, sort, and save lines with Odoo's
normal controls. **Add a line** remains available for adding at the bottom.

## Administrator note

The feature works automatically after installation. No per-app module,
inherited view, module-specific XML class, or custom attribute is required.
Compatibility is determined from native Odoo renderer and relational-list
metadata.
