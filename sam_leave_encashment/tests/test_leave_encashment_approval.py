from odoo import Command
from odoo.tests.common import TransactionCase
from odoo.exceptions import UserError


class TestLeaveEncashmentApproval(TransactionCase):
    """Tests for leave encashment submit/approve/reject state transitions."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.currency = cls.company.currency_id

        # Create calendar
        cls.calendar = cls.env['resource.calendar'].create({
            'name': 'Test Calendar 40h Approval',
            'hours_per_day': 8.0,
            'attendance_ids': [
                Command.create({'name': 'Mon AM', 'dayofweek': '0',
                                'hour_from': 8, 'hour_to': 12, 'day_period': 'morning'}),
                Command.create({'name': 'Mon PM', 'dayofweek': '0',
                                'hour_from': 13, 'hour_to': 17, 'day_period': 'afternoon'}),
                Command.create({'name': 'Tue AM', 'dayofweek': '1',
                                'hour_from': 8, 'hour_to': 12, 'day_period': 'morning'}),
                Command.create({'name': 'Tue PM', 'dayofweek': '1',
                                'hour_from': 13, 'hour_to': 17, 'day_period': 'afternoon'}),
                Command.create({'name': 'Wed AM', 'dayofweek': '2',
                                'hour_from': 8, 'hour_to': 12, 'day_period': 'morning'}),
                Command.create({'name': 'Wed PM', 'dayofweek': '2',
                                'hour_from': 13, 'hour_to': 17, 'day_period': 'afternoon'}),
                Command.create({'name': 'Thu AM', 'dayofweek': '3',
                                'hour_from': 8, 'hour_to': 12, 'day_period': 'morning'}),
                Command.create({'name': 'Thu PM', 'dayofweek': '3',
                                'hour_from': 13, 'hour_to': 17, 'day_period': 'afternoon'}),
                Command.create({'name': 'Fri AM', 'dayofweek': '4',
                                'hour_from': 8, 'hour_to': 12, 'day_period': 'morning'}),
                Command.create({'name': 'Fri PM', 'dayofweek': '4',
                                'hour_from': 13, 'hour_to': 17, 'day_period': 'afternoon'}),
            ],
        })

        # Create manager and employee
        cls.manager = cls.env['hr.employee'].create({
            'name': 'Test Manager',
            'resource_calendar_id': cls.calendar.id,
        })
        cls.employee = cls.env['hr.employee'].create({
            'name': 'Test Employee Approval',
            'resource_calendar_id': cls.calendar.id,
            'parent_id': cls.manager.id,
        })

        # Contract
        cls.contract = cls.env['hr.contract'].create({
            'name': 'Test Contract Approval',
            'employee_id': cls.employee.id,
            'wage': 60000,
            'state': 'open',
            'date_start': '2025-01-01',
            'resource_calendar_id': cls.calendar.id,
        })

        # Encashable leave type
        cls.leave_type = cls.env['hr.leave.type'].create({
            'name': 'Earned Leave (Approval Test)',
            'is_encashable': True,
            'requires_allocation': 'yes',
        })

        # Allocate 20 days
        allocation = cls.env['hr.leave.allocation'].create({
            'employee_id': cls.employee.id,
            'holiday_status_id': cls.leave_type.id,
            'number_of_days': 20,
            'allocation_type': 'regular',
        })
        allocation.action_validate()

        # Journal and accounts
        cls.journal = cls.env['account.journal'].create({
            'name': 'Encashment Journal Approval',
            'code': 'ENCW',
            'type': 'general',
        })
        cls.debit_account = cls.env['account.account'].create({
            'name': 'Encashment Expense Approval',
            'code': '998001',
            'account_type': 'expense',
        })
        cls.credit_account = cls.env['account.account'].create({
            'name': 'Employee Payable Approval',
            'code': '998002',
            'account_type': 'liability_current',
        })

    def _create_encashment(self, days=5):
        return self.env['hr.leave.encashment'].create({
            'employee_id': self.employee.id,
            'leave_type_id': self.leave_type.id,
            'encashment_days': days,
            'journal_id': self.journal.id,
            'debit_account_id': self.debit_account.id,
            'credit_account_id': self.credit_account.id,
        })

    def test_submit_state_transition(self):
        """Test submitting an encashment request transitions to submitted."""
        enc = self._create_encashment(5)
        self.assertEqual(enc.state, 'draft')
        enc.action_submit()
        self.assertEqual(enc.state, 'submitted')

    def test_submit_without_contract_fails(self):
        """Test that submit fails without active contract."""
        emp_no_contract = self.env['hr.employee'].create({
            'name': 'No Contract Employee',
            'resource_calendar_id': self.calendar.id,
        })
        enc = self.env['hr.leave.encashment'].create({
            'employee_id': emp_no_contract.id,
            'leave_type_id': self.leave_type.id,
            'encashment_days': 5,
            'journal_id': self.journal.id,
            'debit_account_id': self.debit_account.id,
            'credit_account_id': self.credit_account.id,
        })
        with self.assertRaises(UserError):
            enc.action_submit()

    def test_submit_exceeding_balance_fails(self):
        """Test that submitting more days than available fails."""
        enc = self._create_encashment(25)  # only 20 allocated
        with self.assertRaises(UserError):
            enc.action_submit()

    def test_approve_state_transition(self):
        """Test full approval: deducts balance + creates journal entry."""
        enc = self._create_encashment(5)
        enc.action_submit()
        enc.action_approve()
        self.assertEqual(enc.state, 'approved')
        self.assertTrue(enc.move_id)
        self.assertTrue(enc.approval_date)
        self.assertTrue(enc.approved_by)
        # Journal entry should be in draft (for accountant to review and post)
        self.assertEqual(enc.move_id.state, 'draft')

    def test_approve_creates_correct_journal_entry(self):
        """Test journal entry has correct debit/credit amounts."""
        enc = self._create_encashment(5)
        enc.action_submit()
        enc.action_approve()
        move = enc.move_id
        debit_line = move.line_ids.filtered(lambda l: l.debit > 0)
        credit_line = move.line_ids.filtered(lambda l: l.credit > 0)
        self.assertAlmostEqual(debit_line.debit, enc.encashment_amount, places=2)
        self.assertAlmostEqual(credit_line.credit, enc.encashment_amount, places=2)
        self.assertEqual(debit_line.account_id, self.debit_account)
        self.assertEqual(credit_line.account_id, self.credit_account)

    def test_reject_state_transition(self):
        """Test rejecting a submitted request."""
        enc = self._create_encashment(5)
        enc.action_submit()
        enc.action_reject()
        self.assertEqual(enc.state, 'rejected')

    def test_reset_to_draft(self):
        """Test reset to draft from submitted or rejected."""
        enc = self._create_encashment(5)
        enc.action_submit()
        enc.action_reject()
        enc.action_reset_draft()
        self.assertEqual(enc.state, 'draft')

    def test_cannot_approve_draft(self):
        """Test that approving a draft request fails."""
        enc = self._create_encashment(5)
        with self.assertRaises(UserError):
            enc.action_approve()

    def test_submit_non_encashable_type_fails(self):
        """Test that submitting with a non-encashable leave type fails."""
        non_encashable_type = self.env['hr.leave.type'].create({
            'name': 'Non-Encashable Leave',
            'is_encashable': False,
            'requires_allocation': 'yes',
        })
        allocation = self.env['hr.leave.allocation'].create({
            'employee_id': self.employee.id,
            'holiday_status_id': non_encashable_type.id,
            'number_of_days': 10,
            'allocation_type': 'regular',
        })
        allocation.action_validate()
        enc = self.env['hr.leave.encashment'].create({
            'employee_id': self.employee.id,
            'leave_type_id': non_encashable_type.id,
            'encashment_days': 3,
            'journal_id': self.journal.id,
            'debit_account_id': self.debit_account.id,
            'credit_account_id': self.credit_account.id,
        })
        with self.assertRaises(UserError):
            enc.action_submit()
