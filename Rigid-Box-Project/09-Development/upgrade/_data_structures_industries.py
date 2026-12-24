# -*- coding: utf-8 -*-
"""Data for the 2026-12 upgrade: new box structures, new industries, materials library,
cost centre, shipping centre, video plan, case studies, glossary, checklists."""

# ---------------------------------------------------------------------------
# New rigid box structure pages (slug, title, eyebrow, tagline, intro, image,
# image_alt, best_for[], benefits[], specs[], faq[], related[], buyer_note)
# ---------------------------------------------------------------------------
ROUND_BOX = {
    "slug": "round-rigid-boxes.html",
    "title": "Round Rigid Boxes",
    "eyebrow": "Rigid box structure",
    "tagline": "Cylindrical rigid boxes for candles, hats, bottles and gift sets, built around a rolled wall and a fitted lid.",
    "intro": "A round rigid box replaces the folded corner of a rectangular box with a continuous rolled wall. That makes it the natural format for cylindrical products such as candles, tumblers, hat boxes and round gift sets, where the box shape should follow the product instead of fighting it.",
    "buyer_note": "Round boxes are usually more expensive per unit than rectangular boxes at the same dimensions, because the wall is rolled rather than folded and the lid and base need a consistent round fit. Confirm the diameter tolerance and lid fit on a physical sample before production.",
    "image": "assets/images/product-magnetic-closure.webp",
    "image_alt": "Round rigid box concept with lid and base, used as a structure reference for cylindrical packaging",
    "best_for": [
        "Candles and candle jars with a fixed diameter",
        "Hat and cap boxes that need a full, undistorted shape",
        "Round gift sets such as cookie tins or tea collections",
        "Bottles and jars where a round cavity looks cleaner than square corners",
        "Promotional drums and cosmetic gift sets",
    ],
    "benefits": [
        "The round wall follows the product diameter and needs no corner clearance",
        "A lid and base in the same diameter reads as a classic gift format",
        "Works with a paperboard or EVA ring insert to stop sideways movement",
        "Print wraps continuously around the wall for a clean brand panel",
    ],
    "specs": [
        ("Typical diameters", "70 mm to 350 mm internal diameter, confirmed per project"),
        ("Wall build", "Rolled greyboard wall with printed wrap, thickness confirmed by size and weight"),
        ("Lid fit", "Lift-off lid or telescoping lid, friction and clearance confirmed on sample"),
        ("Insert options", "Paperboard ring, EVA ring, moulded pulp, velvet-lined tray"),
        ("Finish options", "Print, foil, emboss, lamination, spot UV on the wrap"),
        ("MOQ", "From 5,000 units per size and structure"),
    ],
    "faq": [
        ("Is a round rigid box more expensive than a rectangular box?", "Usually yes at the same overall dimensions, because the wall is rolled and the lid and base need a consistent round fit. The gap narrows at larger volumes and widens on small diameters."),
        ("Can a round box have a magnetic closure?", "A round box is normally a lift-off lid or a telescoping lid rather than a hinged magnetic flap. A round book-style format is possible but needs a dedicated structural design and sample."),
        ("What insert holds a candle inside a round box?", "A paperboard or EVA ring at the base diameter is the usual choice. The ring stops sideways movement; the base board carries the weight. Confirm the fit with the actual candle jar."),
        ("Can the logo be printed around the curved wall?", "Yes. A printed wrap covers the full circumference, so a logo can sit once on the front or repeat around the wall. Foil and emboss on a curved wall need a sample check."),
    ],
    "related": ["two-piece-rigid-boxes.html", "shoulder-neck-rigid-boxes.html", "candles-packaging.html", "hats-packaging.html"],
}

RIGID_GIFT_BOX = {
    "slug": "rigid-gift-boxes.html",
    "title": "Rigid Gift Boxes",
    "eyebrow": "Rigid box structure",
    "tagline": "Presentation-first rigid gift boxes for corporate gifts, seasonal sets and premium retail, built on the same board and wrap system as any rigid box.",
    "intro": "A rigid gift box is less a single structure than a brief: the box has to look like a gift before it is opened and protect the contents after. Most gift projects use one of the core structures — magnetic closure, two-piece, drawer or book-style — with a gift-oriented wrap, ribbon and insert.",
    "buyer_note": "The structure should be chosen from the product and the unboxing moment, not from the word gift. A two-piece box is the simplest gift format; a magnetic book-style box or a drawer box adds ceremony. Confirm ribbon, insert and wrap together, because they change the cost and the sample.",
    "image": "assets/images/product-book-style.webp",
    "image_alt": "Rigid gift box in book-style format with a printed wrap and ribbon, shown as a gift packaging reference",
    "best_for": [
        "Corporate and client gifts with a branded unboxing moment",
        "Seasonal and holiday gift sets",
        "Premium retail gift-with-purchase and loyalty kits",
        "Wedding and event favour boxes",
        "Multi-item gift sets that need a fitted insert",
    ],
    "benefits": [
        "Uses the same proven rigid box structures as the main catalog",
        "Ribbon, foil, emboss and special wrap can be combined on one box",
        "A fitted insert turns a loose gift into a presented set",
        "The structure can be reused across seasons by changing the wrap",
    ],
    "specs": [
        ("Base structures", "Two-piece, magnetic closure, drawer, book-style, hinged-lid"),
        ("Typical sizes", "Small favour boxes from 80 mm to large gift sets over 400 mm"),
        ("Wrap and finish", "Printed wrap, special paper, foil, emboss, lamination, spot UV"),
        ("Add-ons", "Ribbon pull, satin bow, elastic band, magnet, custom insert"),
        ("MOQ", "From 5,000 units per size and structure"),
        ("Seasonal planning", "Confirm the production window before committing to a holiday launch date"),
    ],
    "faq": [
        ("Which structure is best for a gift box?", "It depends on the gift. Two-piece is the simplest and most stackable; magnetic book-style and drawer boxes give a more ceremonial opening. Send the product and the intended unboxing moment and we can compare two structures."),
        ("Can I add a ribbon and a bow to a rigid gift box?", "Yes. Ribbon pulls, satin bows and elastic bands can be added to drawer and two-piece boxes. Confirm the ribbon colour, width and attachment point on the sample."),
        ("Can the same gift box be reused for a different season?", "The structure can, by changing the printed wrap. The tooling for die-cutting and the insert may stay the same if the size and product do not change."),
        ("What is the minimum order for a gift box?", "From 5,000 units per size and structure. Seasonal gift boxes with a new wrap still need a new print run, so plan the quantity before the season."),
    ],
    "related": ["luxury-gift-packaging.html", "corporate-gift-packaging.html", "magnetic-closure-rigid-boxes.html", "inserts.html"],
}

CUSTOM_SHAPED_BOX = {
    "slug": "custom-shaped-boxes.html",
    "title": "Custom Shaped Rigid Boxes",
    "eyebrow": "Rigid box structure",
    "tagline": "Die-cut rigid boxes with outlines beyond the rectangle — shaped lids, cut-out silhouettes and non-standard profiles.",
    "intro": "A custom shaped box uses a die-cut outline instead of a standard rectangular panel. The silhouette can echo the product, a logo or a seasonal motif. Shaped boxes are a design-led format: the shape has to be drawable as a die line, buildable as a wrapped board and strong enough to protect the product.",
    "buyer_note": "A shaped box is only as good as its die line. Send the product dimensions and a sketch or vector of the intended outline; we will confirm whether the shape can be die-cut, wrapped cleanly and fitted with an insert before quoting.",
    "image": "assets/images/product-collapsible.webp",
    "image_alt": "Custom shaped rigid box concept with a die-cut silhouette, shown as a structure reference for shaped packaging",
    "best_for": [
        "Brand mascots and logo-shaped gift boxes",
        "Seasonal and limited-edition packaging",
        "Bottle and curve-led products that do not suit a rectangle",
        "Promotional sets that need a distinctive shelf presence",
    ],
    "benefits": [
        "The silhouette can echo the product or the brand mark",
        "A shaped lid or window can show the product without opening the box",
        "Works with the same board, wrap and finish system as standard boxes",
        "A shaped insert can hold the product in a non-rectangular cavity",
    ],
    "specs": [
        ("Shape source", "Vector die line or sketch, confirmed as a production drawing"),
        ("Board", "Greyboard with a die-cut outline, thickness confirmed by shape and size"),
        ("Wrap", "Printed or special paper wrap, hand-wrapped on tight curves"),
        ("Insert", "Die-cut paperboard, EVA or foam shaped to the product"),
        ("Tooling", "A dedicated die is required for the outline"),
        ("MOQ", "From 5,000 units per shape and size"),
    ],
    "faq": [
        ("Can any shape be made as a rigid box?", "Not every outline wraps cleanly. Tight inside curves, very narrow necks and sharp points are the usual limits. Send the outline and we will confirm what the die and the wrap can do."),
        ("Does a shaped box need its own die?", "Yes. The outline is die-cut, so a dedicated die is required. The die is a one-time cost and is confirmed in the quotation."),
        ("Can a shaped box still have a magnetic closure?", "Yes, if the shape leaves enough flat area for the magnet and the flap. The magnet position is confirmed on the drawing and the sample."),
        ("Is a shaped box suitable for shipping?", "A shaped box is usually a presentation pack. If it must survive parcel shipping, plan an outer carton and confirm it separately."),
    ],
    "related": ["magnetic-closure-rigid-boxes.html", "rigid-gift-boxes.html", "custom-rigid-box-design.html", "luxury-gift-packaging.html"],
}

# ---------------------------------------------------------------------------
# New industry pages
# ---------------------------------------------------------------------------
CHOCOLATE_BOX = {
    "slug": "chocolate-packaging.html",
    "title": "Chocolate Packaging",
    "eyebrow": "Industry packaging",
    "tagline": "Rigid boxes for chocolate boxes, truffle sets and confectionery gifts, with food-safe inserts and shelf-ready presentation.",
    "intro": "Chocolate packaging has to do two jobs at once: look like a gift and protect a fragile, temperature-sensitive product. Rigid boxes give the structure; the insert, the wrap and the food-contact question decide whether the pack actually works.",
    "buyer_note": "If any part of the box or insert touches the chocolate directly, confirm food-contact compatibility and the barrier requirement with the factory before sampling. A rigid box is often the outer gift pack, with a food-grade inner tray or wrapper inside.",
    "image": "assets/images/product-drawer.webp",
    "image_alt": "Drawer-style rigid chocolate gift box with fitted tray, shown as a confectionery packaging reference",
    "best_for": [
        "Truffle and praline gift boxes",
        "Chocolate bar and tablet gift sets",
        "Confectionery gift packs for retail and corporate gifting",
        "Seasonal and holiday chocolate collections",
    ],
    "benefits": [
        "Drawer and book-style boxes present chocolate like a gift",
        "A fitted tray keeps pieces in place during transit",
        "Foil, emboss and special wrap carry the premium cue",
        "The structure can be reused for seasonal editions",
    ],
    "specs": [
        ("Structures", "Drawer, book-style, magnetic closure, two-piece"),
        ("Insert options", "Food-grade paperboard tray, moulded pulp, PETG or EVA with a food-safe liner"),
        ("Wrap finish", "Printed wrap, foil, emboss, lamination, spot UV"),
        ("Food contact", "Confirm which parts touch the chocolate and the barrier requirement"),
        ("MOQ", "From 5,000 units per size and structure"),
    ],
    "faq": [
        ("Can the box touch chocolate directly?", "Only if the material is confirmed food-contact compatible and the barrier is right for the product. Most projects use a food-grade inner tray or wrapper inside a rigid outer box."),
        ("Which structure is best for a chocolate gift box?", "Drawer and book-style boxes give the most gift-like opening. Two-piece boxes are simpler and stack well for retail shelves."),
        ("Can the insert be moulded to the chocolate shape?", "Yes. A paperboard, pulp or thermoformed tray can be shaped to the chocolate. Confirm the food-contact status of the tray material."),
        ("Do you make chocolate boxes that are recyclable?", "Paper-based trays and wraps can be recyclable. Confirm the full material combination, because foil, magnets and EVA change the recyclability story."),
    ],
    "related": ["drawer-rigid-boxes.html", "book-style-rigid-boxes.html", "inserts.html", "sustainable-packaging.html"],
}

WINE_BOX = {
    "slug": "wine-packaging.html",
    "title": "Wine Packaging",
    "eyebrow": "Industry packaging",
    "tagline": "Rigid wine gift boxes for single bottles, double-bottle sets and cellar collections, with bottle-shaped inserts and premium finishes.",
    "intro": "A wine gift box is a presentation pack, not a shipping carton. The job is to hold the bottle upright or presented at an angle, show the label, and look good enough to give. The structure and the insert are what make that work.",
    "buyer_note": "Send the bottle's maximum diameter and total height, and state the box inside and outside dimensions separately. If the box must survive parcel shipping, plan and test an outer carton separately.",
    "image": "assets/images/article-wine-hinged-velvet-box.webp",
    "image_alt": "Hinged-lid rigid wine gift box with velvet-lined insert holding a single bottle",
    "best_for": [
        "Single-bottle gift boxes with a hinged or book-style lid",
        "Double-bottle and magnum gift sets",
        "Winery cellar-door and club-shipment packs",
        "Corporate and seasonal wine gifting",
    ],
    "benefits": [
        "Bottle-shaped insert holds the bottle and protects the label",
        "Hinged-lid and book-style formats give a ceremonial opening",
        "Magnetic closure can be combined with a book-style structure",
        "Velvet, foil and emboss carry the premium cue",
    ],
    "specs": [
        ("Structures", "Hinged-lid, book-style, two-piece, drawer, collapsible"),
        ("Insert options", "Moulded pulp, paperboard, EVA, velvet-lined tray"),
        ("Bottle sizes", "Single 750 ml, magnum and double-bottle sets"),
        ("Finish options", "Print, foil, emboss, lamination, spot UV"),
        ("MOQ", "From 5,000 units per structure and size"),
    ],
    "faq": [
        ("What bottle dimensions do you need for a wine box quote?", "The maximum diameter and the total height, plus the weight of the full bottle. State the box inside net dimensions and the finished outside dimensions separately."),
        ("Is a wine gift box strong enough for shipping?", "Usually not on its own. Treat the gift box as the presentation pack and plan a tested outer carton separately if the bottle must survive parcel shipping."),
        ("Which insert is best for a wine bottle?", "Moulded pulp and paperboard are common and more recyclable; EVA and velvet add a premium feel. Confirm the fit and the label clearance on a sample."),
        ("Can a collapsible wine box reduce freight?", "Yes. A collapsible rigid box ships flat and assembles at the destination. Confirm who assembles the box and how the insert ships."),
    ],
    "related": ["hinged-lid-rigid-boxes.html", "book-style-rigid-boxes.html", "inserts.html", "collapsible-rigid-boxes.html"],
}

WATCHES_BOX = {
    "slug": "watches-packaging.html",
    "title": "Watch Packaging",
    "eyebrow": "Industry packaging",
    "tagline": "Rigid watch boxes and presentation cases with cushioned inserts, ribbon pulls and a luxury unboxing sequence.",
    "intro": "A watch box is judged at the moment the lid opens. The cushion or insert has to hold the watch without contact marks, and the box has to feel solid in the hand. That combination is why watch packaging leans on rigid boxes with fitted inserts.",
    "buyer_note": "Watch packaging is very insert-led. Share the case diameter, strap length and whether the watch is delivered on a cushion, a pillow or a flat tray. The insert geometry decides the box depth.",
    "image": "assets/images/product-insert-fit.webp",
    "image_alt": "Rigid watch box opened to show a cushioned insert holding a wristwatch",
    "best_for": [
        "Luxury watch presentation boxes",
        "Smartwatch and wearable retail packs",
        "Collector and limited-edition watch sets",
        "Watch service and warranty return boxes",
    ],
    "benefits": [
        "A fitted cushion or pillow keeps the strap in shape",
        "Magnetic and book-style lids give a clean opening",
        "Soft-touch lamination and foil carry the luxury cue",
        "The same structure can hold one watch or a small collection",
    ],
    "specs": [
        ("Structures", "Magnetic closure, book-style, drawer, two-piece"),
        ("Insert options", "Watch cushion, pillow, flat tray, EVA cut-out"),
        ("Lining", "Velvet, microfiber, satin or paper"),
        ("Finish options", "Soft-touch lamination, foil, emboss, spot UV"),
        ("MOQ", "From 5,000 units per size and structure"),
    ],
    "faq": [
        ("Should a watch box use a cushion or a pillow?", "A cushion wraps the strap around the wrist form; a pillow is flatter and cheaper. The choice depends on strap length and how the watch is presented."),
        ("Can the insert lining mark the watch?", "Some linings can mark or scratch polished surfaces. Confirm the lining material and test with the actual watch before production."),
        ("Can a watch box hold more than one watch?", "Yes. Multi-watch boxes use a divided insert with two, three or more cushions. The box depth and insert layout change with the count."),
        ("Is a watch box suitable as a retail shelf pack?", "Yes, if the box is sized to the display space. Confirming the retail shelf and counter dimensions early avoids a re-size later."),
    ],
    "related": ["magnetic-closure-rigid-boxes.html", "book-style-rigid-boxes.html", "inserts.html", "jewelry-packaging.html"],
}

CANDLES_BOX = {
    "slug": "candles-packaging.html",
    "title": "Candle Packaging",
    "eyebrow": "Industry packaging",
    "tagline": "Rigid candle boxes for jar candles, pillar candles and gift sets, with weight-bearing bases and protective inserts.",
    "intro": "A candle is heavy and fragile at the same time: a glass jar needs support at the base and protection at the rim, and the box has to stay square under the weight. Rigid boxes are a good fit because the board structure can be built for the load.",
    "buyer_note": "Tell us the filled weight and the jar diameter and height, not just the empty jar. Candle jars are much heavier than they look, and the board, base and insert have to be planned for the filled weight.",
    "image": "assets/images/product-two-piece.webp",
    "image_alt": "Two-piece rigid candle gift box with a fitted insert holding a glass jar candle",
    "best_for": [
        "Glass jar candles and luxury scented candles",
        "Candle gift sets with two or more jars",
        "Pillar and taper candle presentation packs",
        "Retail and e-commerce candle boxes",
    ],
    "benefits": [
        "Reinforced base and board plan for the filled weight",
        "Fitted ring or tray insert stops the jar moving",
        "A window or lid cut-out can show the candle",
        "Works for single jars and multi-jar gift sets",
    ],
    "specs": [
        ("Structures", "Two-piece, magnetic closure, drawer, round"),
        ("Insert options", "Paperboard ring, EVA ring, moulded pulp tray"),
        ("Weight planning", "Confirm filled weight, base board and stacking requirement"),
        ("Finish options", "Print, foil, emboss, lamination, spot UV"),
        ("MOQ", "From 5,000 units per size and structure"),
    ],
    "faq": [
        ("How heavy can a candle be for a rigid box?", "There is no single number; the board, base and insert are planned for the filled weight. Send the filled weight and we will confirm the build."),
        ("Should the candle box be round or square?", "Round boxes follow the jar and look premium; square boxes stack and ship more efficiently. Many candle brands use a square box with a round ring insert."),
        ("Can the box show the candle without opening?", "Yes, with a die-cut window or a lid cut-out. Confirm the cut-out size and the film or opening on the sample."),
        ("Can a candle gift set hold two jars?", "Yes. A divided insert holds two or more jars. The box depth and insert layout change with the number of jars."),
    ],
    "related": ["round-rigid-boxes.html", "two-piece-rigid-boxes.html", "inserts.html", "luxury-gift-packaging.html"],
}

HATS_BOX = {
    "slug": "hats-packaging.html",
    "title": "Hat Packaging",
    "eyebrow": "Industry packaging",
    "tagline": "Rigid hat boxes and cap boxes that hold their shape, protect the brim and present the hat like a premium product.",
    "intro": "Hats are shape-sensitive: a crushed brim or a dented crown is a return. A hat box has to hold a full, undistorted volume and support the brim. That is why hat packaging is usually a large round or square rigid box with a reinforced wall.",
    "buyer_note": "Send the hat's brim diameter and crown height, and say whether the box is for retail display, shipping or both. Large hat boxes are charged by volume in freight, so confirm the shipping plan early.",
    "image": "assets/images/product-shoulder-neck.webp",
    "image_alt": "Large rigid hat box with a removable lid, shown as a structure reference for hat packaging",
    "best_for": [
        "Wide-brim and fedora hat boxes",
        "Cap and baseball cap retail packs",
        "Luxury and boutique hat presentation",
        "Hat gift sets with ribbon and tissue",
    ],
    "benefits": [
        "A full-volume box protects the crown and brim",
        "Round boxes follow the hat shape and look premium",
        "A reinforced wall resists stacking and handling",
        "Ribbon and tissue add a boutique unboxing",
    ],
    "specs": [
        ("Structures", "Round, shoulder-neck, two-piece, magnetic closure"),
        ("Typical sizes", "From cap boxes to large brim hat boxes, confirmed per product"),
        ("Wall build", "Reinforced greyboard wall for large volumes"),
        ("Insert options", "Paperboard brim support, tissue wrap, foam ring"),
        ("MOQ", "From 5,000 units per size and structure"),
    ],
    "faq": [
        ("Should a hat box be round or square?", "Round follows the hat and looks more boutique; square stacks and ships better. Large brim hats usually suit a round box with a reinforced wall."),
        ("How do you stop the brim being crushed?", "The box has to hold the full brim diameter and support the brim from below. Confirm the insert or tissue wrap on a sample with the actual hat."),
        ("Are large hat boxes expensive to ship?", "Large hat boxes are charged by volume, so freight can outweigh the box cost. Plan nesting or a collapsible structure if freight matters."),
        ("Can a hat box be collapsible?", "A collapsible wall reduces freight volume. Confirm that the assembled wall still holds the hat shape on a sample."),
    ],
    "related": ["round-rigid-boxes.html", "shoulder-neck-rigid-boxes.html", "collapsible-rigid-boxes.html", "inserts.html"],
}

SHOES_BOX = {
    "slug": "shoes-packaging.html",
    "title": "Shoes Packaging",
    "eyebrow": "Industry packaging",
    "tagline": "Rigid shoebox-style presentation boxes for premium sneakers, boots and limited-edition releases.",
    "intro": "A premium shoebox is not a corrugated shipping carton. It is a presentation box that happens to be shoe-shaped: a two-piece lid-and-base structure with a clean lift-off, a branded wall, and often a dust bag or tissue inside.",
    "buyer_note": "Send the shoe size range, the largest shoe's dimensions and whether the box is for retail display or e-commerce shipping. A rigid shoe box is a presentation pack; plan an outer carton separately for parcel shipping.",
    "image": "assets/images/article-shoe-box-two-piece.webp",
    "image_alt": "Two-piece rigid shoebox presentation box with a lift-off lid and branded wall",
    "best_for": [
        "Premium sneaker and limited-edition releases",
        "Boots and luxury leather footwear",
        "Retail display and in-store presentation",
        "DTC unboxing packs",
    ],
    "benefits": [
        "Two-piece lift-off lid gives a clean reveal",
        "Rigid wall holds the shoe shape and resists crushing",
        "Printed wrap carries the brand across the full box",
        "Dust bag, tissue and ribbon can be added inside",
    ],
    "specs": [
        ("Structures", "Two-piece, drawer, magnetic closure"),
        ("Typical sizes", "From kids to large adult shoe boxes, confirmed per shoe"),
        ("Wall build", "Greyboard lid and base, thickness confirmed by size"),
        ("Insert options", "Tissue, paper filler, dust bag (not a structural insert)"),
        ("MOQ", "From 5,000 units per size and structure"),
    ],
    "faq": [
        ("Is a rigid shoe box strong enough to ship in?", "A rigid shoe box is a presentation pack. If it must survive parcel shipping, plan a tested outer carton and confirm it separately."),
        ("Can the box fit a range of shoe sizes?", "One box can cover a size range if the largest shoe fits with clearance. Confirm the largest shoe dimensions before choosing the box size."),
        ("Should a shoe box be two-piece or drawer?", "Two-piece is the classic lift-off shoebox and stacks well. Drawer boxes give a different reveal and work well for limited editions."),
        ("Can the box include a dust bag?", "Yes. A dust bag or tissue is usually added as an accessory rather than a structural insert."),
    ],
    "related": ["two-piece-rigid-boxes.html", "drawer-rigid-boxes.html", "fashion-apparel-packaging.html", "lifestyle"],
}

HAIR_EXTENSIONS_BOX = {
    "slug": "hair-extensions-packaging.html",
    "title": "Hair Extensions Packaging",
    "eyebrow": "Industry packaging",
    "tagline": "Rigid boxes for hair extensions, bundles, wigs and clip-ins, with window options and a premium salon presentation.",
    "intro": "Hair extensions are usually sold online and judged on trust. A rigid box with a clear window or a branded interior makes the product look organised and genuine, and gives the salon a pack that can be displayed.",
    "buyer_note": "Send the bundle or wig dimensions, the pack weight and whether you need a window. If the box ships direct to consumers, plan a mailer or outer carton separately.",
    "image": "assets/images/product-drawer.webp",
    "image_alt": "Rigid drawer box for hair extensions with a clear window and branded insert card",
    "best_for": [
        "Hair bundles and weave packs",
        "Wigs and full-lace units",
        "Clip-in extensions and hair accessories",
        "Salon retail display packs",
    ],
    "benefits": [
        "Window or cut-out lets the customer see the hair",
        "Branded interior card adds a premium cue",
        "Drawer and two-piece formats suit different bundle sizes",
        "The pack can be reused for storage after purchase",
    ],
    "specs": [
        ("Structures", "Drawer, two-piece, magnetic closure"),
        ("Window", "Die-cut window with film, or an open cut-out"),
        ("Insert options", "Paperboard card, tissue, satin lining"),
        ("Finish options", "Print, foil, emboss, lamination"),
        ("MOQ", "From 5,000 units per size and structure"),
    ],
    "faq": [
        ("Can a hair extension box have a window?", "Yes. A die-cut window with a clear film or an open cut-out shows the hair. Confirm the window size and film on the sample."),
        ("What size box is needed for a hair bundle?", "It depends on the bundle length and weight. Send the bundle dimensions and we can confirm the box size and depth."),
        ("Can the box include a branded card?", "Yes. A printed insert card or interior print is a common addition for hair extension packs."),
        ("Is a rigid hair extension box suitable for e-commerce shipping?", "It is a presentation pack. If it ships direct to consumers, plan a mailer or outer carton and confirm it separately."),
    ],
    "related": ["drawer-rigid-boxes.html", "two-piece-rigid-boxes.html", "inserts.html", "fashion-apparel-packaging.html"],
}

# fix the bad related slug inserted above (keep list valid)
SHOES_BOX["related"] = ["two-piece-rigid-boxes.html", "drawer-rigid-boxes.html", "fashion-apparel-packaging.html", "rigid-gift-boxes.html"]
