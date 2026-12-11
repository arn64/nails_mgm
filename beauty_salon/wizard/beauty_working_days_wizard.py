# Part of Nails MGM. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models
from odoo.exceptions import UserError


class BeautyWorkingDaysWizard(models.TransientModel):
    """Asistente para elegir los días en que se puede reservar por la web."""

    _name = "beauty.working.days.wizard"
    _description = "Días de trabajo del salón"

    day_ids = fields.Many2many(
        "beauty.weekday",
        "beauty_working_days_wizard_weekday_rel",
        "wizard_id",
        "weekday_id",
        string="Días de trabajo",
        default=lambda self: self._default_day_ids(),
    )

    @api.model
    def _default_day_ids(self):
        codes = self.env["beauty.appointment"]._booking_working_weekdays()
        return self.env["beauty.weekday"].search([("code", "in", list(codes))])

    def action_apply(self):
        self.ensure_one()
        if not self.day_ids:
            raise UserError("Marca al menos un día de trabajo.")
        self.env["beauty.appointment"]._booking_set_working_weekdays(self.day_ids.mapped("code"))
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "type": "success",
                "message": "Días de trabajo guardados: %s." % ", ".join(self.day_ids.mapped("name")),
                "next": {"type": "ir.actions.act_window_close"},
            },
        }
