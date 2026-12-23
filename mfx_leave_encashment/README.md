# Leave Encashment for Odoo 18

Convert unused leave days into monetary compensation with a complete approval process and accounting integration.

**Technical Name:** `mfx_leave_encashment`
**Version:** 18.0.1.1.0
**License:** OPL-1 (Odoo Proprietary License)
**Author:** [Macrofix](https://macrofix.com)
**Compatibility:** Odoo 18 Community & Enterprise

---

## Features

- **Employee Self-Service** - Employees create encashment requests for encashable leave types
- **Smart Calculation** - Per-day rate auto-calculated from contract wage and work schedule
- **4-State Approval Flow** - Draft → Submitted → Approved / Rejected
- **Accounting Integration** - Draft journal entry auto-created on approval for accountant review
- **Leave Balance Deduction** - Allocations automatically reduced on approval
- **Configurable Defaults** - Set default journal and accounts in Settings → Employees
- **Activity Notifications** - Manager notified via chatter activity on submission
- **Role-Based Security** - Officer (own + direct reports) and Manager (all records) groups

## Dependencies

| Module | Technical Name | Edition |
|--------|---------------|---------|
| Time Off | `hr_holidays` | Community |
| Contracts | `hr_contract` | Community |
| Invoicing | `account` | Community |
| Discuss | `mail` | Community |

## Installation

1. Place the `mfx_leave_encashment` folder in your Odoo addons path
2. Update the apps list: **Settings → Apps → Update Apps List**
3. Search for "Leave Encashment" and click **Install**

## Configuration

### 1. Enable Encashable Leave Types
Navigate to **Time Off → Configuration → Leave Types**, open a leave type, and enable the **Allow Encashment** toggle.

### 2. Set Default Accounts (Recommended)
Go to **Settings → Employees → Leave Encashment Defaults** and configure:
- **Journal** - General journal for encashment entries
- **Employer Expense Account** - Debit account (e.g., Salary Expenses)
- **Employee Payable Account** - Credit account (e.g., Payables)

### 3. Ensure Active Contracts
Each employee requesting encashment must have a running contract (state = "Running") with a monthly wage configured.

## Usage

1. **Employee** creates a request: Leave Encashment → My Requests → New
2. Selects leave type, enters days to encash, submits
3. **Manager** reviews under Pending Approvals, approves or rejects
4. On approval: leave balance is deducted and a draft journal entry is created
5. **Accountant** reviews the draft journal entry and posts it

## Module Structure

```
mfx_leave_encashment/
├── __init__.py
├── __manifest__.py
├── LICENSE
├── models/
│   ├── __init__.py
│   ├── hr_leave_encashment.py    # Main model (hr.leave.encashment)
│   ├── hr_leave_type.py          # Adds is_encashable field to hr.leave.type
│   └── res_config_settings.py    # Default account settings
├── views/
│   ├── hr_leave_encashment_views.xml   # Form, list, search views + actions
│   ├── hr_leave_type_views.xml         # Leave type form extension
│   ├── res_config_settings_views.xml   # Settings page
│   └── menu_views.xml                  # Top-level menu + sub-menus
├── security/
│   ├── security_groups.xml       # Groups + record rules
│   └── ir.model.access.csv      # ACL (Officer: CRW, Manager: CRUD)
├── data/
│   └── sequence_data.xml         # ENC/YYYY/00001 sequence
├── tests/
│   ├── __init__.py
│   ├── test_leave_encashment.py          # Core functionality tests
│   └── test_leave_encashment_approval.py # Approval workflow tests
└── static/
    └── description/
        ├── icon.png              # Module icon (256x256)
        ├── banner.png            # App store banner
        ├── index.html            # App store description page
        ├── check_icon.png        # Bullet icon for index.html
        └── screenshot_*.png      # 6 screenshots
```

## Security Model

| Group | Access | Scope |
|-------|--------|-------|
| Leave Encashment Officer | Create, Read, Write | Own requests + direct reports |
| Leave Encashment Manager | Full CRUD | All requests |

Accounting fields (Journal, Debit/Credit accounts) are visible only to users in the **Accounting Manager** or **System Administrator** groups.

## Technical Details

| Detail | Value |
|--------|-------|
| Model | `hr.leave.encashment` |
| Sequence | `ENC/2026/00001`, `ENC/2026/00002`, ... |
| Per-Day Rate Formula | Monthly Wage / (Working Days per Week x 52 / 12) |
| Journal Entry | Created in **draft** state (not auto-posted) |
| Leave Deduction | Reduces `number_of_days` on validated allocations |

## Support

- **Email:** support@macrofix.com
- **Website:** https://macrofix.com
