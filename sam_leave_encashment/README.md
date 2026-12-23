# Leave Encashment

Convert unused leave days into monetary compensation — fully integrated with Odoo 19 Time Off, Employee Versions, and Accounting.

**Technical Name:** `sam_leave_encashment`
**Version:** 19.0.1.0.0
**License:** OPL-1
**Author:** Sameer
**Category:** Human Resources / Time Off
**Compatibility:** Odoo 19 (Community & Enterprise)
**Price:** $29.99 USD

---

## Features

### Encashable Leave Types
- "Allow Encashment" toggle on each leave type
- Only encashable types appear in the request form

### Automatic Rate Calculation
- Per-Day Rate = Monthly Wage / Working Days per Month
- Working days derived from the employee's work schedule
- Encashment Amount = Days to Encash x Per-Day Rate
- Wage pulled from the active Employee Version — zero manual entry

### Approval Workflow
- **Draft → Submitted → Approved / Rejected** state flow
- Manager receives a To-Do activity on submission
- Reset to Draft available for resubmission
- Approve/Reject restricted to Encashment Managers (UI + server-side)

### Accounting Integration
- Draft journal entry auto-created on approval
- Configurable debit (expense) and credit (payable) accounts
- Stat button to jump to the journal entry from the form
- Accounting section visible only to Account Managers & System Admins

### Balance Validation
- Balance validated at submission **and** at approval (dual-stage)
- Active Employee Version required for submission
- Accounting fields validated at approval
- Days to encash must be greater than zero (SQL constraint)

### Chatter & Activities
- Full audit trail — every state change logged with tracking
- Manager notified via activity; activities marked done on approve/reject
- Tracked fields: Employee, Leave Type, Days, Amount, Status

### Configurable Defaults
- Default Journal, Expense Account, and Payable Account in **Settings → Employees**
- Defaults auto-fill new requests; overridable per request

### Security & Access Control
| Role | Permissions |
|---|---|
| **Encashment Officer** | Create, Read, Write own + direct reports |
| **Encashment Manager** | Full CRUD on all records; Approve & Reject |

- Record rules enforce visibility boundaries
- Uses Odoo 19 `res.groups.privilege` pattern

---

## Dependencies

| Module | Purpose |
|---|---|
| `hr_holidays` | Time Off — leave types, allocations, balances |
| `account` | Accounting — journal entries, accounts, journals |
| `mail` | Discuss — chatter, activity tracking |

---

## Installation

1. Place the `sam_leave_encashment` folder in your Odoo addons path
2. Update the Apps list in Odoo
3. Search for **"Leave Encashment"** and install

---

## Configuration

### Step 1: Enable Encashable Leave Types
Go to **Time Off → Configuration → Leave Types**, open the desired type, and enable **"Allow Encashment"**.

### Step 2: Set Default Accounts (Recommended)
Go to **Settings → Employees → Leave Encashment Defaults** and configure:
- **Default Journal** (e.g., Miscellaneous Operations)
- **Employer Expense Account** (debit account)
- **Employee Payable Account** (credit account)

These auto-fill on every new encashment request.

### Step 3: Ensure Active Employee Versions
Employees must have an active Employee Version with a wage set. The per-day rate is derived from the wage and work schedule.

---

## Usage

1. Employee navigates to **Time Off → Leave Encashment → My Requests**
2. Clicks **New**, selects a leave type, enters days to encash
3. Amount is computed automatically
4. Clicks **Submit** — balance is validated, manager is notified
5. Manager navigates to **Pending Approvals**, reviews, and clicks **Approve** or **Reject**
6. On approval: leave balance is deducted and a draft journal entry is created

---

## Module Structure

```
sam_leave_encashment/
├── __init__.py
├── __manifest__.py
├── LICENSE
├── README.md
├── CHANGELOG.md
├── docs/
│   ├── INSTALLATION.md
│   ├── USER_GUIDE.md
│   └── TECHNICAL_GUIDE.md
├── models/
│   ├── __init__.py
│   ├── hr_leave_encashment.py      # Main model
│   ├── hr_leave_type.py            # Adds is_encashable to leave types
│   └── res_config_settings.py      # Default account settings
├── views/
│   ├── hr_leave_encashment_views.xml   # Form, list, search views + actions
│   ├── hr_leave_type_views.xml         # Inherited leave type form
│   ├── res_config_settings_views.xml   # Settings page
│   └── menu_views.xml                  # Menu items under Time Off
├── security/
│   ├── security_groups.xml         # Officer & Manager groups + record rules
│   └── ir.model.access.csv        # Access control list
├── data/
│   ├── sequence_data.xml           # ENC/YYYY/XXXXX sequence
│   └── account_data.xml            # Default account chart data
├── tests/
│   ├── __init__.py
│   ├── test_leave_encashment.py        # Core model tests
│   └── test_leave_encashment_approval.py  # Workflow & approval tests
└── static/
    └── description/
        ├── index.html              # App Store description page
        ├── icon.png                # Module icon
        ├── banner.png              # Header banner
        ├── check_icon.png          # Bullet point icon
        ├── screenshot_list_view.png
        ├── screenshot_form_draft.png
        ├── screenshot_form_approved.png
        ├── screenshot_leave_type.png
        ├── screenshot_settings.png
        └── screenshot_menu.png
```

---

## Technical Details

- **Model:** `hr.leave.encashment`
- **Inherited Models:** `hr.leave.type`, `res.config.settings`
- **Mixins:** `mail.thread`, `mail.activity.mixin`
- **Sequence:** `ENC/YYYY/XXXXX`
- **Multi-company:** Supported via `company_id`
- **Unit Tested:** Yes (15 test cases)

---

## Documentation

- `docs/INSTALLATION.md` explains installation, setup, upgrades, and removal.
- `docs/USER_GUIDE.md` covers employee and manager workflows.
- `docs/TECHNICAL_GUIDE.md` documents the architecture and extension points.
