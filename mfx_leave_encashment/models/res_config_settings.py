from odoo import models, fields


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    leave_encashment_journal_id = fields.Many2one(
        'account.journal',
        string='Default Journal',
        domain="[('type', '=', 'general')]",
        config_parameter='mfx_leave_encashment.default_journal_id',
        help="Default journal for leave encashment entries.",
    )
    leave_encashment_debit_account_id = fields.Many2one(
        'account.account',
        string='Employer Expense Account',
        config_parameter='mfx_leave_encashment.default_debit_account_id',
        help="Default employer expense account (debit side) for leave encashment.",
    )
    leave_encashment_credit_account_id = fields.Many2one(
        'account.account',
        string='Employee Payable Account',
        config_parameter='mfx_leave_encashment.default_credit_account_id',
        help="Default employee payable account (credit side) for leave encashment.",
    )
