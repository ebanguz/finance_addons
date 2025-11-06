from dateutil.relativedelta import relativedelta

from odoo import fields, models


class FinanceRecurringExpense(models.Model):
    _name = "finance.recurring.expense"
    _description = "Gasto recurrente"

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

    def generate_transactions(self, date_from, date_to):
        # Simple generator: create one transaction per month in interval for monthly
        # recurrence
        created = self.env["finance.transaction"]
        current = date_from
        while current <= date_to:
            self.env["finance.transaction"].create(
                {
                    "date": current,
                    "amount": self.amount,
                    "description": f"Recurring expense {self.id}",
                    "workspace_id": self.workspace_id.id,
                    "category_id": self.category_id.id if self.category_id else False,
                    "account_id": self.account_id.id if self.account_id else False,
                    "transaction_type": "expense",
                    "recurring_expense_id": self.id,
                }
            )
            if self.recurrence_type == "monthly":
                current = current + relativedelta(months=1)
            else:
                current = current + relativedelta(weeks=1)
            created += 1
        return True
