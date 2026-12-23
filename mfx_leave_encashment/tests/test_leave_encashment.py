from odoo import Command
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError


class TestLeaveEncashmentBasic(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.currency = cls.company.currency_id

        # Create resource calendar (5-day week, 8hrs/day)
        cls.calendar = cls.env['resource.calendar'].create({
            'name': 'Test Calendar 40h',
            'hours_per_day': 8.0,
            'attendance_ids': [
                Command.create({'name': 'Monday Morning', 'dayofweek': '0',
                                'hour_from': 8, 'hour_to': 12, 'day_period': 'morning'}),
                Command.create({'name': 'Monday Afternoon', 'dayofweek': '0',
                                'hour_from': 13, 'hour_to': 17, 'day_period': 'afternoon'}),
                Command.create({'name': 'Tuesday Morning', 'dayofweek': '1',
                                'hour_from': 8, 'hour_to': 12, 'day_period': 'morning'}),
                Command.create({'name': 'Tuesday Afternoon', 'dayofweek': '1',
                                'hour_from': 13, 'hour_to': 17, 'day_period': 'afternoon'}),
                Command.create({'name': 'Wednesday Morning', 'dayofweek': '2',
                                'hour_from': 8, 'hour_to': 12, 'day_period': 'morning'}),
                Command.create({'name': 'Wednesday Afternoon', 'dayofweek': '2',
                                'hour_from': 13, 'hour_to': 17, 'day_period': 'afternoon'}),
                Command.create({'name': 'Thursday Morning', 'dayofweek': '3',
                                'hour_from': 8, 'hour_to': 12, 'day_period': 'morning'}),
                Command.create({'name': 'Thursday Afternoon', 'dayofweek': '3',
                                'hour_from': 13, 'hour_to': 17, 'day_period': 'afternoon'}),
                Command.create({'name': 'Friday Morning', 'dayofweek': '4',
                                'hour_from': 8, 'hour_to': 12, 'day_period': 'morning'}),
                Command.create({'name': 'Friday Afternoon', 'dayofweek': '4',
                                'hour_from': 13, 'hour_to': 17, 'day_period': 'afternoon'}),
            ],
        })

        # Create employee
        cls.employee = cls.env['hr.employee'].create({
            'name': 'Test Employee',
            'resource_calendar_id': cls.calendar.id,
        })

        # Create contract
        cls.contract = cls.env['hr.contract'].create({
            'name': 'Test Contract',
            'employee_id': cls.employee.id,
            'wage': 50000,
            'state': 'open',
            'date_start': '2025-01-01',
            'resource_calendar_id': cls.calendar.id,
        })

        # Create encashable leave type
        cls.leave_type = cls.env['hr.leave.type'].create({
            'name': 'Earned Leave (Test)',
            'is_encashable': True,
            'requires_allocation': 'yes',
        })

        # Create non-encashable leave type
        cls.leave_type_casual = cls.env['hr.leave.type'].create({
            'name': 'Casual Leave (Test)',
            'is_encashable': False,
            'requires_allocation': 'yes',
        })

        # Create journal and accounts
        cls.journal = cls.env['account.journal'].create({
            'name': 'Encashment Journal Test',
            'code': 'ENCT',
            'type': 'general',
        })
        cls.debit_account = cls.env['account.account'].create({
            'name': 'Leave Encashment Expense Test',
            'code': '999001',
            'account_type': 'expense',
        })
        cls.credit_account = cls.env['account.account'].create({
            'name': 'Employee Payable Test',
            'code': '999002',
            'account_type': 'liability_current',
        })

    def test_leave_type_encashable_flag(self):
        """Test that is_encashable field works on leave type."""
        self.assertTrue(self.leave_type.is_encashable)
        self.assertFalse(self.leave_type_casual.is_encashable)

    def test_encashment_sequence(self):
        """Test that encashment records get auto-sequence."""
        encashment = self.env['hr.leave.encashment'].create({
            'employee_id': self.employee.id,
            'leave_type_id': self.leave_type.id,
            'encashment_days': 5,
            'journal_id': self.journal.id,
            'debit_account_id': self.debit_account.id,
            'credit_account_id': self.credit_account.id,
        })
        self.assertIn('ENC/', encashment.name)

    def test_working_days_computation(self):
        """Test working days per month calculated from calendar."""
        encashment = self.env['hr.leave.encashment'].create({
            'employee_id': self.employee.id,
            'leave_type_id': self.leave_type.id,
            'encashment_days': 5,
            'journal_id': self.journal.id,
            'debit_account_id': self.debit_account.id,
            'credit_account_id': self.credit_account.id,
        })
        # 5 days/week * 52 / 12 = 21.67
        self.assertAlmostEqual(encashment.working_days_per_month, 21.67, places=1)

    def test_per_day_rate_computation(self):
        """Test per day rate = wage / working_days_per_month."""
        encashment = self.env['hr.leave.encashment'].create({
            'employee_id': self.employee.id,
            'leave_type_id': self.leave_type.id,
            'encashment_days': 5,
            'journal_id': self.journal.id,
            'debit_account_id': self.debit_account.id,
            'credit_account_id': self.credit_account.id,
        })
        expected_rate = 50000 / encashment.working_days_per_month
        self.assertAlmostEqual(encashment.per_day_rate, expected_rate, places=2)

    def test_encashment_amount_computation(self):
        """Test encashment amount = days * per_day_rate."""
        encashment = self.env['hr.leave.encashment'].create({
            'employee_id': self.employee.id,
            'leave_type_id': self.leave_type.id,
            'encashment_days': 5,
            'journal_id': self.journal.id,
            'debit_account_id': self.debit_account.id,
            'credit_account_id': self.credit_account.id,
        })
        expected = 5 * encashment.per_day_rate
        self.assertAlmostEqual(encashment.encashment_amount, expected, places=2)

    def test_encashment_days_must_be_positive(self):
        """Test that zero or negative days raise validation error."""
        with self.assertRaises(ValidationError):
            self.env['hr.leave.encashment'].create({
                'employee_id': self.employee.id,
                'leave_type_id': self.leave_type.id,
                'encashment_days': 0,
                'journal_id': self.journal.id,
                'debit_account_id': self.debit_account.id,
                'credit_account_id': self.credit_account.id,
            })
