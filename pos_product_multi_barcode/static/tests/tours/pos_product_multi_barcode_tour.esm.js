import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import {registry} from "@web/core/registry";
import {scan_barcode} from "@point_of_sale/../tests/generic_helpers/utils";

registry.category("web_tour.tours").add("PosProductMultiBarcodeTour", {
    steps: () =>
        [
            Chrome.startPoS(),
            Dialog.confirm("Open Register"),

            // The main barcode is the one POS indexes by default.
            scan_barcode("9780000010001"),
            ProductScreen.selectedOrderlineHas("Multi Barcode Product", 1),

            // Each additional barcode must resolve to that same product rather than
            // raising "unknown barcode", so the quantity keeps going up on one line.
            scan_barcode("9780000010018"),
            ProductScreen.selectedOrderlineHas("Multi Barcode Product", 2),
            scan_barcode("9780000010025"),
            ProductScreen.selectedOrderlineHas("Multi Barcode Product", 3),

            Chrome.endTour(),
        ].flat(),
});
