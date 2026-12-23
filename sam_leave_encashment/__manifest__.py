{
    'name': 'Leave Encashment',
    'version': '18.0.1.1.0',
    'summary': 'Convert unused leave days into monetary compensation',
    'description': """
Leave Encashment gives employees and HR teams a controlled way to convert
eligible unused leave into monetary compensation. It calculates the amount
from the running contract and work schedule, validates the balance at
submission and approval, notifies the employee's manager, deducts approved
days, and creates a balanced draft journal entry for accountant review.

Officer and Manager access groups keep self-service, direct-report access, and
organization-wide approval responsibilities separate.
""",
    'author': 'Sameer',
    'maintainer': 'Sameer',
    'category': 'Human Resources/Time Off',
    'depends': [
        'hr_holidays',
        'hr_contract',
        'account',
        'mail',
    ],
    'data': [
        'security/security_groups.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/hr_leave_type_views.xml',
        'views/hr_leave_encashment_views.xml',
        'views/res_config_settings_views.xml',
        'views/menu_views.xml',
    ],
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
    'price': 29.99,
    'currency': 'USD',
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'OPL-1',
}