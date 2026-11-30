from odoo import _, api, fields, models
from odoo.addons.mail.tools.discuss import Store
from odoo.exceptions import AccessError, UserError


class MailActivity(models.Model):
    _inherit = "mail.activity"

    sam_reply_ids = fields.One2many(
        comodel_name="x_sam.activity.reply.message",
        inverse_name="activity_id",
        string="Conversation",
        copy=False,
    )
    sam_can_reply = fields.Boolean(
        string="Can Reply to Activity",
        compute="_compute_sam_can_reply",
    )

    def _sam_activity_reply_participant_users(self):
        """Return active internal users participating in this activity."""
        self.ensure_one()
        users = self.create_uid | self.user_id
        return users.filtered(lambda user: user.active and not user.share)

    @api.depends("active", "create_uid", "user_id")
    @api.depends_context("uid")
    def _compute_sam_can_reply(self):
        current_user = self.env.user
        for activity in self:
            activity.sam_can_reply = bool(
                activity.id
                and activity.active
                and current_user in activity._sam_activity_reply_participant_users()
            )

    def _check_sam_activity_reply_allowed(self):
        self.ensure_one()
        if not self.exists():
            raise UserError(_("The activity no longer exists."))

        self.check_access_rights("read")
        self.check_access_rule("read")

        if not self.active:
            raise UserError(_("You cannot reply because this activity is closed."))
        if self.env.user not in self._sam_activity_reply_participant_users():
            raise AccessError(_("Only participants of this activity can reply."))

    def _to_store_defaults(self, target):
        """Expose the reply permission to the Odoo 19 mail activity component."""
        return [*super()._to_store_defaults(target), "sam_can_reply"]

    def action_open_sam_activity_reply_wizard(self):
        self.ensure_one()
        self._check_sam_activity_reply_allowed()
        view = self.env.ref(
            "sam_activity_reply_thread.sam_activity_reply_wizard_view_form"
        )
        return {
            "name": _("Reply to Activity"),
            "type": "ir.actions.act_window",
            "res_model": "x_sam.activity.reply.wizard",
            "view_mode": "form",
            "views": [(view.id, "form")],
            "target": "new",
            "context": {
                **self.env.context,
                "default_activity_id": self.id,
            },
        }
