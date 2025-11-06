from odoo import api, fields, models


class FinanceBankAccount(models.Model):
    _name = "finance.bank.account"
    _description = "Cuenta bancaria"

    name = fields.Char(required=True)
    account_number = fields.Char()
    account_type = fields.Selection(
        [("checking", "Checking"), ("savings", "Savings")], default="checking"
    )
    workspace_id = fields.Many2one("finance.budget.workspace", string="Workspace")
    currency_id = fields.Many2one(
        "res.currency", string="Currency", default=lambda s: s.env.company.currency_id
    )
    current_balance = fields.Monetary(
        currency_field="currency_id", compute="_compute_balance", store=True
    )
    is_active = fields.Boolean(default=True)

    transaction_ids = fields.One2many(
        "finance.transaction", "account_id", string="Transactions"
    )

    @api.depends("transaction_ids.amount", "transaction_ids.transaction_type")
    def _compute_balance(self):
        for rec in self:
            total = 0.0
            for t in rec.transaction_ids:
                if t.transaction_type == "income":
                    total += t.amount
                elif t.transaction_type == "expense":
                    total -= t.amount
            rec.current_balance = total
