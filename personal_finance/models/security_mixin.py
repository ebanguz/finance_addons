from odoo import _, exceptions, models


class FinanceSecurityMixin(models.AbstractModel):
    _name = "finance.security.mixin"
    _description = "Mixin para seguridad de workspaces"

    def _check_workspace_access(self, workspace_id):
        # Basic example: user must be owner or member
        if not workspace_id:
            return True
        user = self.env.user
        if user.has_group("base.group_system"):
            return True
        if workspace_id.owner_id.id == user.id:
            return True
        if user in workspace_id.member_ids:
            return True
        raise exceptions.AccessError(
            _("No tienes permiso para acceder a este workspace.")
        )
