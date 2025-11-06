from odoo import fields, models


class FinanceAuditLog(models.Model):
    _name = "finance.audit.log"
    _description = "Registro de auditoría"

    timestamp = fields.Datetime(auto_now_add=True)
    user_id = fields.Many2one("res.users", string="User")
    action = fields.Char()
    model_name = fields.Char()
    record_id = fields.Integer()
    old_values = fields.Text()
    new_values = fields.Text()
