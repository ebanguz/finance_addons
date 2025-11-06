from odoo import fields, models


class QuickTransactionWizard(models.TransientModel):
    _name = "personal_finance.quick.transaction"
    _description = "Wizard rápida para transacción"

    workspace_id = fields.Many2one("finance.budget.workspace", required=True)
    amount = fields.Float(required=True)
    description = fields.Char()
    category_id = fields.Many2one("finance.category")
    account_id = fields.Many2one("finance.bank.account")

    def action_create(self):
        self.ensure_one()
        self.env["finance.transaction"].create(
            {
                "workspace_id": self.workspace_id.id,
                "amount": self.amount,
                "description": self.description,
                "category_id": self.category_id.id if self.category_id else False,
                "account_id": self.account_id.id if self.account_id else False,
                "transaction_type": "expense" if self.amount > 0 else "income",
            }
        )
        return {"type": "ir.actions.act_window_close"}
