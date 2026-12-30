from odoo import models, fields
from dateutil.relativedelta import relativedelta


class EstateTagsModel(models.Model):
    _name = "estate.tags"
    _description = "estate tags model"

    name = fields.Char(required=True)
    # active = fields.Boolean(default=False)
