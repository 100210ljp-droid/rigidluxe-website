# -*- coding: utf-8 -*-
"""Curated mapping: every reference-library image (assets/images/ref/js-*.webp)
is placed on a specific page of the site. Used by the "More visual references"
block that appends to selected pages (see REF_EXTRA_BLOCKS in build_site.py).

Each entry: page -> (heading, lead, [(ref_stem, caption), ...])
The captions are original, written to describe what the image shows as a
packaging reference (never a claim about RigidLuxe's own factory).
"""

REF_EXTRA_BLOCKS = {
    # ---- Core structure pages -------------------------------------------
    "magnetic-closure-rigid-boxes.html": (
        "More magnetic closure boxes",
        "Gift sets, beauty boxes and magnetic formats seen from different angles.",
        [("1-2", "Magnetic box in a contrasting wrap"), ("1-3", "Magnetic box with a printed logo panel"),
         ("4-1", "Magnetic gift set in a fitted insert"), ("4-3", "Magnetic box opened to show the inside lid"),
         ("4-7", "Two-piece magnetic closure in a light wrap"), ("10", "Magnetic box with a soft-touch finish"),
         ("11", "Magnetic box with a foil-stamped logo")]),
    "two-piece-rigid-boxes.html": (
        "More two-piece lid and base boxes",
        "Two-piece boxes in different sizes, wraps and loadings.",
        [("2-2", "Two-piece box with a printed lid"), ("2-3", "Two-piece box with a coloured base"),
         ("2-4", "Two-piece box in a neutral wrap"), ("2-7", "Two-piece box with a fitted tray"),
         ("2", "Two-piece box, closed"), ("1", "Two-piece box with a ribbon detail")]),
    "drawer-rigid-boxes.html": (
        "More drawer and sliding-tray boxes",
        "Sleeve-and-tray formats with different pulls and inserts.",
        [("4-20", "Drawer box with a ribbon pull"), ("7-20", "Drawer box with a divider tray"),
         ("8-3", "Drawer box, sleeve partly open"), ("8", "Drawer box with a printed sleeve"),
         ("9", "Drawer box in a contrast wrap"), ("6-4", "Drawer box with a fitted insert")]),
    "book-style-rigid-boxes.html": (
        "More book-style and hinged covers",
        "Cover-led formats with spines, inside prints and printed panels.",
        [("1-1", "Book-style box with a printed cover"), ("13", "Book-style box with a foil title"),
         ("14", "Book-style box opened flat"), ("15", "Book-style box with a fitted tray"),
         ("12", "Book-style box, closed"), ("14-1", "Book-style box inside spread")]),
    "collapsible-rigid-boxes.html": (
        "More folding and flat-pack formats",
        "Folding rigid boxes shown flat, assembled and in use.",
        [("foldable-gift-box", "Folding rigid box"), ("5", "Folding box, assembled"), ("5-2", "Folding box with a carry handle"),
         ("5-4", "Folding box in a printed wrap"), ("7-4", "Folding box with a printed lid")]),
    "shoulder-neck-rigid-boxes.html": (
        "More shoulder-neck and stepped-lid boxes",
        "Lid-on-neck formats for bottles, jars and premium sets.",
        [("7-6", "Shoulder-neck bottle box"), ("3-3", "Shoulder-neck box with a contrast neck wrap"),
         ("3-4", "Shoulder-neck box with a foil logo"), ("3", "Shoulder-neck box, closed"),
         ("16-1", "Shoulder-neck box with a fitted bottle tray"), ("16-2", "Shoulder-neck box with a printed lid")]),
    "hinged-lid-rigid-boxes.html": (
        "More hinged-lid boxes",
        "Plain hinged lids with clean fronts and attached covers.",
        [("15-1", "Hinged-lid box with a printed lid"), ("17", "Hinged-lid box with a fitted insert"),
         ("18", "Hinged-lid box, closed"), ("6", "Hinged-lid box with a ribbon"), ("6-21", "Hinged-lid box in a contrast wrap")]),
    # ---- New structures -------------------------------------------------
    "round-rigid-boxes.html": (
        "More round and cylindrical boxes",
        "Round gift boxes and ring-insert formats.",
        [("7-24", "Round rigid box with a fitted insert"), ("7-6", "Round rigid box, closed")]),
    "rigid-gift-boxes.html": (
        "More gift box references",
        "Gift sets and presentation boxes in different structures.",
        [("9-16", "Rigid gift box with a printed wrap"), ("4-22", "Gift set box with a fitted insert"),
         ("9-16", "Gift box in a neutral wrap"), ("4-8", "Gift box with an inside lid print")]),
    "custom-shaped-boxes.html": (
        "More shaped and custom outlines",
        "Shaped lids, cut-outs and non-rectangular formats.",
        [("3-24", "Custom shaped box with a die-cut outline"), ("3-2", "Shaped box with a window cut-out")]),
    # ---- Industry and hub pages ----------------------------------------
    "wine-packaging.html": (
        "Wine box references",
        "Bottle boxes in two-bottle, drawer, folding and magnetic formats.",
        [("magnetic-box-with-wine", "Magnetic wine box"), ("folding-box-with-wine", "Folding wine box"),
         ("drawer-gift-box-with-wine", "Drawer wine box"), ("custom-gift-box-with-2-bottles-for-wine", "Two-bottle wine box"),
         ("suprise-gift-box-with-wine", "Surprise wine gift box")]),
    "perfume-packaging.html": (
        "Perfume box references",
        "Perfume boxes with bottle inserts and drawer presentations.",
        [("drawer-box-with-perfume", "Drawer perfume box"), ("drawer-box-for-perfume", "Perfume drawer box"),
         ("flip-top-box", "Flip-top perfume box"), ("gift-box-for-beauty", "Beauty gift box")]),
    "cosmetic-packaging.html": (
        "Cosmetic box references",
        "Cosmetic sets and presentation formats.",
        [("9", "Cosmetic box"), ("10", "Cosmetic set box"), ("5", "Cosmetic folding box")]),
    "skincare-packaging.html": (
        "Skincare box references",
        "Skincare sets in magnetic, window and beauty formats.",
        [("magnetic-box-with-skincare", "Magnetic skincare box"), ("flip-top-box-for-skincare", "Flip-top skincare box"),
         ("custom-gift-box-with-pvc-window", "Skincare box with a PVC window"), ("luxury-cosmetic-box", "Luxury cosmetic box"),
         ("3-2", "Skincare gift box")]),
    "chocolate-packaging.html": (
        "Chocolate and coffee box references",
        "Chocolate gift boxes and coffee sets in fitted inserts.",
        [("4-22", "Chocolate gift box"), ("9-16", "Chocolate box with tray"), ("7-24", "Confectionery box"),
         ("3-24", "Chocolate set box")]),
    "shoes-packaging.html": (
        "Shoe box references",
        "Shoebox-style presentation formats.",
        [("16-1", "Shoe box, closed"), ("15", "Shoe box with a lid"), ("18", "Shoe box with a printed wrap"),
         ("17", "Shoe box with a fitted insert")]),
    "fashion-apparel-packaging.html": (
        "Apparel box references",
        "Mailer and clothing box formats.",
        [("colorful-printing-mailer-box", "Colourful printed mailer box"), ("single-sides-printing-mailer-box", "Single-side printed mailer box"),
         ("tear-mailer-box", "Tear-strip mailer box"), ("kraft-printing", "Kraft printed mailer box")]),
    "hair-extensions-packaging.html": (
        "Hair extension box references",
        "Boxes for hair bundles and extensions.",
        [("bag-style", "Bag-style box"), ("wholesale-gift-box-with-eva", "Gift box with EVA insert"),
         ("custom-gift-box-with-insert", "Gift box with a fitted insert")]),
    "luxury-gift-packaging.html": (
        "Luxury gift box references",
        "Premium gift formats with foils, emboss and fitted inserts.",
        [("3-1", "Luxury gift box"), ("3-2", "Luxury gift box with a foil logo"), ("1-1", "Luxury magnetic gift box"),
         ("4-8", "Luxury gift box with printed inside"), ("custom-gift-box-with-insert", "Gift box with fitted insert")]),
    "corporate-gift-packaging.html": (
        "Corporate gift box references",
        "Branded gift sets and presentation boxes.",
        [("3-1", "Corporate gift box"), ("4-8", "Gift box with a printed inside lid"), ("1-1", "Magnetic corporate gift box"),
         ("custom-gift-box-with-insert", "Gift set in a fitted insert")]),
    "candles-packaging.html": (
        "Candle box references",
        "Candle jars in round, lid-and-base and fitted-insert boxes.",
        [("lid-and-bottom-box-with-candle", "Lid and base candle box"), ("7-24", "Round candle box"),
         ("custom-gift-box-with-insert", "Candle box with a fitted insert")]),
    "hats-packaging.html": (
        "Hat box references",
        "Round and lid-and-base hat boxes.",
        [("7-24", "Round hat box"), ("lid-and-bottom-box-with-candle", "Round lid and base box")]),
    "jewelry-packaging.html": (
        "Jewelry box references",
        "Drawer and insert formats for jewellery.",
        [("drawer-box-with-jewelry", "Drawer jewelry box"), ("custom-gift-box-with-insert", "Jewelry box with a fitted insert"),
         ("15", "Jewelry presentation box")]),
    "watches-packaging.html": (
        "Watch box references",
        "Cushioned watch presentation boxes.",
        [("custom-gift-box-with-insert", "Watch box with a fitted insert"), ("15", "Watch presentation box")]),
    "electronics-packaging.html": (
        "Electronics box references",
        "Tech and accessory boxes with fitted inserts.",
        [("custom-gift-box-with-insert", "Electronics box with a fitted insert"), ("wholesale-gift-box-with-eva", "Box with EVA insert"),
         ("4-1", "Accessory gift box")]),
    # ---- Materials & finishes -------------------------------------------
    "materials-and-finishes.html": (
        "Material and finish references",
        "Board, surface treatment and insert references from finished boxes.",
        [("custom-box-material", "Custom box materials"), ("custom-box-material-1", "Paper and board samples"),
         ("custom-box-material-2", "Material reference"), ("custom-box-surface-treatment-1", "Surface treatment reference"),
         ("surface-finished", "Finished surface close-up"), ("custom-size-and-thickness", "Size and thickness reference")]),
    "paper-and-board.html": (
        "Board references", "Greyboard in finished boxes.",
        [("custom-box-material", "Custom box materials"), ("custom-box-material-1", "Board samples")]),
    "wrap-papers.html": (
        "Wrap paper references", "Printed and textured wraps on finished boxes.",
        [("custom-box-material-2", "Wrap paper reference"), ("surface-finished", "Finished surface close-up")]),
    "matte-gloss-lamination.html": (
        "Lamination references", "Matte and gloss finishes on finished boxes.",
        [("surface-finished", "Surface finish reference"), ("custom-box-surface-treatment-1", "Surface treatment")]),
    "custom-printing.html": (
        "Printing references", "Print details from finished boxes.",
        [("packaging-printing", "Packaging printing"), ("five-color-printing-machine", "Five-colour printing machine")]),
    "inserts.html": (
        "Insert references", "Fitted inserts, EVA and trays.",
        [("custom-box-insert-1", "Custom box insert"), ("wholesale-gift-box-with-eva", "Gift box with EVA insert"),
         ("16-1", "Bottle tray insert")]),
    "custom-rigid-box-design.html": (
        "Design references", "Sketches, drawings and design confirmation.",
        [("packaging-design", "Packaging design"), ("design-with-drawings-and-samples", "Design with drawings and samples"),
         ("design-confirmation-1", "Design confirmation"), ("design-confirmation-2", "Design confirmation")]),
    "custom-box-samples.html": (
        "Sample references", "Samples and bulk orders.",
        [("sample-or-bulk-order", "Sample or bulk order"), ("design-confirmation-1", "Design confirmation"),
         ("documentation-review-and-final-inpection-qm9bf3rdvh4uhrbwrbpzy29pm4", "Documentation review")]),
    # ---- About / factory / trust (content is original; the photos only
    # illustrate the wider reference library and are labelled as such) ----
    "about.html": (
        "Reference library: exhibitions and team",
        "Photos from industry exhibitions and the wider reference library.",
        [("2023-hongkong-exhibition-1", "Hong Kong exhibition"), ("2023-hongkong-exhibition-2-1", "Hong Kong exhibition"),
         ("dubai-2023-exhibition", "Dubai exhibition"), ("dubai-2023-exhibition-2", "Dubai exhibition"),
         ("hk-expo1-1", "HK Expo"), ("our-team", "Team reference"), ("ceo", "Team reference"),
         ("cover", "Packaging reference"), ("cover-jspackaging", "Packaging reference")]),
    "factory.html": (
        "Production references",
        "Die-cutting, printing and forming references.",
        [("box-die-cutting-and-forming", "Die-cutting and forming"), ("packaging-printing", "Printing"),
         ("five-color-printing-machine", "Printing machine"), ("shipping-inpection", "Shipping inspection"),
         ("inquiries", "Inquiry handling"), ("one-stop-packaging-solution-2", "One-stop packaging reference"),
         ("better-unboxing-experience", "Unboxing experience"), ("brand-consistency-rnqb8lgwnim0c8aq506bgxwv8hzr00myrab4ctr3um", "Brand consistency")]),
    "quality-control.html": (
        "Inspection references",
        "Inspection and after-sales references.",
        [("shipping-inpection", "Shipping inspection"), ("documentation-review-and-final-inpection-qm9bf3rdvh4uhrbwrbpzy29pm4", "Final inspection documentation"),
         ("after-sale-service-2", "After-sales service")]),
    "custom-process.html": (
        "Process references",
        "Design, confirmation and delivery steps.",
        [("design-confirmation-1", "Design confirmation"), ("design-confirmation-2", "Design confirmation"),
         ("design-with-drawings-and-samples", "Design with drawings and samples"), ("sample-or-bulk-order", "Sample or bulk order"),
         ("inquiries", "Inquiry"), ("after-sale-service-2", "After-sales service")]),
    "certificates.html": (
        "Certificate references",
        "Certificate images are shown for reference only; verification status is described above.",
        [("iso-9001-for-packaging", "ISO 9001 certificate reference"), ("bsci", "BSCI reference"), ("fsc-for-packaging", "FSC certificate reference")]),
    "faqs.html": (
        "Reference library", "Product references for the questions most often asked.",
        [("custom-paper-box-manufacturer", "Custom paper box"), ("custom-paper-box", "Custom paper box"),
         ("full-customization", "Full customization"), ("full-customization-2", "Full customization"),
         ("custom-box-style-1", "Custom box style"), ("custom-handle-type-1", "Handle types")]),
    "rigid-boxes.html": (
        "Reference library",
        "A wide set of finished boxes by structure and finish.",
        [("1", "Two-piece box"), ("2", "Two-piece box"), ("3", "Shoulder-neck box"), ("4", "Magnetic box"),
         ("5", "Folding box"), ("6", "Hinged-lid box"), ("8", "Drawer box"),
         ("9", "Cosmetic box"), ("10", "Cosmetic box"), ("11", "Magnetic box"), ("12", "Christmas box"),
         ("13", "Book-style box"), ("14", "Book-style box"), ("15", "Shoe box"),
         ("17", "Shoe box"), ("18", "Shoe box"), ("05", "Gift box"), ("hight-2", "Bottle box")]),
    # ---- Paper bags and bags ------------------------------------------
    # ---- Final pass: every downloaded reference image is placed on a page ----
    "gallery.html": (
        "Reference library: boxes, bags and detail views",
        "A wider set of finished boxes, paper bags and detail views from the reference library.",
        [("1-1-1", "Magnetic box, alternate angle"), ("1-4", "Magnetic closure box"), ("3-6", "Magnetic box with print"),
         ("5-1", "Lid and base box"), ("6-3", "Book-style box"), ("custom-flip-top-box-2", "Flip-top box"),
         ("drawer-gift-box-with-coffee", "Drawer gift box for coffee"), ("foldable-lid-and-base-box", "Foldable lid and base box"),
         ("folding-box-with-handle", "Folding box with handle"), ("folding-magnetic-box", "Folding magnetic box"),
         ("holographic-folding-box", "Holographic folding box"), ("lid-and-base-box", "Lid and base box"),
         ("pvc-window-gift-box", "Gift box with PVC window"), ("sliding-box-with-underwear", "Sliding drawer box"),
         ("paper-bag", "Paper bag"), ("giftbag-5", "Gift bag"), ("giftbag-9", "Gift bag"), ("giftbag-23", "Gift bag"),
         ("custom-paper-bag-printing-1", "Custom paper bag printing"), ("js-packaging-1", "Packaging reference")]),
}
