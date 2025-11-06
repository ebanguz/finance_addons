from odoo import fields, models


class FinanceRecurringIncome(models.Model):
    _name = "finance.recurring.income"
    _description = "Ingreso recurrente"

    name = fields.Char()
    workspace_id = fields.Many2one("finance.budget.workspace", required=True)
    category_id = fields.Many2one("finance.category")
    amount = fields.Float(required=True)
    recurrence_type = fields.Selection(
        [("monthly", "Monthly"), ("weekly", "Weekly")], default="monthly"
    )
    day_of_month = fields.Integer()
    start_date = fields.Date()
    end_date = fields.Date()
    account_id = fields.Many2one("finance.bank.account")
    auto_create_transaction = fields.Boolean(default=True)
    tolerance_days = fields.Integer(default=2)
    active = fields.Boolean(default=True)
