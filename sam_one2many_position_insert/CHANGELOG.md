# Changelog

## 19.0.2.1.0

- Replaced per-list XML configuration with automatic universal One2many
  detection based on native Odoo 19 renderer metadata.
- Confirmed automatic compatibility with the standard Odoo 19 Sales Order
  Lines architecture without a Sales dependency or inherited Sales view.
- Added renderer-wide duplicate-click protection while preserving the native
  virtual-record, onchange, validation, and resequencing flow.
- Added an Odoo 19 lifecycle fallback for compatible business widgets whose
  primary-inherited row templates do not receive later base-template
  extensions, including standard Sales Order Lines.
- Expanded frontend regression coverage for automatic activation,
  non-editable and standalone lists, persistence, validation, onchanges, and
  rapid repeated clicks.
- Rewrote product and technical documentation for automatic compatibility.
- Set the marketplace price to USD 19.00.

## 19.0.1.0.0

- Initial Odoo 19 release.
- Added insertion below any configured visible One2many row.
- Added native sequence resequencing and virtual-record support.
- Added readonly, create-access, and delete-visibility safeguards.
- Added frontend regression tests and technical documentation.
- Added live Odoo 19 before-and-after screenshots and customer documentation.
- Redesigned the marketplace banner with embedded product name, benefit statement, and Odoo 19 badge.
- Added focused annotations to the insertion-action and inserted-line marketplace screenshots.
