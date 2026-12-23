from odoo import models, fields


class HrLeaveType(models.Model):
    _inherit = 'hr.leave.type'

    is_encashable = fields.Boolean(
        string='Allow Encashment',
        default=False,
        help="If enabled, employees can request encashment for unused "
             "leaves of this type.",
    )
