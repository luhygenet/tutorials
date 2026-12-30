from odoo import models, fields
from dateutil.relativedelta import relativedelta


class EstateModel(models.Model):
    _name = "estate.property"
    _description = "minimum estate model structure"

    def _default_date_availability(self):
        return fields.Date.today() + relativedelta(months=3)

    name = fields.Char(required=True, default="Unknown")
    description = fields.Text(help="provide a description please")
    property_type_id = fields.Many2one("estate.property.type", string="Property Type")
    sales_person_id = fields.Many2one(
        "res.users",
        string="Salesperson",
        index=True,
        tracking=True,
        default=lambda self: self.env.user,
    )

    buyer_id = fields.Many2one("res.users", string="Buyer", copy="False")
    # active = fields.Boolean(default=False)
    postcode = fields.Char()
    date_availability = fields.Date(default=_default_date_availability, copy=False)
    expected_price = fields.Float(required=True)
    selling_price = fields.Float(ui_readonly=True, copy=False)
    bedrooms = fields.Integer(default=2)
    living_area = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    garden_orientation = fields.Selection(
        [
            ("north", "North"),
            ("south", "South"),
            ("east", "East"),
            ("west", "West"),
        ]
    )
    state = fields.Selection(
        [
            ("new", "New"),
            ("offer_received", "Offer Received"),
            ("offer_accepted", "Offer Accepted"),
            ("sold", "Sold"),
            ("cancelled", "Cancelled"),
        ],
        default=False,
        copy=False,
        # required=True,
    )
    tag_ids = fields.Many2many("estate.tags")
