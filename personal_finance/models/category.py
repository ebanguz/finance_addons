from odoo import fields, models


class FinanceCategory(models.Model):
    _name = "finance.category"
    _description = "Categoría de gasto/ingreso"
    _parent_store = True

    name = fields.Char(required=True)
    parent_id = fields.Many2one("finance.category", string="Parent")
    child_ids = fields.One2many("finance.category", "parent_id", string="Children")
    parent_path = fields.Char(index=True)  # ✅ Campo obligatorio para _parent_store
    type = fields.Selection(
        [("income", "Income"), ("expense", "Expense"), ("transfer", "Transfer")],
        default="expense",
    )
    icon_type = fields.Selection(
        [("font", "FontAwesome"), ("image", "Image")], default="font"
    )
    icon_value = fields.Char()
    color_hex = fields.Char()
    is_ant_expense = fields.Boolean(default=False)
    is_shared = fields.Boolean(default=False)
    workspace_id = fields.Many2one("finance.budget.workspace", string="Workspace")
