from odoo.modules.module import get_manifest, get_module_resource
from odoo.tests import tagged
from odoo.tests.common import TransactionCase


MODULE = "sam_one2many_position_insert"


@tagged("post_install", "-at_install")
class TestOne2manyPositionInsertModule(TransactionCase):
    def test_manifest_registers_odoo_17_assets(self):
        manifest = get_manifest(MODULE)

        self.assertEqual(manifest["version"], "17.0.1.0.0")
        self.assertIn("web", manifest["depends"])
        self.assertEqual(manifest["license"], "OPL-1")
        self.assertIn(
            f"{MODULE}/static/src/js/list_renderer_position_insert.js",
            manifest["assets"]["web.assets_backend"],
        )
        self.assertIn(
            f"{MODULE}/static/tests/one2many_position_insert.test.js",
            manifest["assets"]["web.qunit_suite_tests"],
        )

    def test_marketplace_and_client_assets_are_available(self):
        resources = (
            "static/description/icon.png",
            "static/description/banner.png",
            "static/description/index.html",
            "static/src/js/list_renderer_position_insert.js",
            "static/src/xml/list_renderer_position_insert.xml",
            "static/src/scss/list_renderer_position_insert.scss",
        )

        for resource in resources:
            with self.subTest(resource=resource):
                self.assertTrue(
                    get_module_resource(MODULE, *resource.split("/")),
                    f"Missing module resource: {resource}",
                )

    def test_module_is_installed(self):
        module = self.env["ir.module.module"].search([("name", "=", MODULE)])

        self.assertEqual(len(module), 1)
        self.assertEqual(module.state, "installed")
