from odoo import Command, models, fields, api, _
from odoo.exceptions import UserError, ValidationError


class HrLeaveEncashment(models.Model):
    _name = 'hr.leave.encashment'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Leave Encashment'
    _order = 'create_date desc'
    _rec_name = 'name'

    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
    )
    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        required=True,
        tracking=True,
        default=lambda self: self.env.user.employee_id,
    )
    department_id = fields.Many2one(
        'hr.department',
        string='Department',
        related='employee_id.department_id',
        store=True,
        readonly=True,
    )
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        related='employee_id.company_id',
        store=True,
        readonly=True,
    )
    version_id = fields.Many2one(
        'hr.version',
        string='Employee Version',
        compute='_compute_version_id',
        store=True,
        readonly=True,
        help="Current active version of the employee.",
    )
    leave_type_id = fields.Many2one(
        'hr.leave.type',
        string='Leave Type',
        required=True,
        tracking=True,
        domain="[('is_encashable', '=', True)]",
    )
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='company_id.currency_id',
        readonly=True,
    )

    # Leave balance
    available_days = fields.Float(
        string='Available Balance',
        compute='_compute_available_days',
        store=False,
        help="Current leave balance for the selected leave type.",
    )
    encashment_days = fields.Float(
        string='Days to Encash',
        required=True,
        tracking=True,
    )

    # Calculation fields
    wage = fields.Monetary(
        string='Monthly Wage',
        compute='_compute_wage',
        store=True,
        currency_field='currency_id',
        readonly=True,
    )
    working_days_per_month = fields.Float(
        string='Working Days/Month',
        compute='_compute_working_days_per_month',
        store=True,
        readonly=True,
        help="Average working days per month based on employee work schedule.",
    )
    per_day_rate = fields.Monetary(
        string='Per Day Rate',
        compute='_compute_per_day_rate',
        store=True,
        currency_field='currency_id',
        readonly=True,
        help="Daily wage rate = Monthly Wage / Working Days per Month.",
    )
    encashment_amount = fields.Monetary(
        string='Encashment Amount',
        compute='_compute_encashment_amount',
        store=True,
        currency_field='currency_id',
        tracking=True,
        readonly=True,
        help="Total encashment amount = Days to Encash x Per Day Rate.",
    )

    # Request details
    reason = fields.Text(
        string='Reason',
    )
    request_date = fields.Date(
        string='Request Date',
        default=fields.Date.context_today,
        readonly=True,
    )
    approval_date = fields.Date(
        string='Approval Date',
        readonly=True,
        copy=False,
    )
    approved_by = fields.Many2one(
        'res.users',
        string='Approved By',
        readonly=True,
        copy=False,
    )

    # Accounting
    journal_id = fields.Many2one(
        'account.journal',
        string='Journal',
        domain="[('type', '=', 'general')]",
        default=lambda self: self._default_journal_id(),
        help="Accounting journal for the encashment entry.",
    )
    debit_account_id = fields.Many2one(
        'account.account',
        string='Employer Expense Account',
        default=lambda self: self._default_debit_account_id(),
        help="Debit account for the employer's leave encashment expense.",
    )
    credit_account_id = fields.Many2one(
        'account.account',
        string='Employee Payable Account',
        default=lambda self: self._default_credit_account_id(),
        help="Credit account for the amount payable to the employee.",
    )
    move_id = fields.Many2one(
        'account.move',
        string='Journal Entry',
        readonly=True,
        copy=False,
    )

    # State
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('submitted', 'Submitted'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),
        ],
        string='Status',
        default='draft',
        required=True,
        tracking=True,
        copy=False,
    )

    # -------------------------------------------------------------------------
    # Default Methods
    # -------------------------------------------------------------------------

    @api.model
    def _default_journal_id(self):
        """Get default journal from settings."""
        param = self.env['ir.config_parameter'].sudo().get_param(
            'mfx_leave_encashment.default_journal_id'
        )
        if param:
            journal = self.env['account.journal'].sudo().browse(int(param)).exists()
            if journal:
                return journal
        return False

    @api.model
    def _default_debit_account_id(self):
        """Get default employer expense account from settings."""
        param = self.env['ir.config_parameter'].sudo().get_param(
            'mfx_leave_encashment.default_debit_account_id'
        )
        if param:
            account = self.env['account.account'].sudo().browse(int(param)).exists()
            if account:
                return account
        return False

    @api.model
    def _default_credit_account_id(self):
        """Get default employee payable account from settings."""
        param = self.env['ir.config_parameter'].sudo().get_param(
            'mfx_leave_encashment.default_credit_account_id'
        )
        if param:
            account = self.env['account.account'].sudo().browse(int(param)).exists()
            if account:
                return account
        return False

    # -------------------------------------------------------------------------
    # Compute Methods
    # -------------------------------------------------------------------------

    @api.depends('employee_id')
    def _compute_version_id(self):
        """Get the current active version for the employee.

        In Odoo 19, hr.employee delegates to hr.version via _inherits.
        current_version_id is the active version for the employee.
        """
        for rec in self:
            if rec.employee_id:
                rec.version_id = rec.employee_id.sudo().current_version_id
            else:
                rec.version_id = False

    @api.depends('employee_id', 'leave_type_id')
    def _compute_available_days(self):
        for rec in self:
            if rec.employee_id and rec.leave_type_id:
                allocations = self.env['hr.leave.allocation'].sudo().search([
                    ('employee_id', '=', rec.employee_id.id),
                    ('holiday_status_id', '=', rec.leave_type_id.id),
                    ('state', '=', 'validate'),
                ])
                allocated = sum(allocations.mapped('number_of_days'))
                leaves_taken = sum(allocations.mapped('leaves_taken'))
                rec.available_days = allocated - leaves_taken
            else:
                rec.available_days = 0.0

    @api.depends('employee_id', 'version_id')
    def _compute_wage(self):
        """Get the monthly wage from the employee's current version."""
        for rec in self:
            if rec.version_id:
                rec.wage = rec.version_id.sudo().wage or 0.0
            else:
                rec.wage = 0.0

    @api.depends('employee_id', 'version_id')
    def _compute_working_days_per_month(self):
        for rec in self:
            calendar = False
            if rec.version_id:
                calendar = rec.version_id.sudo().resource_calendar_id
            if not calendar and rec.employee_id:
                calendar = rec.employee_id.resource_calendar_id
            if calendar:
                # Count unique working days in the week from attendance lines
                work_days = set()
                for attendance in calendar.attendance_ids:
                    work_days.add(attendance.dayofweek)
                days_per_week = len(work_days) if work_days else 5
                # Average working days per month = days_per_week * 52 / 12
                rec.working_days_per_month = round(
                    days_per_week * 52 / 12, 2
                )
            else:
                rec.working_days_per_month = 22.0  # default fallback

    @api.depends('wage', 'working_days_per_month')
    def _compute_per_day_rate(self):
        for rec in self:
            if rec.working_days_per_month:
                rec.per_day_rate = rec.wage / rec.working_days_per_month
            else:
                rec.per_day_rate = 0.0

    @api.depends('encashment_days', 'per_day_rate')
    def _compute_encashment_amount(self):
        for rec in self:
            rec.encashment_amount = rec.encashment_days * rec.per_day_rate

    # -------------------------------------------------------------------------
    # Onchange Methods
    # -------------------------------------------------------------------------

    @api.onchange('employee_id')
    def _onchange_employee_id(self):
        self.leave_type_id = False
        self.encashment_days = 0.0
        if self.employee_id:
            # Re-apply defaults when employee changes
            if not self.journal_id:
                self.journal_id = self._default_journal_id()
            if not self.debit_account_id:
                self.debit_account_id = self._default_debit_account_id()
            if not self.credit_account_id:
                self.credit_account_id = self._default_credit_account_id()

    @api.onchange('leave_type_id')
    def _onchange_leave_type_id(self):
        self.encashment_days = 0.0

    # -------------------------------------------------------------------------
    # Constraint Methods
    # -------------------------------------------------------------------------

    @api.constrains('encashment_days')
    def _check_encashment_days(self):
        for rec in self:
            if rec.encashment_days <= 0:
                raise ValidationError(
                    _("Days to encash must be greater than zero.")
                )

    # -------------------------------------------------------------------------
    # CRUD Methods
    # -------------------------------------------------------------------------

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'hr.leave.encashment'
                ) or _('New')
        return super().create(vals_list)

    # -------------------------------------------------------------------------
    # Action Methods
    # -------------------------------------------------------------------------

    def action_submit(self):
        self.ensure_one()
        if not self.version_id or not self.version_id.sudo().is_in_contract:
            raise UserError(
                _("No active contract found for %s. Please ensure the "
                  "employee has a running contract.") % self.employee_id.name
            )
        if self.encashment_days > self.available_days:
            raise UserError(
                _("Cannot encash %.1f days. Available balance is only "
                  "%.1f days for '%s'.") % (
                    self.encashment_days,
                    self.available_days,
                    self.leave_type_id.name,
                )
            )
        self.write({'state': 'submitted'})
        # Notify the manager
        if self.employee_id.parent_id and self.employee_id.parent_id.user_id:
            self.activity_schedule(
                'mail.mail_activity_data_todo',
                user_id=self.employee_id.parent_id.user_id.id,
                note=_(
                    "Leave encashment request %s from %s for %.1f days "
                    "(Amount: %s) needs your approval."
                ) % (
                    self.name,
                    self.employee_id.name,
                    self.encashment_days,
                    self.encashment_amount,
                ),
            )

    def action_approve(self):
        self.ensure_one()
        if not self.env.user.has_group(
            'mfx_leave_encashment.group_leave_encashment_manager'
        ):
            raise UserError(
                _("Only Leave Encashment Managers can approve requests.")
            )
        if self.state != 'submitted':
            raise UserError(_("Only submitted requests can be approved."))
        # Re-validate balance at approval time
        if self.encashment_days > self.available_days:
            raise UserError(
                _("Cannot approve. Available balance (%.1f days) is now "
                  "less than requested encashment (%.1f days).") % (
                    self.available_days,
                    self.encashment_days,
                )
            )
        # Validate accounting configuration
        if not self.journal_id or not self.debit_account_id or not self.credit_account_id:
            missing = []
            if not self.journal_id:
                missing.append(_("Journal"))
            if not self.debit_account_id:
                missing.append(_("Employer Expense Account"))
            if not self.credit_account_id:
                missing.append(_("Employee Payable Account"))
            raise UserError(
                _("Cannot approve: the following accounting fields are not "
                  "configured on this request: %s.\n\n"
                  "Please ask your Accounting Manager or System "
                  "Administrator to open this request and fill in the "
                  "missing accounting fields.\n\n"
                  "Tip: To avoid this in the future, set default accounts "
                  "under Settings > Employees > Leave Encashment Defaults "
                  "so that new requests are auto-filled.") % ', '.join(missing)
            )
        # Deduct leave balance
        self._deduct_leave_balance()
        # Create journal entry
        move = self._create_journal_entry()
        self.write({
            'state': 'approved',
            'approval_date': fields.Date.context_today(self),
            'approved_by': self.env.uid,
            'move_id': move.id,
        })
        # Mark activities as done
        self.activity_feedback(['mail.mail_activity_data_todo'])

    def action_reject(self):
        self.ensure_one()
        if not self.env.user.has_group(
            'mfx_leave_encashment.group_leave_encashment_manager'
        ):
            raise UserError(
                _("Only Leave Encashment Managers can reject requests.")
            )
        if self.state != 'submitted':
            raise UserError(_("Only submitted requests can be rejected."))
        self.write({'state': 'rejected'})
        self.activity_feedback(['mail.mail_activity_data_todo'])

    def action_reset_draft(self):
        self.ensure_one()
        if self.state not in ('submitted', 'rejected'):
            raise UserError(
                _("Only submitted or rejected requests can be reset to draft.")
            )
        self.write({'state': 'draft'})

    def action_view_journal_entry(self):
        self.ensure_one()
        if not self.move_id:
            raise UserError(_("No journal entry linked to this request."))
        return {
            'type': 'ir.actions.act_window',
            'name': _('Journal Entry'),
            'res_model': 'account.move',
            'res_id': self.move_id.id,
            'view_mode': 'form',
            'target': 'current',
        }

    # -------------------------------------------------------------------------
    # Business Logic
    # -------------------------------------------------------------------------

    def _deduct_leave_balance(self):
        """Deduct encashed days by reducing existing leave allocations."""
        self.ensure_one()
        allocations = self.env['hr.leave.allocation'].sudo().search([
            ('employee_id', '=', self.employee_id.id),
            ('holiday_status_id', '=', self.leave_type_id.id),
            ('state', '=', 'validate'),
        ], order='id desc')

        remaining = self.encashment_days
        for alloc in allocations:
            if remaining <= 0:
                break
            deductible = alloc.number_of_days - alloc.leaves_taken
            if deductible <= 0:
                continue
            deduct = min(remaining, deductible)
            alloc.write({
                'number_of_days': alloc.number_of_days - deduct,
            })
            alloc.message_post(
                body=_(
                    "Reduced by %.1f day(s) for leave encashment %s."
                ) % (deduct, self.name),
            )
            remaining -= deduct

        if remaining > 0:
            raise UserError(
                _("Could not fully deduct %.1f encashment days. "
                  "Insufficient allocation balance.") % self.encashment_days
            )

    def _create_journal_entry(self):
        """Create accounting journal entry for the encashment."""
        self.ensure_one()
        move_vals = {
            'journal_id': self.journal_id.id,
            'date': fields.Date.context_today(self),
            'ref': _('Leave Encashment - %s - %s') % (
                self.name, self.employee_id.name
            ),
            'line_ids': [
                Command.create({
                    'name': _('Leave Encashment: %s') % self.employee_id.name,
                    'account_id': self.debit_account_id.id,
                    'debit': self.encashment_amount,
                    'credit': 0.0,
                }),
                Command.create({
                    'name': _('Leave Encashment: %s') % self.employee_id.name,
                    'account_id': self.credit_account_id.id,
                    'debit': 0.0,
                    'credit': self.encashment_amount,
                }),
            ],
        }
        move = self.env['account.move'].sudo().create(move_vals)
        return move
