# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import tagged

from odoo.addons.point_of_sale.tests.test_frontend import TestPointOfSaleHttpCommon


@tagged("post_install", "-at_install")
class TestPosProductMultiBarcodeTour(TestPointOfSaleHttpCommon):
    def test_scanning_any_barcode_adds_the_same_product(self):
        """Every barcode of a product must resolve to it when scanned in the PoS.

        Only the main barcode lands in the PoS client-side index by default, so
        without this module the additional ones are reported as unknown.
        """
        product = self.env["product.product"].create(
            {
                "name": "Multi Barcode Product",
                "available_in_pos": True,
                "sale_ok": True,
                "list_price": 10.0,
                "taxes_id": False,
            }
        )
        product.barcode_ids = [
            (0, 0, {"name": "9780000010001", "sequence": 10}),
            (0, 0, {"name": "9780000010018", "sequence": 20}),
            (0, 0, {"name": "9780000010025", "sequence": 30}),
        ]
        self.main_pos_config.with_user(self.pos_user).open_ui()
        self.start_pos_tour("PosProductMultiBarcodeTour")
