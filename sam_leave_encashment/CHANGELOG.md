# Changelog

All notable changes to the Leave Encashment module will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Version format: `{odoo_version}.{major}.{minor}.{patch}` (e.g., 18.0.1.1.0)

---

## [18.0.1.1.0] - 2026-02-25

### Added
- Employee self-service leave encashment requests
- 4-state approval flow: Draft → Submitted → Approved / Rejected
- Automatic per-day rate calculation from employee contract wage and work schedule
- Draft journal entry creation on approval (for accountant review before posting)
- Configurable default journal and accounts via Settings → Employees
- Leave balance validation at submission and approval time
- Automatic leave allocation deduction on approval
- Manager notification via chatter activities on submission
- Two security groups: Officer (own + direct reports) and Manager (all records)
- Accounting fields restricted to Accounting Manager / System Administrator groups
- `is_encashable` boolean field on Leave Types to mark types eligible for encashment
- Auto-generated sequence references (ENC/YYYY/00001, ENC/YYYY/00002, ...)
- Reset to Draft action for submitted/rejected requests
- Smart button to view linked journal entry from approved requests
- 14 unit tests covering core functionality and approval workflow
- Full App Store listing with 6 screenshots, banner, and detailed documentation
- OPL-1 license

### Dependencies
- hr_holidays (Time Off)
- hr_contract (Contracts)
- account (Invoicing)
- mail (Discuss)

---

## Release Notes Template

<!--
Copy this template for future releases:

## [18.0.X.Y.Z] - YYYY-MM-DD

### Added
- New features

### Changed
- Changes to existing functionality

### Fixed
- Bug fixes

### Removed
- Removed features

### Dependencies
- Any new or removed dependencies
-->
