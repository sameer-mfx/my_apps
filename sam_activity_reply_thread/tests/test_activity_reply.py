from odoo.exceptions import AccessError, UserError, ValidationError
from odoo.tests import tagged
from odoo.tests.common import TransactionCase, new_test_user


@tagged("post_install", "-at_install")
class TestActivityReply(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.other_user = new_test_user(
            cls.env,
            login="sam_activity_reply_other_user",
            groups="base.group_user",
        )
        cls.partner = cls.env["res.partner"].create({"name": "Reply Test Partner"})
        cls.activity = cls.env["mail.activity"].create(
            {
                "activity_type_id": cls.env.ref("mail.mail_activity_data_todo").id,
                "res_model_id": cls.env["ir.model"]._get_id("res.partner"),
                "res_id": cls.partner.id,
                "summary": "Reply test activity",
                "user_id": cls.env.user.id,
            }
        )

    def test_participant_can_create_reply(self):
        reply = self.env["x_sam.activity.reply.message"].create(
            {
                "activity_id": self.activity.id,
                "author_id": self.other_user.id,
                "body": "<p>A valid reply</p>",
            }
        )

        self.assertEqual(reply.author_id, self.env.user)
        self.assertEqual(reply.activity_id, self.activity)
        self.assertTrue(self.activity.sam_can_reply)

    def test_empty_reply_is_rejected(self):
        with self.assertRaises(ValidationError):
            self.env["x_sam.activity.reply.message"].create(
                {
                    "activity_id": self.activity.id,
                    "body": "<p><br></p>",
                }
            )

    def test_non_participant_cannot_reply(self):
        with self.assertRaises(AccessError):
            self.env["x_sam.activity.reply.message"].with_user(
                self.other_user
            ).create(
                {
                    "activity_id": self.activity.id,
                    "body": "<p>Not allowed</p>",
                }
            )

    def test_closed_activity_cannot_receive_reply(self):
        self.activity.active = False
        with self.assertRaises(UserError):
            self.env["x_sam.activity.reply.message"].create(
                {
                    "activity_id": self.activity.id,
                    "body": "<p>Too late</p>",
                }
            )
