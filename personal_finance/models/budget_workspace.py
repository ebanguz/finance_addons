from odoo import _, fields, models
from odoo.exceptions import ValidationError


class FinanceBudgetWorkspace(models.Model):
    _name = "finance.budget.workspace"
    _description = "Workspace financiero"

    name = fields.Char(required=True)
    type = fields.Selection(
        [("personal", "Personal"), ("pareja", "Pareja"), ("casa", "Casa")],
        default="personal",
    )
    owner_id = fields.Many2one(
        "res.users", string="Owner", required=True, default=lambda self: self.env.user
    )
    member_ids = fields.Many2many("res.users", string="Members")
    status = fields.Selection(
        [("active", "Active"), ("archived", "Archived")], default="active"
    )
    currency_id = fields.Many2one(
        "res.currency", string="Currency", default=lambda s: s.env.company.currency_id
    )
    active = fields.Boolean(default=True)
    budget_line_ids = fields.One2many(
        "finance.budget.line", "workspace_id", string="Budget Lines"
    )

    def unlink(self):
        for rec in self:
            if rec.member_ids:
                raise ValidationError(
                    _("No se puede eliminar un workspace con miembros asignados.")
                )
        return super().unlink()
