from odoo import api, fields, models


class FinanceBudgetLine(models.Model):
    _name = "finance.budget.line"
    _description = "Línea de presupuesto"

    workspace_id = fields.Many2one("finance.budget.workspace", required=True)
    category_id = fields.Many2one("finance.category", required=True)
    amount_limit = fields.Float(required=True)
    period_start = fields.Date()
    period_end = fields.Date()
    alert_threshold = fields.Float(default=0.9)
    include_recurring = fields.Boolean(default=True)
    current_spent = fields.Float(compute="_compute_current_spent", store=True)
    remaining = fields.Float(compute="_compute_remaining", store=True)

    @api.depends("workspace_id", "category_id")
    def _compute_current_spent(self):
        for rec in self:
            domain = [
                ("workspace_id", "=", rec.workspace_id.id),
                ("category_id", "=", rec.category_id.id),
                ("transaction_type", "=", "expense"),
            ]
            transactions = self.env["finance.transaction"].search(domain)
            rec.current_spent = sum(transactions.mapped("amount"))
            rec.remaining = rec.amount_limit - rec.current_spent
