from odoo.exceptions import AccessError, UserError, ValidationError
from odoo.tests.common import TransactionCase


class TestActivityReplyThread(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        internal_group = cls.env.ref("base.group_user")
        cls.assignee = cls.env["res.users"].with_context(no_reset_password=True).create(
            {
                "name": "Activity Assignee",
                "login": "activity_assignee",
                "email": "assignee@example.com",
                "groups_id": [(6, 0, internal_group.ids)],
            }
        )
        cls.outsider = cls.env["res.users"].with_context(no_reset_password=True).create(
            {
                "name": "Activity Outsider",
                "login": "activity_outsider",
                "email": "outsider@example.com",
                "groups_id": [(6, 0, internal_group.ids)],
            }
        )
        cls.partner = cls.env["res.partner"].create({"name": "Reply Thread Test"})
        cls.activity = cls.env["mail.activity"].create(
            {
                "activity_type_id": cls.env.ref("mail.mail_activity_data_todo").id,
                "res_model_id": cls.env["ir.model"]._get_id("res.partner"),
                "res_id": cls.partner.id,
                "summary": "Follow up with the customer",
                "user_id": cls.assignee.id,
            }
        )

    def test_assignee_can_post_reply_and_author_is_enforced(self):
        reply = self.env["x_sam.activity.reply.message"].with_user(
            self.assignee
        ).create(
            {
                "activity_id": self.activity.id,
                "body": "<p>I have contacted the customer.</p>",
                "author_id": self.outsider.id,
            }
        )

        self.assertEqual(reply.author_id, self.assignee)
        self.assertIn("contacted the customer", reply.body)

    def test_outsider_cannot_post_reply(self):
        with self.assertRaises(AccessError):
            self.env["x_sam.activity.reply.message"].with_user(
                self.outsider
            ).create(
                {
                    "activity_id": self.activity.id,
                    "body": "<p>This must not be accepted.</p>",
                }
            )

    def test_empty_html_reply_is_rejected(self):
        with self.assertRaises(ValidationError):
            self.env["x_sam.activity.reply.message"].with_user(
                self.assignee
            ).create(
                {
                    "activity_id": self.activity.id,
                    "body": "<p><br></p>",
                }
            )

    def test_closed_activity_cannot_receive_replies(self):
        self.activity.active = False
        with self.assertRaises(UserError):
            self.env["x_sam.activity.reply.message"].with_user(
                self.assignee
            ).create(
                {
                    "activity_id": self.activity.id,
                    "body": "<p>Too late.</p>",
                }
            )

    def test_reply_wizard_action_targets_current_activity(self):
        action = self.activity.with_user(
            self.assignee
        ).action_open_sam_activity_reply_wizard()

        self.assertEqual(action["res_model"], "x_sam.activity.reply.wizard")
        self.assertEqual(action["target"], "new")
        self.assertEqual(action["context"]["default_activity_id"], self.activity.id)
