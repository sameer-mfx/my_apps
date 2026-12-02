from odoo import Command, fields
from odoo.exceptions import AccessError, ValidationError, UserError
from odoo.tests import tagged
from odoo.tests.common import TransactionCase


@tagged("post_install", "-at_install")
class TestActivityReplyThread(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        internal_group = cls.env.ref("base.group_user")
        cls.assignee = cls.env["res.users"].with_context(
            no_reset_password=True
        ).create(
            {
                "name": "Activity Reply Test Assignee",
                "login": "activity_reply_test_assignee",
                "groups_id": [Command.set([internal_group.id])],
                "notification_type": "inbox",
            }
        )
        cls.outsider = cls.env["res.users"].with_context(
            no_reset_password=True
        ).create(
            {
                "name": "Activity Reply Test Outsider",
                "login": "activity_reply_test_outsider",
                "groups_id": [Command.set([internal_group.id])],
                "notification_type": "inbox",
            }
        )
        cls.partner = cls.env["res.partner"].create(
            {"name": "Activity Reply Test Partner"}
        )
        cls.activity = cls.env["mail.activity"].create(
            {
                "activity_type_id": cls.env.ref(
                    "mail.mail_activity_data_todo"
                ).id,
                "res_model_id": cls.env["ir.model"]._get_id("res.partner"),
                "res_id": cls.partner.id,
                "user_id": cls.assignee.id,
                "summary": "Activity Reply Test",
                "date_deadline": fields.Date.today(),
            }
        )

    def test_assignee_can_open_reply_wizard(self):
        activity = self.activity.with_user(self.assignee)

        self.assertTrue(activity.sam_can_reply)
        action = activity.action_open_sam_activity_reply_wizard()
        self.assertEqual(action["res_model"], "x_sam.activity.reply.wizard")
        self.assertEqual(action["target"], "new")
        self.assertEqual(
            action["context"]["default_activity_id"], self.activity.id
        )

    def test_reply_creation_sanitization_and_author(self):
        reply = self.env["x_sam.activity.reply.message"].with_user(
            self.assignee
        ).create(
            {
                "activity_id": self.activity.id,
                "author_id": self.outsider.id,
                "body": (
                    '<script>alert("unsafe")</script>'
                    '<p>Safe <strong>formatted</strong> reply</p>'
                    '<img src="x" onerror="alert(1)">'
                ),
            }
        )

        self.assertEqual(reply.author_id, self.assignee)
        self.assertIn("Safe", reply.body)
        self.assertIn("<strong>formatted</strong>", reply.body)
        self.assertNotIn("<script", reply.body.lower())
        self.assertNotIn("onerror", reply.body.lower())

    def test_empty_and_outsider_replies_are_rejected(self):
        reply_model = self.env["x_sam.activity.reply.message"]

        with self.assertRaises(ValidationError):
            reply_model.with_user(self.assignee).create(
                {"activity_id": self.activity.id, "body": "<p><br></p>"}
            )
        with self.assertRaises(AccessError):
            reply_model.with_user(self.outsider).create(
                {"activity_id": self.activity.id, "body": "<p>Blocked</p>"}
            )

    def test_thread_visibility_and_immutability(self):
        reply_model = self.env["x_sam.activity.reply.message"]
        reply = reply_model.with_user(self.assignee).create(
            {"activity_id": self.activity.id, "body": "<p>Visible reply</p>"}
        )

        self.assertEqual(
            reply_model.with_user(self.assignee).search_count(
                [("activity_id", "=", self.activity.id)]
            ),
            1,
        )
        self.assertFalse(
            reply_model.with_user(self.outsider).search(
                [("id", "=", reply.id)]
            )
        )
        with self.assertRaises(AccessError):
            reply.with_user(self.assignee).write({"body": "<p>Changed</p>"})
        with self.assertRaises(AccessError):
            reply.with_user(self.assignee).unlink()

    def test_closed_activity_rejects_replies(self):
        self.activity.active = False
        closed_activity = self.activity.with_user(self.assignee)

        self.assertFalse(closed_activity.sam_can_reply)
        with self.assertRaises(UserError):
            self.env["x_sam.activity.reply.message"].with_user(
                self.assignee
            ).create(
                {
                    "activity_id": self.activity.id,
                    "body": "<p>Too late</p>",
                }
            )

    def test_activity_deletion_cascades_replies(self):
        reply = self.env["x_sam.activity.reply.message"].with_user(
            self.assignee
        ).create(
            {"activity_id": self.activity.id, "body": "<p>Temporary reply</p>"}
        )
        reply_id = reply.id

        self.activity.unlink()

        self.assertFalse(
            self.env["x_sam.activity.reply.message"].browse(reply_id).exists()
        )
