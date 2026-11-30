{
    "name": "Activity Reply Thread",
    "summary": "Add reply conversations to scheduled activities",
    "description": """
Keep activity follow-ups in context with participant-only reply threads.
Reply from activity cards or the activity form and retain the conversation
alongside the scheduled activity.
    """,
    "version": "19.0.1.0.0",
    "category": "Discuss",
    "author": "Sameer",
    "maintainer": "Sameer",
    "price": 49.0,
    "currency": "USD",
    "license": "LGPL-3",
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
    "images": ["static/description/banner.png"],
    "installable": True,
    "auto_install": False,
    "application": False,
}
