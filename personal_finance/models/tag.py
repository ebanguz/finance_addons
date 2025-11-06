from odoo import models, fields

class FinanceTag(models.Model):
    _name = 'finance.tag'
    _description = 'Tag para transacciones'

    name = fields.Char(required=True)
