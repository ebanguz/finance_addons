from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class FinanceTransaction(models.Model):
    _name = "finance.transaction"
    _description = "Transacción financiera"
    _order = "date desc"

    date = fields.Date(required=True, default=fields.Date.context_today)
    amount = fields.Float(required=True)
    description = fields.Char()
    workspace_id = fields.Many2one(
        "finance.budget.workspace", string="Workspace", required=True
    )
    category_id = fields.Many2one("finance.category", string="Category")
    account_id = fields.Many2one("finance.bank.account", string="Account")
    transaction_type = fields.Selection(
        [("income", "Income"), ("expense", "Expense"), ("transfer", "Transfer")],
        default="expense",
    )
    is_reconciled = fields.Boolean(default=False)
    recurring_expense_id = fields.Many2one(
        "finance.recurring.expense", string="Recurring Expense"
    )
    recurring_income_id = fields.Many2one(
        "finance.recurring.income", string="Recurring Income"
    )
    created_by_user_id = fields.Many2one(
        "res.users", string="Created by", default=lambda s: s.env.user
    )
    tags_ids = fields.Many2many("finance.tag", string="Tags")

    @api.constrains("amount")
    def _check_amount(self):
        for rec in self:
            if rec.amount <= 0:
                raise ValidationError(_("El monto debe ser mayor que 0"))
