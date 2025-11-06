from odoo import fields, models


class FinanceTag(models.Model):
    _name = "finance.tag"
    _description = "Tag para transacciones"

    name = fields.Char(required=True)
