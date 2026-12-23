{
    'name': 'Leave Encashment',
    'version': '19.0.1.0.0',
    'summary': 'Convert unused leave days into monetary compensation',
    'description': """
Leave Encashment for Odoo 19
=============================
Convert unused leave days into monetary compensation with a
complete approval process and accounting integration.

Key Features:
- Employee self-service encashment requests
- Manager approval with activity notifications
- Automatic per-day rate calculation from employee wage and work schedule
- Draft journal entry creation on approval for accountant review
- Configurable default accounts via Settings
- Leave balance validation and automatic allocation deduction
- Role-based access: Officer (own + direct reports) and Manager (all)
""",
    'author': 'Macrofix',
    'website': 'https://macrofix.com',
    'support': 'support@macrofix.com',
    'category': 'Human Resources/Time Off',
    'depends': [
        'hr_holidays',
        'account',
        'mail',
    ],
    'data': [
        'security/security_groups.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'data/account_data.xml',
        'views/hr_leave_type_views.xml',
        'views/hr_leave_encashment_views.xml',
        'views/res_config_settings_views.xml',
        'views/menu_views.xml',
    ],
    'assets': {},
    'images': [
        'static/description/banner.png',
        'static/description/screenshot_list_view.png',
        'static/description/screenshot_form_draft.png',
        'static/description/screenshot_form_approved.png',
        'static/description/screenshot_leave_type.png',
        'static/description/screenshot_settings.png',
        'static/description/screenshot_menu.png',
    ],
    'demo': [],
    'price': 39.99,
    'currency': 'USD',
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'OPL-1',
}
