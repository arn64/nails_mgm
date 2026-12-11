# Part of Nails MGM. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class BeautyWeekday(models.Model):
    """Días de la semana (catálogo fijo) para elegir los días de trabajo."""

    _name = "beauty.weekday"
    _description = "Día de la semana"
    _order = "code"

    name = fields.Char(string="Día", required=True, translate=True)
    # Igual que date.weekday(): 0 = lunes ... 6 = domingo.
    code = fields.Integer(string="Número", required=True, readonly=True)

    # Constraint para asegurar que el código del día de la semana sea único.
    _code_unique = models.Constraint("UNIQUE(code)", "Cada día de la semana existe una sola vez.")
