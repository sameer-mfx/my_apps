from odoo import _, fields, models
from odoo.exceptions import ValidationError
from odoo.tools import is_html_empty


class SamActivityReplyWizard(models.TransientModel):
    """Compose and submit a reply to an open activity."""

    _name = "x_sam.activity.reply.wizard"
    _description = "Reply to Activity"

    activity_id = fields.Many2one(
        comodel_name="mail.activity",
        string="Activity",
        required=True,
        readonly=True,
    )
    body = fields.Html(
        string="Reply",
        required=True,
        sanitize=True,
        sanitize_style=True,
    )

    def action_send_reply(self):
        self.ensure_one()
        if is_html_empty(self.body):
            raise ValidationError(_("Please enter a reply message."))

        self.env["x_sam.activity.reply.message"].create(
            {
                "activity_id": self.activity_id.id,
                "body": self.body,
            }
        )
        return {
            "type": "ir.actions.client",
            "tag": "reload",
        }
