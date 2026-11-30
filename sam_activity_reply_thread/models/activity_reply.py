from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.tools import is_html_empty


class SamActivityReplyMessage(models.Model):
    """Store a participant reply linked to one scheduled activity."""

    _name = "x_sam.activity.reply.message"
    _description = "Activity Reply Message"
    _order = "create_date ASC, id ASC"
    _rec_name = "activity_id"

    activity_id = fields.Many2one(
        comodel_name="mail.activity",
        string="Activity",
        required=True,
        index=True,
        ondelete="cascade",
    )
    author_id = fields.Many2one(
        comodel_name="res.users",
        string="Author",
        required=True,
        readonly=True,
        index=True,
        ondelete="restrict",
        default=lambda self: self.env.user,
    )
    body = fields.Html(
        string="Message",
        required=True,
        sanitize=True,
        sanitize_style=True,
    )

    @api.model_create_multi
    def create(self, vals_list):
        prepared_vals_list = []
        for vals in vals_list:
            prepared_vals = dict(vals)
            activity_id = prepared_vals.get("activity_id")
            if not activity_id:
                raise ValidationError(_("An activity is required to post a reply."))

            activity = self.env["mail.activity"].browse(activity_id)
            activity._check_sam_activity_reply_allowed()

            if is_html_empty(prepared_vals.get("body")):
                raise ValidationError(_("Please enter a reply message."))

            prepared_vals["author_id"] = self.env.user.id
            prepared_vals_list.append(prepared_vals)

        return super().create(prepared_vals_list)
