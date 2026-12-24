# Changelog

All notable changes to the Leave Encashment module are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## Unreleased

### Changed
- Standardized the technical package name as `sam_leave_encashment` to match the publisher's Odoo 17 module family
- Replaced the previous publisher metadata and marketplace branding with the Sameer identity
- Refreshed the marketplace banner, application icon, description layout, screenshot captions, and accessibility text
- Preserved the `hr.leave.encashment` model, fields, workflow methods, security behavior, calculations, accounting flow, and module version

## [17.0.1.1.0] - 2026-02-25

### Added
- Server-side validation to reject encashment requests for non-encashable leave types
- Test case for non-encashable leave type submission validation

### Fixed
- Non-encashable leave types could bypass the UI domain filter if selected via API or URL manipulation

## [17.0.1.0.0] - 2026-02-24

### Added
- Initial release for Odoo 17
- `hr.leave.encashment` model with complete approval workflow (Draft → Submitted → Approved/Rejected)
- `is_encashable` boolean field on `hr.leave.type` to control which leave types allow encashment
- Automatic per-day rate calculation from employee contract wage and work schedule
- Leave balance validation at both submission and approval time
- Automatic leave allocation deduction on approval
- Draft journal entry creation on approval with configurable accounts
- Manager activity notifications on submission
- Configurable default journal and accounts via Settings → Employees → Leave Encashment Defaults
- Role-based security: Officer (own + direct reports) and Manager (all) groups with record rules
- Menus under Time Off: My Requests, All Requests, Pending Approvals
- Auto-generated sequence `ENC/YYYY/NNNNN`
- Mail thread and activity tracking on encashment records
- 15 test cases covering field computation, validation, and workflow transitions
- App Store assets: icon, banner, 6 screenshots, and HTML description page
- OPL-1 license
