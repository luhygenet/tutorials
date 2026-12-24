from odoo import models, fields
class EstateHouseModel(models.Model):
    _name = 'estate.houses' 
    _description = "minimum estate model house"

    name = fields.Char(required = True)
    description = fields.Text(help = 'provide a description please')
    postcode = fields.Char()