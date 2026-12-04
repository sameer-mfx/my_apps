# Changelog

## 17.0.1.0.0

- Ported the complete One2many position-insert behavior to Odoo 17.
- Added XML-enabled insertion below any visible One2many row.
- Added native sequence resequencing and virtual-record support.
- Added readonly, create-access, delete-access, and opt-in safeguards.
- Added Odoo 17 ordering fallback for handle-based trees without an explicit
  active sort.
- Isolated handle detection per rendered tree, including forms that display the
  same One2many field more than once.
- Added Odoo 17 frontend regression tests and technical documentation.
- Added marketplace icon, Odoo 17 banner, and screenshots captured from the
  installed Odoo 17 module.
