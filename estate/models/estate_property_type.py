from odoo import models, fields
from dateutil.relativedelta import relativedelta


class EstateModelType(models.Model):
    _name = "estate.property.type"
    _description = "estate types model"

    name = fields.Char(required=True)
    # active = fields.Boolean(default=False)
