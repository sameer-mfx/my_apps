# Leave Encashment for Odoo 17

**Technical name:** `sam_leave_encashment`

Convert unused leave days into monetary compensation with a complete approval workflow and accounting integration.

## Features

- **Employee Self-Service** - Employees create encashment requests directly from the Time Off menu
- **Leave Type Control** - Mark specific leave types as encashable via the "Allow Encashment" toggle
- **Automatic Calculation** - Per-day rate computed from the employee's active contract wage and work schedule
- **Approval Workflow** - Draft → Submitted → Approved/Rejected with manager activity notifications
- **Balance Validation** - Validates available leave balance at both submission and approval time
- **Accounting Integration** - Creates draft journal entries on approval for accountant review
- **Configurable Defaults** - Set default journal, expense, and payable accounts in Settings → Employees
- **Role-Based Access** - Officer (own + direct reports) and Manager (all) security groups with record rules

## Workflow

1. Employee selects an encashable leave type and enters days to encash
2. System auto-calculates: `Monthly Wage ÷ Working Days/Month × Days to Encash`
3. Employee submits the request → Manager receives an activity notification
4. Manager approves → Leave balance is deducted, draft journal entry is created
5. Accountant reviews and posts the journal entry

## Module Structure

```
sam_leave_encashment/
├── __init__.py
├── __manifest__.py
├── LICENSE                          # OPL-1
├── models/
│   ├── __init__.py
│   ├── hr_leave_encashment.py       # Main model (22 fields, full workflow)
│   ├── hr_leave_type.py             # Adds is_encashable field
│   └── res_config_settings.py       # Default accounting configuration
├── views/
│   ├── hr_leave_encashment_views.xml  # Form, tree, search views + actions
│   ├── hr_leave_type_views.xml        # Inherited view for Allow Encashment toggle
│   ├── res_config_settings_views.xml  # Settings page integration
│   └── menu_views.xml                 # Time Off → Leave Encashment menus
├── security/
│   ├── security_groups.xml          # Officer & Manager groups + record rules
│   └── ir.model.access.csv         # ACL definitions
├── data/
│   └── sequence_data.xml           # ENC/YYYY/NNNNN sequence
├── tests/
│   ├── __init__.py
│   ├── test_leave_encashment.py         # 6 basic tests (fields, computation, validation)
│   └── test_leave_encashment_approval.py # 9 workflow tests (submit, approve, reject, reset)
└── static/
    └── description/
        ├── icon.png                 # Module icon
        ├── banner.png               # App Store banner
        ├── index.html               # App Store description page
        └── screenshot_*.png         # 6 screenshots from live instance
```

## Dependencies

| Module | Purpose |
|--------|---------|
| `hr_holidays` | Leave types and allocations |
| `hr_contract` | Employee contracts and wage data |
| `account` | Journal entries and chart of accounts |
| `mail` | Chatter, tracking, and activity notifications |

## Security Groups

| Group | Permissions |
|-------|-------------|
| **Leave Encashment Officer** | Create, read, edit own and direct reports' requests |
| **Leave Encashment Manager** | Full access to all requests including approve/reject/delete |

## Configuration

1. **Mark leave types as encashable**: Go to Time Off → Configuration → Leave Types → enable "Allow Encashment"
2. **Set default accounts** (optional): Go to Settings → Employees → Leave Encashment Defaults to configure default journal, employer expense account, and employee payable account
3. **Assign security groups**: Add users to "Leave Encashment Officer" or "Leave Encashment Manager" groups

## Technical Details

- **Model**: `hr.leave.encashment`
- **Mixins**: `mail.thread`, `mail.activity.mixin`
- **Sequence**: `ENC/YYYY/NNNNN` (auto-generated)
- **Per-Day Rate Formula**: `Monthly Wage ÷ (Working Days per Week × 52 ÷ 12)`
- **Journal Entry**: Created in draft state with configurable debit/credit accounts

## Compatibility

- **Odoo Version**: 17.0
- **Python**: 3.10+
- **License**: OPL-1 (Odoo Proprietary License)

## Author

**Sameer**

Technical support is available through the module purchase channel.
