{
    "name": "Activity Reply Thread",
    "summary": "Secure reply conversations for scheduled activities",
    "description": """
Activity Reply Thread adds focused, participant-only conversations to Odoo
activities. Activity creators and assigned internal users can exchange replies
from the chatter activity card or the activity form while the activity remains
open. Access rules and server-side checks keep every conversation limited to
its activity participants.
    """,
    "version": "18.0.1.0.2",
    "category": "Discuss",
    "author": "Sameer",
    "maintainer": "Sameer",
    "price": 19.00,
    "currency": "USD",
    "license": "OPL-1",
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
    "images": [
        "static/description/banner.png",
        "static/description/screenshots/chatter_reply_action.png",
        "static/description/screenshots/reply_composer.png",
        "static/description/screenshots/activity_conversation.png",
    ],
    "installable": True,
    "application": True,
    "auto_install": False,
}