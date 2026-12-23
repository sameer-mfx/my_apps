# Changelog

All notable changes to the **Leave Encashment** module will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html)
adapted for Odoo (`ODOO_VERSION.MAJOR.MINOR.PATCH`).

---

## [19.0.1.0.0] - 2026-02-25

### Added
- Marketplace package published as `sam_leave_encashment`
- Author and marketplace presentation aligned under Sameer
- Customer-focused banner and annotated Odoo 19 screenshots
- Installation, user, and technical documentation
- Initial release for Odoo 19
- `hr.leave.encashment` model with full workflow (Draft → Submitted → Approved / Rejected)
- "Allow Encashment" toggle on leave types (`hr.leave.type` inheritance)
- Automatic per-day rate calculation from Employee Version wage and work schedule
- Dual-stage leave balance validation (at submission and at approval)
- Active Employee Version check before submission
- Draft journal entry auto-creation on approval (debit expense, credit payable)
- Configurable default Journal, Expense Account, and Payable Account in Settings → Employees
- Stat button on approved form to view linked journal entry
- Manager activity notification on submission (To-Do activity)
- Activity auto-completion on approve/reject
- Full chatter integration with field tracking (employee, leave type, days, amount, status)
- Encashment Officer role — create, read, write own + direct reports' requests
- Encashment Manager role — full CRUD, approve, reject all requests
- Record rules for Officer (own + subordinates) and Manager (all records)
- Server-side group checks on approve/reject actions (defense-in-depth)
- `sudo()` access pattern for `hr.version` fields (Odoo 19 access restriction compatibility)
- `sudo()` access for accounting model lookups in default methods
- Sequence: `ENC/YYYY/XXXXX`
- Multi-company support via `company_id`
- Menu integration under Time Off: My Requests, All Requests, Pending Approvals
- App Store description page (`index.html`) with 6 annotated screenshots
- 15 unit tests covering core model logic and approval workflows
- OPL-1 license

### Technical Notes
- Uses Odoo 19 `res.groups.privilege` pattern for security groups
- References `hr.version` (Employee Versions) instead of `hr.contract` (Odoo 18 and below)
- All `hr.version` field reads use `sudo()` to support non-admin users (Officer role)
- Accounting section in form view restricted to `account.group_account_manager` and `base.group_system`

---

<!-- TEMPLATE FOR FUTURE RELEASES

## [19.0.X.Y.Z] - YYYY-MM-DD

### Added
- New features

### Changed
- Changes to existing functionality

### Fixed
- Bug fixes

### Deprecated
- Features that will be removed in future versions

### Removed
- Features removed in this release

### Security
- Security-related changes

-->
