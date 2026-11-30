{
    "name": "Activity Reply Thread",
    "summary": "Add reply conversations to scheduled activities",
    "version": "17.0.1.0.0",
    "category": "Discuss",
    "author": "Sameer",
    "license": "LGPL-3",
    "price": 29.0,
    "currency": "EUR",
    "description": """
Activity Reply Thread adds focused, participant-only conversations to Odoo
scheduled activities. Activity creators and assignees can exchange replies from
the chatter activity card or activity form without losing the business context.
    """,
    "depends": ["mail"],
    "data": [
        "security/sam_activity_reply_security.xml",
        "security/ir.model.access.csv",
        "wizard/sam_activity_reply_wizard_views.xml",
        "views/mail_activity_views.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "sam_activity_reply_thread/static/src/js/activity_reply_card.js",
            "sam_activity_reply_thread/static/src/xml/activity_reply_card.xml",
            "sam_activity_reply_thread/static/src/scss/activity_reply_thread.scss",
        ],
    },
    "installable": True,
    "application": False,
    "images": ["static/description/banner.png"],
}
