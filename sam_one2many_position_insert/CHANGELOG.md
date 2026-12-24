# Changelog

## 17.0.1.0.0

- Migrated the complete position-insert behavior to Odoo 17 frontend APIs.
- Added automatic detection for every compatible ordered inline-editable
  One2many list; no application-specific module or XML marker is required.
- Added native virtual-record creation and handle-field resequencing for saved
  and unsaved parent forms.
- Preserved defaults, onchanges, required-field validation, editing, deletion,
  drag handles, sorting, and the standard One2many command flow.
- Added safeguards for readonly, non-inline, create-disabled, delete-disabled,
  unordered, standalone, and Many2many lists.
- Added repeated-click protection and consecutive insertion coverage.
- Added Odoo 17 frontend regression tests, technical documentation, marketplace
  icon, banner, and highlighted product screenshots.
