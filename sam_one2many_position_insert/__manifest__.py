{
    "name": "One2many Position Insert",
    "summary": "Insert One2many lines directly below any existing row",
    "description": """
Automatically add a plus icon beside the standard delete action in compatible
editable One2many lists. New records are inserted below the selected row and
the active integer handle field is resequenced using Odoo's native list model.
    """,
    "version": "17.0.1.0.0",
    "category": "Productivity",
    "author": "Sameer",
    "maintainer": "Sameer",
    "price": 19.0,
    "currency": "USD",
    "license": "OPL-1",
    "depends": ["web"],
    "assets": {
        "web.assets_backend": [
            "sam_one2many_position_insert/static/src/js/list_renderer_position_insert_17.js",
            "sam_one2many_position_insert/static/src/xml/list_renderer_position_insert.xml",
            "sam_one2many_position_insert/static/src/scss/list_renderer_position_insert.scss",
        ],
        "web.qunit_suite_tests": [
            "sam_one2many_position_insert/static/tests/one2many_position_insert_17.test.js",
        ],
    },
    "images": ["static/description/banner.png"],
    "installable": True,
    "auto_install": False,
    "application": False,
}
