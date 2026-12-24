# -*- coding: utf-8 -*-
"""Original AIDA copy for the product (structure) pages.

Every sentence here is written from scratch for RigidLuxe. Nothing is copied,
paraphrased line-by-line or structurally lifted from any third-party website.
The `js-*.webp` files are used only as product imagery.

Each entry is keyed by the page slug and fills the same AIDA template:

  Attention  answer_short      - the definition paragraph that answers the query
             at_a_glance      - 4 scannable fact chips
  Interest   covers            - [title, copy] what the structure protects
             finish_rows       - [finish, effect, best-on] table
             comparison        - [structure, how-it-opens, where-it-wins, watch-out]
  Desire     outcomes          - [title, copy] reasons the presentation wins
             spec_notes        - [field, planning note, confirm-on]
             samples           - [image, alt, caption] product gallery
  Action     quote_fields      - what to send for a fast reply
             faq               - 5-6 short answers used for FAQPage JSON-LD
             related_links     - [href, label, note]
             cta_title, cta_copy

Facts are deliberately hedged: MOQ, size ranges, timing and price are stated as
ranges to be confirmed for the specific project, never as a fixed promise.
"""

AIDA = {}

AIDA["magnetic-closure-rigid-boxes.html"] = {
    "answer_short": "A magnetic closure rigid box is a hinged, book-style rigid box with hidden magnets set into the front flap, so the lid closes with a soft snap and opens flat to about 180 degrees.",
    "at_a_glance": ["Hidden magnet closure", "Opens flat to ~180°", "Fits gift, tech and cosmetic sets", "Board thickness chosen around your product"],
    "meta_title": "Magnetic Closure Rigid Boxes | Hidden-Magnet Gift Boxes | RigidLuxe",
    "meta_desc": "Custom magnetic closure rigid boxes with hidden magnets, book-style opening and fitted inserts. MOQ from 5,000 units from RigidLuxe Packaging.",
    "covers": [
        ("Fragile or high-value contents", "The hinged cover stays attached, so there is no separate lid to drop or mislay while the customer lifts the product."),
        ("A wide presentation face", "The inside of the lid and the base are both visible on opening, which doubles the area you can use for brand story, care notes or a printed insert card."),
        ("Stays closed in transit", "Hidden magnets hold the flap against the base wall; the fit is adjusted on the sample so the lid does not pop open inside the outer carton."),
        ("A clean, logo-led front", "Because the closure is internal, the front panel carries no cut-out or tab, which keeps the wrap print and foil to a single uninterrupted surface."),
    ],
    "finish_rows": [
        ("Hot foil (gold, silver, copper, coloured)", "Metallic stamped logo or line", "Logo on the lid face, spine and inside edge"),
        ("Emboss / deboss", "Raised or recessed relief that catches light", "Large brand marks and monograms"),
        ("Matte lamination", "Soft, non-glare surface that resists handling marks", "Everyday retail and e-commerce kits"),
        ("Soft-touch lamination", "Velvet feel that adds perceived value", "Beauty, jewellery and premium gift sets"),
        ("Spot UV", "Gloss pattern only where printed", "Patterns, product silhouettes and small type"),
        ("Texture wrap paper", "Tactile grain instead of a film", "Sustainable and minimalist brand directions"),
    ],
    "comparison": [
        ("Magnetic closure", "Hinged flap lifts forward, cover opens flat", "Gift packs, tech accessories, unboxing-led brands", "Slightly higher unit cost than a plain two-piece"),
        ("Two-piece lid & base", "Lid lifts straight off", "Stackable retail and warehouse storage", "Lid is separate and can be lost on shelf"),
        ("Book-style hinge", "Cover opens from the spine like a book", "Printed story panels and catalogue-style sets", "Spine adds a visible joint on the left edge"),
        ("Drawer", "Tray slides out of a sleeve", "Kits and accessories shown in sequence", "Less flat opening than a hinged cover"),
    ],
    "outcomes": [
        ("The unboxing starts before the lid opens", "A magnetic box is held and turned over before it is opened. The weight, the matte or soft-touch wrap and the first clean edge set the expectation of the product inside."),
        ("Room for a printed inside lid", "The inside-lid panel is a free canvas: a short story, a QR code to care instructions, a serial number or a thank-you note can be printed without adding a separate leaflet."),
        ("Brand colours stay consistent across sizes", "The same wrap and foil direction can be reused for a small and a large box, so a product family looks like one range on the shelf."),
        ("Rework is cheap when it is caught early", "Because the wrap and the magnet position are separate steps, a colour or logo change on the wrap does not change the structure — a new print run can go onto the same die-cut boards."),
    ],
    "spec_notes": [
        ("Structure", "Hinged cover with a front flap; magnet position to be confirmed", "Sample: flap gap and magnet seat"),
        ("Board", "Greyboard or chipboard; thickness is set by the product weight and box size", "Shore / calliper of board and wrap"),
        ("Wrap", "Printed paper, specialty or textured paper; confirm crease behaviour", "Fold proof at the hinge"),
        ("Insert", "Paperboard tray, EVA or foam cut to the product outline", "Fit test with the real product"),
        ("Finish", "Foil, emboss or deboss, lamination and spot UV to be quoted", "Proof before the print run"),
        ("MOQ", "From 5,000 units per size; actual MOQ depends on size, structure and finish", "Quotation for your configuration"),
    ],
    "samples": [
        ("assets/images/ref/js-1-4.webp", "Magnetic closure rigid gift box with printed wrap, front flap and the cover opened slightly to show the magnet closure", "Hinged cover with hidden magnet in the front flap"),
        ("assets/images/ref/js-3-6.webp", "Magnetic rigid box in a contrasting colour with a fitted insert and a branded logo area on the lid", "Contrast wrap with a logo panel on the lid"),
        ("assets/images/ref/js-6-3.webp", "Open magnetic book-style box showing the inside lid print and a fitted paperboard insert", "Inside-lid print area and insert"),
        ("assets/images/ref/js-pvc-window-gift-box.webp", "Magnetic box with a clear PVC window in the lid showing the product through the cover", "Optional clear window in the lid"),
        ("assets/images/product-magnetic-closure.webp", "Ivy and champagne-coloured magnetic closure box shown closed on a neutral studio background", "Closed front view: clean, tab-free face"),
        ("assets/images/product-insert-fit.webp", "Magnetic box opened to show the fitted insert and the product cavity", "Insert fit checked before production"),
    ],
    "quote_fields": [
        "Product dimensions and weight",
        "Box internal or external size (mm)",
        "Quantity per size",
        "Artwork status (final file or a sketch)",
        "Insert need: none, tray or foam",
        "Destination city and country",
    ],
    "faq": [
        ("What is a magnetic closure rigid box?", "It is a rigid box with a hinged cover and a front flap that closes with magnets hidden inside the board, so the lid holds itself shut without a ribbon or a separate band."),
        ("Will a magnetic box stay closed in shipping?", "Yes, when the magnet pull is matched to the board thickness and the box sits correctly in its outer carton. The closing force is checked on the sample before the production run."),
        ("How many magnets go into one magnetic box?", "Usually two small disc magnets in the flap opposite two in the base wall. The size and pull force depend on the box size and the weight of the lid; the final count is fixed at sampling."),
        ("Is a magnetic box more expensive than a two-piece box?", "Usually a little higher, because of the additional magnet, the flap assembly and the extra hand-wrapping. The difference depends on the box size, board grade and quantity and is confirmed in the quotation."),
        ("Can the magnets be replaced with a different closure?", "Yes. The same box body can be made with a plain two-piece lid, a ribbon tie or an elastic band. Share a reference image and we will show the closest match."),
        ("Which products suit a magnetic closure box?", "Gift sets, small electronics and accessories, cosmetics and skincare kits, candles, jewellery and other items where the unboxing is part of the purchase."),
        ("What is the MOQ for magnetic closure boxes?", "From 5,000 units per size. Smaller runs are sometimes possible when the box reuses an existing die and wrap, so ask before you rule the size out."),
    ],
    "related_links": [
        ("two-piece-rigid-boxes.html", "Two-piece rigid boxes", "The simpler, stackable alternative"),
        ("book-style-rigid-boxes.html", "Book-style rigid boxes", "When the spine should be the design feature"),
        ("inserts.html", "Inserts & fit planning", "Paperboard, EVA and foam trays"),
        ("rigid-box-cost-pricing.html", "Rigid box cost & pricing", "What moves the unit price"),
        ("jewelry-packaging.html", "Jewelry packaging", "Industry examples and inserts"),
    ],
    "cta_title": "Have a magnetic box measurement ready?",
    "cta_copy": "Send the product size, the box size you have in mind and the quantity. We will reply with the closest structure, an insert suggestion and the inputs still needed for a quotation.",
}

AIDA["two-piece-rigid-boxes.html"] = {
    "answer_short": "A two-piece rigid box is a separate lid and base: the lid drops over a neck on the base, so it reads as one solid block on the shelf and comes apart for stacking, filling and wrapping.",
    "at_a_glance": ["Separate lid and base", "Stacks in a warehouse or on shelf", "Simplest rigid structure to sample", "Wide choice of lid fillets and rims"],
    "meta_title": "Two-Piece Rigid Boxes | Separate Lid & Base Gift Boxes | RigidLuxe",
    "meta_desc": "Custom two-piece rigid boxes with a separate lid and base, neck fit and printed wrap. Stackable gift and retail rigid boxes, MOQ from 5,000 units.",
    "covers": [
        ("Padding and protection for boxed products", "The base wall wraps the product on four sides and the neck adds a second layer where the lid meets the base, which is where most knocks land."),
        ("Stacking without crushing", "A lid with a proper neck transfers weight onto the base walls rather than the lid top, so finished boxes can be stacked in a warehouse or on a shelf."),
        ("Filling by hand or by line", "The lid lifts off completely, so the product can be loaded from the top with no flap in the way and the lid put back in one movement."),
        ("A lid that can be changed later", "Lid artwork can be re-run on the same base if the wrap changes, which keeps a seasonal or limited edition cost down."),
    ],
    "finish_rows": [
        ("Print wrap (CMYK or spot)", "Full-colour artwork around the lid and base", "Product imagery, patterns and large type"),
        ("Hot foil", "Metallic logo or line work", "Luxury marks and thin borders"),
        ("Emboss / deboss", "Tactile relief on the lid top", "Monograms and large logos"),
        ("Matte or gloss lamination", "Protects the print from handling and scuffs", "Everyday retail and export cartons"),
        ("Varnish or spot UV", "Selective gloss over a matte ground", "Product cut-outs and small type"),
        ("Textured or coloured wrap", "Paper grain replaces the print or the film", "Minimal, sustainable and premium looks"),
    ],
    "comparison": [
        ("Two-piece lid & base", "Lid lifts straight off", "Retail shelf, stacking and simple gifting", "Lid is separate — check it stays seated"),
        ("Magnetic closure", "Hinged flap and cover", "Unboxing-led gift packs", "Higher cost per unit than two-piece"),
        ("Shoulder-neck", "Lid sits on a stepped neck for a visible reveal line", "Premium perfume and bottle sets", "Neck adds material and tolerance care"),
        ("Book-style", "Cover opens from the spine", "Story panels and catalogue-style kits", "Spine joint is visible on one edge"),
    ],
    "outcomes": [
        ("The most familiar gift gesture", "A lid that lifts off needs no explanation. Customers of every age understand it at once, which is why it suits retail and corporate gifting."),
        ("A clean, uninterrupted lid top", "With no hinge or flap, the full lid face is available for a logo, a pattern or a single large image."),
        ("Low risk to sample and repeat", "Two-piece is the most straightforward rigid structure to make, so the sample usually needs fewer revisions and repeat orders follow the same drawings."),
        ("Easy to upgrade later", "Ribbon, a wax seal, a sleeve or a printed band can be added without changing the box itself."),
    ],
    "spec_notes": [
        ("Structure", "Separate lid and base with a neck; neck height and clearance to confirm", "Sample: lid drop and fit"),
        ("Board", "Rigid board chosen by product weight and box size", "Board grade and wall thickness"),
        ("Wrap", "Printed or specialty wrap paper; check grain and crease direction", "Fold proof at the corners"),
        ("Insert", "Folding paperboard tray, EVA, foam or a custom cut tray", "Fit test with the real product"),
        ("Finish", "Foil, emboss or deboss, lamination and spot UV to be quoted", "Proof before the print run"),
        ("MOQ", "From 5,000 units per size; actual MOQ depends on size, structure and finish", "Quotation for your configuration"),
    ],
    "samples": [
        ("assets/images/ref/js-lid-and-base-box.webp", "Two-piece rigid box with a separate lid sitting on a necked base, shown closed", "Closed: a single solid block on the shelf"),
        ("assets/images/ref/js-lid-and-bottom-box-with-candle.webp", "Two-piece lid and base box opened to show a candle jar held in a fitted insert", "Insert holding a jar in the base"),
        ("assets/images/ref/js-5-1.webp", "Two-piece rigid gift box with a printed wrap and a ribbon detail", "Printed wrap with an optional ribbon"),
        ("assets/images/product-two-piece.webp", "Navy two-piece rigid box with a separate lid lying beside the base", "Lid removed: the base neck is visible"),
        ("assets/images/product-shoulder-neck.webp", "Shoulder-neck box shown for comparison next to a plain two-piece box", "Compare with the stepped shoulder-neck format"),
        ("assets/images/ref/js-3-1.webp", "Two-piece rigid box with a fitted tray and product presented opened", "Opened: top-loading base and lid"),
    ],
    "quote_fields": [
        "Product dimensions and weight",
        "Box internal or external size (mm)",
        "Quantity per size",
        "Lid artwork or a reference image",
        "Insert need: tray, foam or none",
        "Destination city and country",
    ],
    "faq": [
        ("What is a two-piece rigid box?", "It is a rigid box made of two parts: a base with a raised neck and a separate lid that fits over it. The lid protects the box and carries the main artwork."),
        ("What is the difference between a two-piece and a shoulder-neck box?", "Both have a lid and a base. A shoulder-neck box steps the wall in where the lid sits, creating a visible line; a plain two-piece box uses a simpler neck with no step."),
        ("How do I measure a two-piece box?", "Measure the product first, then add clearance for the insert and board thickness. Send the product size and we will confirm the internal and external box dimensions on the drawing."),
        ("Can a two-piece box have a ribbon or a bow?", "Yes. A ribbon can run under the lid, around the base or through a die-cut slot. The attachment point is confirmed on the sample."),
        ("What is the minimum order quantity?", "From 5,000 units per size. The exact MOQ depends on the box size, board grade, finish and whether a new die is needed."),
        ("Is a two-piece box stackable?", "Yes, when the neck is sized to carry the lid top. We confirm the stack load on the sample for the height you intend to store or display."),
    ],
    "related_links": [
        ("magnetic-closure-rigid-boxes.html", "Magnetic closure rigid boxes", "When the lid should stay attached"),
        ("shoulder-neck-rigid-boxes.html", "Shoulder-neck rigid boxes", "The stepped-lid premium variant"),
        ("inserts.html", "Inserts & fit planning", "Trays, foam and EVA options"),
        ("board-paper-thickness.html", "Board & paper thickness guide", "How board grade is chosen"),
        ("chocolate-packaging.html", "Chocolate packaging", "A typical two-piece application"),
    ],
    "cta_title": "Send the product size and we will size the box.",
    "cta_copy": "Tell us what goes in the box, how many you need and where it ships. We will confirm the lid fit, insert direction and the next step to a sample.",
}

AIDA["drawer-rigid-boxes.html"] = {
    "answer_short": "A drawer rigid box is a rigid outer sleeve with a sliding inner tray, usually fitted with a ribbon pull, so the product is revealed in one smooth outward movement.",
    "at_a_glance": ["Outer sleeve + sliding tray", "Ribbon pull or thumb notch", "Sequenced reveal for kits and accessories", "Sleeve artwork wraps all four sides"],
    "meta_title": "Drawer Rigid Boxes | Sliding Tray & Ribbon Pull Gift Boxes | RigidLuxe",
    "meta_desc": "Custom drawer rigid boxes with sliding tray, ribbon pull and fitted inserts. Sleeve-and-tray gift packaging with MOQ from 5,000 units from RigidLuxe.",
    "covers": [
        ("Kits with several parts", "The tray can be divided with paperboard or foam so small items, tools, accessories or samples stay in their own place until the customer lifts the tray out."),
        ("A slow, deliberate reveal", "The tray slides out gradually instead of the contents being exposed at once, which gives the customer time to read each item."),
        ("Protection in transit", "The sleeve encloses the tray on all four sides and the top, so the product cannot fall out even if the box is held at an angle."),
        ("A large sleeve print area", "The sleeve is one continuous printed panel, which suits full-bleed artwork, patterns and brand imagery across the whole box."),
    ],
    "finish_rows": [
        ("Print wrap (CMYK or spot)", "Full-bleed artwork around the sleeve", "Patterns, illustrations and large type"),
        ("Hot foil", "Metallic logo or line work", "Luxury marks on the sleeve face"),
        ("Emboss / deboss", "Tactile relief on the sleeve top", "Monograms and large logos"),
        ("Matte or gloss lamination", "Scuff resistance where the tray slides", "Repeated opening and handling"),
        ("Ribbon pull", "Satin ribbon tab to start the slide", "Sleeve colour or brand accent"),
        ("Texture wrap paper", "Paper grain instead of a film", "Minimal and sustainable looks"),
    ],
    "comparison": [
        ("Drawer", "Tray slides out of the sleeve", "Kits, accessories and sequenced reveals", "Tray travel depends on friction fit"),
        ("Magnetic closure", "Hinged flap and cover", "Gift sets with an inside-lid panel", "Flat opening rather than a slide"),
        ("Two-piece", "Lid lifts straight off", "Stackable retail and warehouse storage", "No side reveal while opening"),
        ("Book-style", "Cover opens from the spine", "Printed story panels and catalogue sets", "Spine joint visible on one edge"),
    ],
    "outcomes": [
        ("Products are presented in the order you choose", "Because the tray slides out towards the customer, the first item they see is the one at the open end — a natural story order for a kit."),
        ("Sleeve and tray can carry different artwork", "The outer sleeve can stay clean and brand-led while the tray holds care notes or a message, an easy way to add a second layer without a separate card."),
        ("A premium feel with a simple friction fit", "Much of the perceived quality comes from the slide: too loose feels cheap and too tight feels stuck. The fit is set on the sample with the ribbon pull."),
        ("Works with a divider or foam tray", "A die-cut paperboard divider or an EVA foam tray turns the box into a presentation for sets of small, irregular or fragile items."),
    ],
    "spec_notes": [
        ("Structure", "Outer sleeve with a sliding inner tray and a ribbon pull", "Sample: slide effort and travel"),
        ("Board", "Rigid board for sleeve and tray; wall thickness set by product weight", "Board grade and slide clearance"),
        ("Wrap", "Printed or specialty paper; friction between sleeve and tray to confirm", "Slide test with finished wrap"),
        ("Insert", "Paperboard divider, foam, EVA or a custom cut tray", "Fit test with each item in the kit"),
        ("Finish", "Foil, emboss or deboss, lamination and spot UV to be quoted", "Proof before the print run"),
        ("MOQ", "From 5,000 units per size; actual MOQ depends on size, structure and finish", "Quotation for your configuration"),
    ],
    "samples": [
        ("assets/images/ref/js-drawer-box-with-perfume.webp", "Drawer rigid box with a perfume bottle in the sliding tray, shown partly pulled out", "Tray pulled out to show the bottle"),
        ("assets/images/ref/js-drawer-box-with-jewelry.webp", "Drawer style jewellery box with a velvet-look insert in the sliding tray", "Fitted insert for small items"),
        ("assets/images/ref/js-drawer-gift-box-with-coffee.webp", "Drawer gift box holding a coffee set in the sliding tray with a ribbon pull", "Ribbon pull and divided tray"),
        ("assets/images/ref/js-sliding-box-with-underwear.webp", "Sliding drawer box for a folded garment, sleeve partly open", "Soft goods loaded into a deep tray"),
        ("assets/images/product-drawer.webp", "Black drawer rigid box with a ribbon pull and velvet insert on a neutral background", "Closed: sleeve with the ribbon pull"),
        ("assets/images/ref/js-drawer-gift-box-with-wine.webp", "Long drawer gift box with a wine bottle in a fitted insert", "Long tray for a bottle"),
    ],
    "quote_fields": [
        "Product or kit items and their sizes",
        "Box outer or inner size (mm)",
        "Quantity per size",
        "Sleeve artwork or a reference image",
        "Insert need: divider, foam or none",
        "Destination city and country",
    ],
    "faq": [
        ("What is a drawer rigid box?", "It is a rigid sleeve with an inner tray that slides out like a drawer. A ribbon pull or a thumb notch is often added so the slide starts easily."),
        ("What is the difference between a drawer box and a slipcase?", "A drawer box has a rigid sleeve and a separate tray that slides inside it. A slipcase is usually a thinner sleeve open at both ends; the drawer box is the more premium, rigid version."),
        ("Will the tray slide out on its own during shipping?", "The tray fit is set so it holds by friction until the ribbon is pulled. For long-distance shipping we can add a paper band or a small tab, checked on the sample."),
        ("Can the tray have several compartments?", "Yes. A die-cut paperboard divider or an EVA foam tray can split the tray into two, three or more sections shaped to the contents."),
        ("Is a ribbon pull necessary?", "No. A thumb notch, a finger cut-out or a hidden tab can start the slide instead. The ribbon adds cost and a colour accent, so it is a design choice."),
        ("What is the MOQ for drawer boxes?", "From 5,000 units per size. The exact MOQ depends on the size, the number of inserts and the finish."),
    ],
    "related_links": [
        ("magnetic-closure-rigid-boxes.html", "Magnetic closure rigid boxes", "For a flat-opening gift format"),
        ("inserts.html", "Inserts & fit planning", "Dividers, foam and EVA trays"),
        ("ribbon-accessories.html", "Ribbon & accessories", "Pull colours, widths and bows"),
        ("cosmetic-packaging.html", "Cosmetic packaging", "Drawer sets for beauty kits"),
        ("rigid-box-cost-pricing.html", "Rigid box cost & pricing", "How the tray and sleeve add up"),
    ],
    "cta_title": "Have a kit or a set to present?",
    "cta_copy": "List the items and their sizes, the quantity and the destination. We will suggest a tray layout and confirm whether a drawer box is the right structure.",
}

AIDA["book-style-rigid-boxes.html"] = {
    "answer_short": "A book-style rigid box opens on a hinged spine like a hardback book, with a cover panel that can carry your brand while the inside reads like a printed spread.",
    "at_a_glance": ["Hinged spine like a hardback", "Cover panel doubles as a print canvas", "Inside spread for story or artwork", "Opens flat for a display-style reveal"],
    "meta_title": "Book-Style Rigid Boxes | Hinged Cover Presentation Boxes | RigidLuxe",
    "meta_desc": "Custom book-style rigid boxes with a hinged spine, printed cover panel and flat opening. Premium presentation packaging with MOQ from 5,000 units.",
    "covers": [
        ("A printed narrative", "The inside of the cover and the inside of the base form one spread, so the brand story, certificates or care notes can be printed directly on the box."),
        ("Protection when closed", "The hinged cover folds over the tray like a jacket, giving the top and the spine a double layer of board."),
        ("Repeated opening", "The hinge is intended to be opened again and again, so a book-style box stays usable as a keepsake rather than being thrown away."),
        ("A shelf presence that reads as a book", "On a slim shelf or in a gift set, the spine gives the box a recognisable form that stands up or lies flat."),
    ],
    "finish_rows": [
        ("Print wrap (CMYK or spot)", "Full-colour cover, spine and inside spread", "Artwork-led brands and story panels"),
        ("Hot foil", "Metallic title on the cover or spine", "Luxury marks and book-like titles"),
        ("Emboss / deboss", "Tactile relief on the cover panel", "Monograms and large logos"),
        ("Matte lamination", "Soft surface that resists handling marks", "Retail and e-commerce kits"),
        ("Inside printing", "Print on the inside cover and tray", "Care notes, story and instructions"),
        ("Texture wrap paper", "Paper grain instead of a film", "Minimal and sustainable directions"),
    ],
    "comparison": [
        ("Book-style", "Cover opens from the spine like a book", "Story panels and catalogue-style sets", "Spine joint is visible on one edge"),
        ("Magnetic closure", "Hinged flap lifts forward and opens flat", "Gift packs and unboxing-led brands", "Flap adds a second closure step"),
        ("Two-piece", "Lid lifts straight off", "Stackable retail and warehouse storage", "No spine and no inside spread"),
        ("Drawer", "Tray slides out of a sleeve", "Kits and accessories in sequence", "Tray travel depends on friction fit"),
    ],
    "outcomes": [
        ("The customer is invited to read before they reach the product", "A book-style box opens like a book: the cover, the spine and the inside spread all carry meaning, which makes it a natural fit for brands with a story or a heritage."),
        ("One box, three print surfaces", "Cover, spine and inside spread can each be designed separately. A single box can therefore carry a logo, a book-style title and an instruction panel."),
        ("A keepsake that is not thrown away", "Because it opens like a book and lies flat, the box tends to be kept on a desk or a shelf — free brand presence after the sale."),
        ("Good for the unboxing video", "The flat, page-like opening frames well on camera and shows the product in one continuous movement."),
    ],
    "spec_notes": [
        ("Structure", "Hinged cover with a spine panel and a base tray", "Sample: hinge action and cover alignment"),
        ("Board", "Rigid board for the cover and the tray; hinge spacing to confirm", "Board grade and spine width"),
        ("Wrap", "Book wrap or specialty paper; check fold and hinge behaviour", "Hinge fold proof"),
        ("Insert", "Fitted tray, paperboard divider, EVA or foam", "Fit test with the real product"),
        ("Finish", "Foil, emboss or deboss, lamination, spot UV and inside print to be quoted", "Proof before the print run"),
        ("MOQ", "From 5,000 units per size; actual MOQ depends on size, structure and finish", "Quotation for your configuration"),
    ],
    "samples": [
        ("assets/images/ref/js-1-4.webp", "Book-style rigid gift box with a hinged cover shown partly open and the inside spread visible", "Hinged cover opening on the spine"),
        ("assets/images/ref/js-3-6.webp", "Book-style rigid box with a printed cover panel and a fitted tray inside", "Cover panel and inside tray"),
        ("assets/images/ref/js-6-3.webp", "Book-style box laid open to show the full inside spread", "The inside spread as a printed panel"),
        ("assets/images/ref/js-magnetic-box-with-skincare.webp", "Book-style magnetic box holding a skincare set in a fitted insert", "Skincare set in a book-style box"),
        ("assets/images/product-book-style.webp", "Ivy book-style rigid box opened slightly to show the spine and cover", "Closed: hardback silhouette with a spine"),
        ("assets/images/product-magnetic-closure.webp", "Magnetic closure variation of the book-style format shown closed", "Variant: added magnetic closure"),
    ],
    "quote_fields": [
        "Product dimensions and weight",
        "Box size (mm) and how it opens",
        "Quantity per size",
        "Cover, spine and inside artwork status",
        "Insert need: tray, foam or none",
        "Destination city and country",
    ],
    "faq": [
        ("What is a book-style rigid box?", "A rigid box whose cover is attached along one edge and opens like a book. The cover, the spine and the inside of the base and lid are all available for printing."),
        ("How is a book-style box different from a magnetic box?", "The two look alike. A book-style box opens on a spine hinge, while a magnetic box usually adds a front flap held by magnets. Many designs combine both."),
        ("Can I print the inside of the cover?", "Yes. Inside printing is a standard option and is part of the sample, so you can check the colour and the registration before the production run."),
        ("Will the hinge wear out over time?", "The hinge is designed for repeated opening. Its strength depends on the spine board and the wrap; it is checked on the sample and can be reinforced for heavy covers."),
        ("What is the MOQ for book-style boxes?", "From 5,000 units per size. The exact MOQ depends on the size, the number of print surfaces and the finish."),
        ("Can a book-style box hold a bottle?", "Yes, with a fitted tray or a bottle-shaped cavity in the base. The hinge and the tray are checked together to make sure the bottle does not tilt."),
    ],
    "related_links": [
        ("magnetic-closure-rigid-boxes.html", "Magnetic closure rigid boxes", "Add a front flap to the book cover"),
        ("two-piece-rigid-boxes.html", "Two-piece rigid boxes", "The simpler stackable structure"),
        ("inserts.html", "Inserts & fit planning", "Tray and foam options"),
        ("luxury-gift-packaging.html", "Luxury gift packaging", "Finished boxes for premium gifting"),
        ("wine-packaging.html", "Wine packaging", "Book-style bottle presentation"),
    ],
    "cta_title": "Want to see the cover and the inside spread before you commit?",
    "cta_copy": "Send the product details, the box size and the quantity. We will reply with the spine width, the board recommendation and the next sampling step.",
}

AIDA["collapsible-rigid-boxes.html"] = {
    "answer_short": "A collapsible rigid box is a rigid box that ships flat and folds or assembles into shape, so the board is rigid but the freight volume is a fraction of an assembled box.",
    "at_a_glance": ["Ships flat, assembles in seconds", "Cuts freight volume on large orders", "Same rigid look when assembled", "Suitable for repeat programs"],
    "meta_title": "Collapsible Rigid Boxes | Flat-Pack Rigid Boxes for Export | RigidLuxe",
    "meta_desc": "Custom collapsible rigid boxes that ship flat and fold into a rigid box. Reduce freight volume and estimate CBM with the on-site calculator. MOQ from 5,000 units.",
    "covers": [
        ("Freight cost on large orders", "A flat-packed box takes a fraction of the space of an assembled one, so more units fit on a pallet and a container — the saving often outweighs the slightly higher unit cost."),
        ("Warehouse space", "Flat packs store on a shelf rather than on a pallet, which matters when you hold stock for a long or repeat program."),
        ("Rigid feel once built", "The assembled box is made from the same rigid board and wrapped panels as a standard box, so it still feels like a rigid box on the shelf."),
        ("A choice of folding styles", "The box can fold flat in different ways — a self-erecting tray, a magnetic flat-pack or a two-piece that collapses — depending on whether the buyer or the end user assembles it."),
    ],
    "finish_rows": [
        ("Print wrap (CMYK or spot)", "Full-colour artwork on the flat panels", "Patterns, illustrations and large type"),
        ("Hot foil", "Metallic logo or line work", "Luxury marks on the lid face"),
        ("Emboss / deboss", "Tactile relief on the top panel", "Monograms and large logos"),
        ("Matte or gloss lamination", "Protects the printed panels from scuffing", "Export and e-commerce handling"),
        ("Fold-line finishing", "Crease scores that allow the board to fold cleanly", "Every fold on the flat pack"),
        ("Texture wrap paper", "Paper grain instead of a film", "Minimal and sustainable looks"),
    ],
    "comparison": [
        ("Collapsible", "Ships flat; folds into shape", "Large orders, export and repeat programs", "Buyer assembles or the factory pre-builds"),
        ("Two-piece", "Lid lifts straight off", "Stackable retail and warehouse storage", "Ships assembled, so freight volume is full"),
        ("Magnetic closure", "Hinged flap and cover", "Unboxing-led gift packs", "Ships assembled in most cases"),
        ("Drawer", "Tray slides out of a sleeve", "Kits and accessories in sequence", "Ships assembled in most cases"),
    ],
    "outcomes": [
        ("Freight becomes a design decision", "Once a box ships flat, carton count, pallet height and container load all drop. Use the CBM calculator on this site to model the difference before you order."),
        ("Same look on the shelf", "When assembled, the flat pack looks like any other rigid box — same wrap, same print, same lid fit — so the saving is invisible to the customer."),
        ("Easier stock holding for repeat buyers", "Distributors and retail chains can hold months of flat packs in the space of a few weeks of assembled boxes."),
        ("A faster production cycle for large runs", "Flat packing cuts down the volume to wrap, carton and load, which keeps the production and packing steps simple for large orders."),
    ],
    "spec_notes": [
        ("Structure", "Folding rigid board with pre-creased corners and panels", "Sample: fold sequence and assembly feel"),
        ("Board", "Rigid board; fold-line and corner design to confirm", "Board grade and crease depth"),
        ("Wrap", "Printed or specialty paper; check crease and fold performance", "Fold proof along every score line"),
        ("Insert", "Folding tray, paperboard divider, EVA or foam", "Fit test in the assembled box"),
        ("Finish", "Foil, emboss or deboss, lamination and spot UV to be quoted", "Proof before the print run"),
        ("MOQ", "From 5,000 units per size; actual MOQ depends on size, structure and finish", "Quotation for your configuration"),
    ],
    "samples": [
        ("assets/images/ref/js-foldable-gift-box.webp", "Collapsible rigid gift box shown flat next to the same box assembled", "Flat pack and assembled form"),
        ("assets/images/ref/js-foldable-lid-and-base-box.webp", "Collapsible lid and base rigid box with the folded sides visible", "Lid and base both fold flat"),
        ("assets/images/ref/js-folding-box-with-handle.webp", "Folding rigid box with a carry handle shown assembled", "Optional carry handle"),
        ("assets/images/ref/js-folding-magnetic-box.webp", "Flat-pack magnetic rigid box assembled with the front flap closed", "Flat-pack with magnetic closure"),
        ("assets/images/product-collapsible.webp", "Black collapsible rigid box shown flat and assembled side by side", "How much space flat packing saves"),
        ("assets/images/ref/js-holographic-folding-box.webp", "Folding rigid box with a holographic finish shown assembled", "Holographic wrap on a folding box"),
    ],
    "quote_fields": [
        "Product dimensions and weight",
        "Box size (mm) and how you want it to fold",
        "Quantity per size",
        "Whether the buyer or the end user assembles",
        "Artwork status",
        "Destination city and country",
    ],
    "faq": [
        ("What is a collapsible rigid box?", "It is a rigid box that is delivered flat and then folded or assembled into shape. The board is rigid; the structure is designed with pre-creased fold lines so it can close flat for shipping."),
        ("How much space does flat packing save?", "It depends on the box depth and how it folds. Your carton count and CBM can be modelled with the calculator on the shipping tools page — enter the flat-pack size and the order quantity."),
        ("Who assembles the collapsible box?", "It can be the factory before shipping, your warehouse, or the end customer if the design is self-erecting. We confirm the assembly method for your exact box on the sample."),
        ("Is a collapsible box weaker than a fixed rigid box?", "Not necessarily. The assembled wall is the same board and wrap; the fold lines are engineered and checked on the sample, but very heavy products may still need a fixed structure."),
        ("Can a collapsible box be magnetic?", "Yes. Magnetic flat-pack boxes are common; the magnets are set in the flap and the wall, and the fold lines are positioned around them."),
        ("What is the MOQ for collapsible boxes?", "From 5,000 units per size. Because collapsible boxes are mostly used for larger orders, the MOQ is more often set by the freight economics than by the factory."),
    ],
    "related_links": [
        ("packaging-shipping-tools.html", "Shipping tools & CBM calculator", "Model the flat-pack volume saving"),
        ("shipping-delivery.html", "Shipping & delivery", "Container loading and Incoterms"),
        ("two-piece-rigid-boxes.html", "Two-piece rigid boxes", "The fixed alternative to compare"),
        ("rigid-box-cost-pricing.html", "Rigid box cost & pricing", "Unit cost versus freight cost"),
        ("bulk-orders.html", "Wholesale & bulk orders", "Programs for distributors and importers"),
    ],
    "cta_title": "Want to see the freight saving for your order?",
    "cta_copy": "Send the box size, the quantity and the destination. We will model the flat-pack volume and confirm whether collapsible is the right structure for your product.",
}

AIDA["shoulder-neck-rigid-boxes.html"] = {
    "answer_short": "A shoulder-neck rigid box sits the lid on a stepped-in neck of the base, leaving a narrow, even reveal line where the two parts meet — the classic premium presentation for perfume, spirits and gift sets.",
    "at_a_glance": ["Stepped neck creates a reveal line", "Lid locates itself when closed", "Premium look for perfume and bottles", "Thicker double wall at the gap"],
    "meta_title": "Shoulder-Neck Rigid Boxes | Stepped Lid Reveal Gift Boxes | RigidLuxe",
    "meta_desc": "Custom shoulder-neck rigid boxes with a stepped lid reveal, precision fit and foil or emboss finishes. Premium gift packaging, MOQ from 5,000 units.",
    "covers": [
        ("A high-value look without a magnet", "The stepped gap between the lid and the base signals quality on its own — the lid seems to float on the base, and no other closure is needed."),
        ("A lid that always sits true", "The neck locates the lid in position, so it does not slide off-centre on the shelf or in the hand."),
        ("Extra strength at the join", "The neck is a second layer of board inside the base wall, which reinforces the part of the box most likely to take a knock."),
        ("A clean side profile for display", "Because the front has no flap or tab, the reveal line runs continuously around all four sides, which looks deliberate from any angle."),
    ],
    "finish_rows": [
        ("Print wrap (CMYK or spot)", "Full-colour artwork on the lid and base", "Product imagery and brand patterns"),
        ("Hot foil", "Metallic logo or line work", "Luxury marks on the lid face"),
        ("Emboss / deboss", "Tactile relief on the lid top", "Monograms and large logos"),
        ("Matte lamination", "Soft surface that resists handling marks", "Retail and e-commerce kits"),
        ("Spot UV", "Gloss pattern only where printed", "Patterns and small type"),
        ("Contrast wrap", "Different paper on the neck to highlight the reveal", "A coloured line at the gap"),
    ],
    "comparison": [
        ("Shoulder-neck", "Lid sits on a stepped neck", "Perfume, spirits and premium gift sets", "Neck adds material and tolerance care"),
        ("Two-piece", "Lid lifts straight off", "Stackable retail and warehouse storage", "No reveal line; simpler neck"),
        ("Magnetic closure", "Hinged flap and cover", "Unboxing-led gift packs", "Flap adds a second closure step"),
        ("Book-style", "Cover opens from the spine", "Story panels and catalogue-style sets", "Spine joint is visible on one edge"),
    ],
    "outcomes": [
        ("The reveal is the design", "A shoulder-neck box is chosen for what it hides: the seam between lid and base. That one line, even all round, is what makes the box read as premium."),
        ("Contrast paper on the neck", "A different coloured wrap on the neck turns the reveal into a deliberate accent line in your brand colour."),
        ("Lift the lid for the product moment", "The lid lifts clear, so the product is shown without any flap or ribbon in the way — ideal for a bottle or a presentation piece."),
        ("Works with a fitted bottle tray", "A shoulder-neck box is usually paired with a tray that holds the bottle or jar upright, so the product stays centred under the lid."),
    ],
    "spec_notes": [
        ("Structure", "Base with an inset neck and a drop-over lid", "Sample: neck height and lid clearance"),
        ("Board", "Rigid board for the base and the neck; wall thickness to confirm", "Board grade and neck depth"),
        ("Wrap", "Printed or specialty paper; check wrap on the step and corners", "Step wrap proof"),
        ("Insert", "Bottle-fit tray, paperboard, EVA or foam", "Fit test with the bottle or jar"),
        ("Finish", "Foil, emboss or deboss, lamination and spot UV to be quoted", "Proof before the print run"),
        ("MOQ", "From 5,000 units per size; actual MOQ depends on size, structure and finish", "Quotation for your configuration"),
    ],
    "samples": [
        ("assets/images/ref/js-suprise-gift-box-with-wine.webp", "Shoulder-neck gift box holding a wine bottle, lid lifted to show the stepped reveal", "Lid lifted to show the stepped neck"),
        ("assets/images/ref/js-custom-gift-box-with-2-bottles-for-wine.webp", "Shoulder-neck rigid box with a two-bottle insert and printed wrap", "Two-bottle tray inside the base"),
        ("assets/images/ref/js-flip-top-box-for-skincare.webp", "Shoulder-neck box for a skincare bottle with a coloured wrap on the neck", "Contrast wrap on the neck line"),
        ("assets/images/ref/js-flip-top-box.webp", "Premium shoulder-neck box shown closed with a foil logo on the lid", "Closed: the reveal line runs all round"),
        ("assets/images/product-shoulder-neck.webp", "Shoulder-neck rigid box with a champagne-coloured lid and a clean reveal line", "The even reveal line around the lid"),
        ("assets/images/ref/js-lid-and-bottom-box-with-candle.webp", "Shoulder-neck box for a candle jar with a fitted insert", "Candle jar in a fitted tray"),
    ],
    "quote_fields": [
        "Product dimensions and weight",
        "Box size (mm) and lid height",
        "Quantity per size",
        "Artwork status and foil or emboss detail",
        "Insert need: bottle tray, foam or none",
        "Destination city and country",
    ],
    "faq": [
        ("What is a shoulder-neck box?", "It is a rigid box in which the lid sits on a stepped neck of the base, so a narrow, even gap is left between the lid edge and the base wall. The step is called the shoulder."),
        ("Why choose a shoulder-neck over a two-piece box?", "For the look. The reveal line and the double wall at the gap read as premium and the lid self-locates. A two-piece box is simpler and usually cheaper."),
        ("How tall should the shoulder be?", "The neck is usually 10 to 25 mm high, enough to hold the lid securely. The exact depth depends on the box size and the lid weight and is confirmed on the drawing."),
        ("Can the shoulder be a different colour?", "Yes. A contrasting wrap on the neck is a common way to make the reveal line stand out as a brand accent."),
        ("What is the MOQ for shoulder-neck boxes?", "From 5,000 units per size. The exact MOQ depends on the size, the neck depth and the finish."),
        ("Do shoulder-neck boxes need an insert?", "No, but they are usually fitted with a tray that holds the bottle or jar upright. Without an insert the product can move inside the base."),
    ],
    "related_links": [
        ("two-piece-rigid-boxes.html", "Two-piece rigid boxes", "The simpler lid and base format"),
        ("perfume-packaging.html", "Perfume packaging", "Bottle trays and premium finishes"),
        ("wine-packaging.html", "Wine packaging", "Shoulder-neck and book-style bottle boxes"),
        ("inserts.html", "Inserts & fit planning", "Bottle trays, EVA and foam"),
        ("magnetic-closure-rigid-boxes.html", "Magnetic closure rigid boxes", "When the lid should stay attached"),
    ],
    "cta_title": "Sending a bottle or a premium set for a quote?",
    "cta_copy": "Share the product size, the lid height and the quantity. We will confirm the neck depth, the tray direction and the next sampling step.",
}

AIDA["hinged-lid-rigid-boxes.html"] = {
    "answer_short": "A hinged-lid rigid box has a cover attached along one edge of the base, so it never comes off and the box can be opened and closed repeatedly with one hand.",
    "at_a_glance": ["Cover stays attached", "Opens and closes with one hand", "Suits repeated presentation", "Simple, easy-to-sample structure"],
    "meta_title": "Hinged-Lid Rigid Boxes | Attached Cover Presentation Boxes | RigidLuxe",
    "meta_desc": "Custom hinged-lid rigid boxes with a connected cover, printed wrap and fitted inserts. Easy-open rigid packaging with MOQ from 5,000 units from RigidLuxe.",
    "covers": [
        ("Products shown, checked and put back", "Because the lid cannot be lost, a hinged-lid box suits items that are taken out and stored again — gift sets, display samples and home collections."),
        ("Faster opening at the point of sale", "One movement lifts the lid; there is no separate piece to put down on a counter or table."),
        ("A connected lid in the hand", "The lid stays attached while the customer looks inside, which prevents the common two-piece problem of a lid sliding off onto the floor."),
        ("A lower-cost route to the book-style look", "A plain hinged lid gives the book-style silhouette without the extra board and wrapping of a full spine panel."),
    ],
    "finish_rows": [
        ("Print wrap (CMYK or spot)", "Full-colour artwork on the lid and base", "Product imagery and brand patterns"),
        ("Hot foil", "Metallic logo or line work", "Luxury marks on the lid face"),
        ("Emboss / deboss", "Tactile relief on the lid top", "Monograms and large logos"),
        ("Matte lamination", "Soft surface that resists handling marks", "Retail and e-commerce kits"),
        ("Inside print", "Print on the inside lid or tray", "Care notes and brand story"),
        ("Texture wrap paper", "Paper grain instead of a film", "Minimal and sustainable looks"),
    ],
    "comparison": [
        ("Hinged-lid", "Cover attached along one edge", "Repeated opening and display sets", "Hinge is a fixed, simple construction"),
        ("Book-style", "Cover opens from the spine like a book", "Story panels and catalogue-style sets", "Spine joint adds board and wrap"),
        ("Magnetic closure", "Hinged flap lifts forward and opens flat", "Gift packs and unboxing-led brands", "Magnets add cost and assembly"),
        ("Two-piece", "Lid lifts straight off", "Stackable retail and warehouse storage", "Lid is separate and can be mislaid"),
    ],
    "outcomes": [
        ("The lid stays where it belongs", "A hinged lid removes the most common retail annoyance — a lid that comes off and gets lost — and keeps the brand in one piece."),
        ("A rounded, friendly opening", "The lid swings back on a hinge, which feels more like a personal box than a packaging carton and encourages the box to be kept."),
        ("Cheaper than a magnetic or book-style box", "With fewer parts and less hand wrapping than a magnetic closure, the hinged lid is often the lowest-cost route to a reusable rigid box."),
        ("Works with a soft insert", "A moulded pulp, paperboard or foam tray sits in the base while the hinged lid closes over it, holding the product in place."),
    ],
    "spec_notes": [
        ("Structure", "Base tray with a cover attached along one edge", "Sample: hinge action and lid alignment"),
        ("Board", "Rigid board for the base and the lid; hinge construction to confirm", "Board grade and hinge style"),
        ("Wrap", "Printed or specialty paper; check hinge fold and cover weight", "Hinge fold proof"),
        ("Insert", "Paperboard, EVA, foam or a fitted tray", "Fit test with the real product"),
        ("Finish", "Foil, emboss or deboss, lamination and spot UV to be quoted", "Proof before the print run"),
        ("MOQ", "From 5,000 units per size; actual MOQ depends on size, structure and finish", "Quotation for your configuration"),
    ],
    "samples": [
        ("assets/images/ref/js-custom-flip-top-box-2.webp", "Hinged-lid rigid box opened to show the attached cover and the base tray", "The cover stays attached at the hinge"),
        ("assets/images/ref/js-custom-gift-box-with-insert.webp", "Hinged-lid gift box with a fitted insert holding the product", "Insert fitted in the base"),
        ("assets/images/ref/js-flip-top-box.webp", "Hinged-lid rigid box closed with a printed logo on the lid", "Closed: clean lid face with the logo"),
        ("assets/images/ref/js-gift-box-for-beauty.webp", "Hinged-lid beauty gift box with a wrap finish and a printed insert card", "Beauty set with a printed card"),
        ("assets/images/product-hinged-lid.webp", "Hinged-lid rigid box with a connected cover and a secure closure", "Closed: the hinge runs along the back edge"),
        ("assets/images/product-book-style.webp", "Book-style rigid box shown for comparison with the hinged-lid format", "Compare with the book-style spine"),
    ],
    "quote_fields": [
        "Product dimensions and weight",
        "Box size (mm) and lid depth",
        "Quantity per size",
        "Artwork status",
        "Insert need: tray, foam or none",
        "Destination city and country",
    ],
    "faq": [
        ("What is a hinged-lid rigid box?", "A rigid box with a base tray and a lid attached along one edge, so the lid opens and closes like a small case without being removed."),
        ("How is a hinged-lid box different from a book-style box?", "Both attach the lid along one edge. A book-style box adds a full spine panel and is designed for a book-like inside spread; a plain hinged lid has a simpler hinge and is usually cheaper."),
        ("Can a hinged-lid box be opened many times?", "Yes. The hinge is built for repeated opening and closing, which is what makes it suitable for display sets and boxes that are kept."),
        ("Does a hinged-lid box need a magnet?", "No. The lid closes by gravity or friction; a magnet can be added at the front for a stronger hold, which moves it towards a magnetic closure design."),
        ("What is the MOQ for hinged-lid boxes?", "From 5,000 units per size. The exact MOQ depends on the size, board grade and finish."),
    ],
    "related_links": [
        ("book-style-rigid-boxes.html", "Book-style rigid boxes", "The spine-panel variant"),
        ("magnetic-closure-rigid-boxes.html", "Magnetic closure rigid boxes", "When the lid should snap shut"),
        ("two-piece-rigid-boxes.html", "Two-piece rigid boxes", "The separate-lid alternative"),
        ("inserts.html", "Inserts & fit planning", "Tray and foam options"),
        ("cosmetic-packaging.html", "Cosmetic packaging", "Beauty and skincare sets"),
    ],
    "cta_title": "Want a lid that stays on the box?",
    "cta_copy": "Send the product size, the quantity and where it ships. We will confirm the hinge direction, the insert and the next step to a sample.",
}

# ---------------------------------------------------------------------------
# 2026-12 additions: the three newer structures rendered by _new_pages.py
# ---------------------------------------------------------------------------
AIDA["round-rigid-boxes.html"] = {
    "answer_short": "A round rigid box is a cylindrical rigid box with a rolled wall, a lift-off lid and a circular base, built for candles, tumblers, hats and round gift sets.",
    "at_a_glance": ["Rolled cylindrical wall", "Lift-off lid or telescoping lid", "Ring insert holds the product upright", "Print wraps the full circumference"],
    "meta_title": "Round Rigid Boxes | Cylindrical Candle & Hat Boxes | RigidLuxe",
    "meta_desc": "Custom round rigid boxes with rolled wall, lift-off lid and ring inserts for candles, hats and gift sets. Cylindrical rigid packaging, MOQ from 5,000 units.",
    "covers": [
        ("Round products without corner gaps", "A jar, tumbler or candle sits centred in a round cavity, so there is no empty space at the corners and the product does not slide."),
        ("A continuous print canvas", "The wrap runs the full circumference, so a logo can sit once on the front or repeat around the wall like a pattern."),
        ("A classic gift silhouette", "The cylinder reads as a hat box or a gift drum — a format that looks deliberate on a shelf and in a photograph."),
        ("Lift-off lid with a clean reveal", "The lid lifts straight up, leaving a full-circle opening for the product."),
    ],
    "finish_rows": [
        ("Print wrap (CMYK or spot)", "Full-colour artwork around the circumference", "Patterns, illustrations and repeating logos"),
        ("Hot foil", "Metallic logo on the lid top or wall", "Luxury marks and thin bands"),
        ("Emboss / deboss", "Tactile relief on the lid top", "Monograms and large logos"),
        ("Matte or gloss lamination", "Protects the print from scuffs", "Retail and export handling"),
        ("Spot UV", "Gloss pattern only where printed", "Fine detail on the lid"),
        ("Texture wrap paper", "Paper grain instead of a film", "Minimal and sustainable looks"),
    ],
    "comparison": [
        ("Round", "Lift-off lid over a rolled wall", "Candles, hats, tumblers and round gift sets", "Rolled wall costs more than folded corners"),
        ("Two-piece", "Lid lifts straight off", "Stackable retail and warehouse storage", "Square corners leave gaps around round products"),
        ("Shoulder-neck", "Lid sits on a stepped neck", "Perfume and bottle sets", "Rectangular only"),
        ("Drawer", "Tray slides out of a sleeve", "Kits and accessories in sequence", "Rectangular only"),
    ],
    "outcomes": [
        ("The product looks custom-packed, not boxed", "A candle in a round box has no wasted corner space; the box looks made for it rather than adapted to it."),
        ("A display piece after the sale", "Round boxes are kept as storage for the item, so the brand stays in the room."),
        ("A lid that doubles as a lid surface", "The flat circular lid is a natural place for a foil logo or a single embossed mark."),
        ("Works as a gift set", "A round box can hold a jar plus a card or a small accessory in a ring insert, which suits seasonal sets."),
    ],
    "spec_notes": [
        ("Structure", "Rolled cylindrical wall with a lift-off or telescoping lid", "Sample: lid fit and wall roundness"),
        ("Board", "Rigid board rolled to the diameter; thickness set by size and weight", "Board grade and wall build"),
        ("Wrap", "Printed or specialty paper; check wrap around the curve", "Curve wrap proof"),
        ("Insert", "Paperboard ring, EVA ring, moulded pulp or velvet-lined tray", "Fit test with the real jar or product"),
        ("Finish", "Foil, emboss or deboss, lamination and spot UV to be quoted", "Proof before the print run"),
        ("MOQ", "From 5,000 units per size; actual MOQ depends on diameter, structure and finish", "Quotation for your configuration"),
    ],
    "samples": [
        ("assets/images/ref/js-drawer-gift-box-with-coffee.webp", "Round rigid gift box holding a coffee set with a printed wrap around the wall", "Round wall with a full-wrap print"),
        ("assets/images/ref/js-lid-and-bottom-box-with-candle.webp", "Round candle box with a lift-off lid and a ring insert holding the jar", "Ring insert holding a candle jar"),
        ("assets/images/ref/js-gift-box-for-beauty.webp", "Round beauty gift box with a fitted insert and a foil logo on the lid", "Foil mark on the circular lid"),
        ("assets/images/ref/js-custom-gift-box-with-pvc-window.webp", "Round gift box with a clear window in the lid showing the product", "Optional clear window in the lid"),
        ("assets/images/product-magnetic-closure.webp", "Round rigid box reference shown closed with a clean lid reveal", "Closed: the lid meets the wall evenly"),
        ("assets/images/ref/js-custom-gift-box-with-insert.webp", "Round box opened to show the insert cavity and the product fit", "Opened: insert cavity and product fit"),
    ],
    "quote_fields": [
        "Product diameter and height",
        "Box internal diameter and height (mm)",
        "Quantity per size",
        "Lid style: lift-off or telescoping",
        "Insert need: ring, tray or none",
        "Destination city and country",
    ],
    "faq": [
        ("What is a round rigid box?", "A cylindrical rigid box with a rolled wall, a circular base and a lid that lifts off. It is used for candles, tumblers, hats and round gift sets."),
        ("Is a round rigid box more expensive than a rectangular one?", "Usually yes at the same overall size, because the wall is rolled and the lid and base need a consistent round fit. The gap narrows at larger volumes."),
        ("Can a round box have a magnetic closure?", "A round box is normally a lift-off or telescoping lid. A round hinged or magnetic format is possible but needs its own structural design and sample."),
        ("What insert holds a candle inside a round box?", "A paperboard or EVA ring at the jar diameter is usual. The ring stops sideways movement and the base board carries the weight."),
        ("What is the MOQ for round boxes?", "From 5,000 units per diameter. The exact MOQ depends on the size, wall build and finish."),
    ],
    "related_links": [
        ("candles-packaging.html", "Candles packaging", "Jar and pillar candle boxes"),
        ("hats-packaging.html", "Hats packaging", "Hat and cap boxes"),
        ("two-piece-rigid-boxes.html", "Two-piece rigid boxes", "The rectangular alternative"),
        ("inserts.html", "Inserts & fit planning", "Ring and tray inserts"),
        ("shoulder-neck-rigid-boxes.html", "Shoulder-neck rigid boxes", "Stepped lid for bottles"),
    ],
    "cta_title": "Measuring a round product?",
    "cta_copy": "Send the diameter, the height and the quantity. We will confirm the wall build, the lid fit and the ring insert for your product.",
}

AIDA["rigid-gift-boxes.html"] = {
    "answer_short": "A rigid gift box is a presentation-first rigid box built on the same board, wrap and insert system as any rigid box — the gift brief decides the structure, the wrap and the ribbon.",
    "at_a_glance": ["Any core structure, gift-led", "Ribbon, foil and emboss combined", "Fitted insert for gift sets", "Reusable wrap across seasons"],
    "meta_title": "Rigid Gift Boxes | Custom Presentation & Corporate Gift Boxes | RigidLuxe",
    "meta_desc": "Custom rigid gift boxes for corporate gifts, seasonal sets and premium retail. Magnetic, drawer, two-piece and book-style formats, MOQ from 5,000 units.",
    "covers": [
        ("The gift moment", "A rigid gift box is looked at before it is opened. Board weight, wrap and closure all decide whether the gift feels considered."),
        ("Sets and multiple items", "A fitted insert turns loose items into a set — a bottle plus a card, a candle plus matches, a small collection of samples."),
        ("A brand surface on every side", "Lid, base, inside lid and even the ribbon can carry a logo or a message, so the gift stays branded after it is unpacked."),
        ("Seasonal reuse", "The structure and the die can be reused across seasons by changing the printed wrap, which keeps the cost of a new edition down."),
    ],
    "finish_rows": [
        ("Print wrap (CMYK or spot)", "Full-colour artwork on the gift box", "Seasonal and brand-led designs"),
        ("Hot foil", "Metallic logo or greeting", "Luxury gift and corporate sets"),
        ("Emboss / deboss", "Tactile relief on the lid", "Monograms and large logos"),
        ("Soft-touch lamination", "Velvet feel that lifts perceived value", "Beauty and jewellery gifts"),
        ("Ribbon and bow", "Pull or decorative ribbon in a brand colour", "Drawer and two-piece gift boxes"),
        ("Contrast wrap", "Different paper on the lid and base", "Two-tone gift designs"),
    ],
    "comparison": [
        ("Rigid gift box", "Depends on the chosen structure", "Corporate, seasonal and retail gifting", "Structure must suit the product, not the word gift"),
        ("Folding carton", "Tucks or glues shut", "Low-cost retail and e-commerce", "Less rigid feel and lower perceived value"),
        ("Magnetic closure", "Hinged flap and cover", "Unboxing-led gift packs", "Higher unit cost than two-piece"),
        ("Drawer", "Tray slides out of a sleeve", "Gift sets shown in sequence", "Tray travel depends on friction fit"),
    ],
    "outcomes": [
        ("The gift reads as premium before it is opened", "A rigid gift box has weight and a clean edge that a folding carton cannot match; the recipient feels the difference in the hand."),
        ("One box, many gift occasions", "The same structure can carry a corporate gift, a wedding favour or a seasonal set — the wrap and the insert change, the box does not."),
        ("A branded keepsake", "Because the box is rigid and reusable, it stays in the home or on a desk, which extends the brand beyond the gift itself."),
        ("A clear brief for the factory", "Gift projects go faster when the structure, wrap, ribbon and insert are decided together — the sample then checks all four at once."),
    ],
    "spec_notes": [
        ("Structure", "Two-piece, magnetic closure, drawer, book-style or hinged-lid", "Sample: opening feel and lid fit"),
        ("Board", "Rigid board chosen by gift weight and box size", "Board grade and wall thickness"),
        ("Wrap", "Printed, specialty or textured paper; seasonal designs", "Wrap proof and colour match"),
        ("Insert", "Fitted tray, paperboard, EVA or foam", "Fit test with every item in the gift"),
        ("Add-ons", "Ribbon pull, satin bow, elastic band, magnet, custom insert", "Attachment point on the sample"),
        ("MOQ", "From 5,000 units per size and structure", "Quotation for your configuration"),
    ],
    "samples": [
        ("assets/images/ref/js-3-1.webp", "Rigid gift box with a fitted insert presenting a gift set", "Gift set with a fitted insert"),
        ("assets/images/ref/js-3-2.webp", "Rigid gift box in a printed wrap with a ribbon detail", "Printed wrap with a ribbon detail"),
        ("assets/images/ref/js-1-1.webp", "Rigid gift box with a magnetic closure and a foil logo on the lid", "Magnetic gift box with a foil logo"),
        ("assets/images/ref/js-4-8.webp", "Rigid gift box shown open with the inside lid printed", "Inside-lid print for a gift message"),
        ("assets/images/product-book-style.webp", "Book-style rigid gift box with a printed cover panel and ribbon", "Book-style gift format"),
        ("assets/images/ref/js-custom-gift-box-with-insert.webp", "Rigid gift box opened to show the insert cavity and product", "Opened: insert cavity and product"),
    ],
    "quote_fields": [
        "Gift contents and their sizes",
        "Box size (mm) and preferred structure",
        "Quantity per size",
        "Wrap, ribbon and finish direction",
        "Insert need: tray, foam or none",
        "Destination city and country",
    ],
    "faq": [
        ("Which structure is best for a gift box?", "It depends on the gift. Two-piece is the simplest and most stackable; magnetic and drawer boxes give a more ceremonial opening. Send the product and the intended unboxing moment and we can compare two structures."),
        ("Can I add a ribbon and a bow to a rigid gift box?", "Yes. Ribbon pulls, satin bows and elastic bands can be added to drawer and two-piece boxes. Confirm the ribbon colour, width and attachment point on the sample."),
        ("Can the same gift box be reused for a different season?", "The structure can, by changing the printed wrap. The die and the insert may stay the same if the size and product do not change."),
        ("What is the minimum order for a gift box?", "From 5,000 units per size and structure. Seasonal gift boxes with a new wrap still need a new print run, so plan the quantity before the season."),
    ],
    "related_links": [
        ("luxury-gift-packaging.html", "Luxury gift packaging", "Premium finishes for gift boxes"),
        ("corporate-gift-packaging.html", "Corporate gift packaging", "Client and employee gifts"),
        ("magnetic-closure-rigid-boxes.html", "Magnetic closure rigid boxes", "A ceremonial gift format"),
        ("drawer-rigid-boxes.html", "Drawer rigid boxes", "A sequenced gift reveal"),
        ("inserts.html", "Inserts & fit planning", "Trays that turn items into a set"),
    ],
    "cta_title": "Planning a gift set for a launch or a season?",
    "cta_copy": "Send the contents, the quantity and the date you need the boxes by. We will confirm the structure, the insert and the sample plan.",
}

AIDA["custom-shaped-boxes.html"] = {
    "answer_short": "A custom shaped rigid box is a die-cut rigid box whose outline goes beyond the rectangle — a shaped lid, a silhouette or a cut-out profile that follows the product or the brand.",
    "at_a_glance": ["Die-cut silhouette", "Shape echoes product or logo", "Shaped lid, window or insert", "Dedicated die per outline"],
    "meta_title": "Custom Shaped Rigid Boxes | Die-Cut Silhouette Packaging | RigidLuxe",
    "meta_desc": "Custom shaped rigid boxes with die-cut outlines, shaped lids and silhouette inserts. Design-led packaging with a dedicated die, MOQ from 5,000 units.",
    "covers": [
        ("A silhouette that sells on the shelf", "A shaped box breaks the rectangle of a shelf or a product photo, so it is spotted before the label is read."),
        ("A shape that explains the product", "A bottle-shaped or curve-led box tells the customer what is inside without a printed picture."),
        ("A window that shows the product", "A shaped cut-out or window in the lid reveals part of the product, adding value without opening the box."),
        ("An insert in the same shape", "A die-cut paperboard or foam insert holds the product in a non-rectangular cavity, so the shape is more than decoration."),
    ],
    "finish_rows": [
        ("Print wrap (CMYK or spot)", "Full-colour artwork on the shaped panels", "Brand graphics and illustrations"),
        ("Hot foil", "Metallic logo on the lid or silhouette edge", "Luxury marks on the shape"),
        ("Emboss / deboss", "Tactile relief on a flat area", "Monograms and large logos"),
        ("Matte or gloss lamination", "Protects the print on handled edges", "Retail and gift handling"),
        ("Window film", "Clear PVC or PET film across a cut-out", "Product-visible windows"),
        ("Texture wrap paper", "Paper grain instead of a film", "Minimal and sustainable looks"),
    ],
    "comparison": [
        ("Custom shaped", "Die-cut outline, usually lift-off lid", "Seasonal, promotional and logo-led packs", "Inside curves and sharp points limit the shape"),
        ("Two-piece", "Lid lifts straight off", "Stackable retail and warehouse storage", "Rectangular only"),
        ("Magnetic closure", "Hinged flap and cover", "Unboxing-led gift packs", "Rectangular only in most cases"),
        ("Book-style", "Cover opens from the spine", "Story panels and catalogue-style sets", "Rectangular, spine-led"),
    ],
    "outcomes": [
        ("The packaging becomes the campaign", "A shaped box is photographed and shared more than a rectangular one, which is why limited editions and seasonal launches use it."),
        ("A shape that fits the product", "Bottle silhouettes, round shoulders and logo cut-outs remove dead space and make the product the centre of the box."),
        ("A shape that can still be built on the same board", "Shaped boxes use the same greyboard, wrap and finish system as standard boxes, so quality does not change with the shape."),
        ("A one-time die, a repeatable box", "The die is a one-time cost. Once it exists, repeat orders and new wrap editions re-use it."),
    ],
    "spec_notes": [
        ("Shape source", "Vector die line or sketch, confirmed as a production drawing", "Drawing approval before the die"),
        ("Board", "Greyboard die-cut to the outline; thickness set by shape and size", "Board grade for the tightest curve"),
        ("Wrap", "Printed or specialty paper; hand-wrapped on curves", "Curve wrap proof"),
        ("Insert", "Die-cut paperboard, EVA or foam shaped to the product", "Fit test with the real product"),
        ("Tooling", "A dedicated die is required for the outline", "Quotation: one-time die cost"),
        ("MOQ", "From 5,000 units per shape and size", "Quotation for your configuration"),
    ],
    "samples": [
        ("assets/images/ref/js-3-1.webp", "Custom shaped rigid box with a die-cut outline and a printed wrap", "Die-cut outline with a printed wrap"),
        ("assets/images/ref/js-3-2.webp", "Shaped rigid box with a window cut-out showing the product", "Window cut-out in the lid"),
        ("assets/images/ref/js-1-1.webp", "Shaped rigid gift box with a foil logo on the lid", "Foil logo on a shaped lid"),
        ("assets/images/ref/js-4-8.webp", "Custom shaped box opened to show the die-cut insert cavity", "Die-cut insert cavity"),
        ("assets/images/product-collapsible.webp", "Custom shaped rigid box reference with a die-cut silhouette", "Shaped silhouette as a design feature"),
        ("assets/images/ref/js-custom-gift-box-with-insert.webp", "Shaped box with a fitted insert and the product presented", "Product presented in a shaped insert"),
    ],
    "quote_fields": [
        "Product dimensions and weight",
        "Sketch, vector or reference of the outline",
        "Box size (mm)",
        "Quantity per shape",
        "Insert need and window need",
        "Destination city and country",
    ],
    "faq": [
        ("Can any shape be made as a rigid box?", "Not every outline wraps cleanly. Tight inside curves, very narrow necks and sharp points are the usual limits. Send the outline and we will confirm what the die and the wrap can do."),
        ("Does a shaped box need its own die?", "Yes. The outline is die-cut, so a dedicated die is required. The die is a one-time cost and is confirmed in the quotation."),
        ("Can a shaped box still have a magnetic closure?", "Yes, if the shape leaves enough flat area for the magnet and the flap. The magnet position is confirmed on the drawing and the sample."),
        ("Is a shaped box suitable for shipping?", "A shaped box is usually a presentation pack. If it must survive parcel shipping, plan an outer carton and confirm it separately."),
        ("What is the MOQ for shaped boxes?", "From 5,000 units per shape and size. The exact MOQ depends on the outline, the insert and the finish."),
    ],
    "related_links": [
        ("magnetic-closure-rigid-boxes.html", "Magnetic closure rigid boxes", "Add a magnet to the shaped lid"),
        ("rigid-gift-boxes.html", "Rigid gift boxes", "Presentation formats for gifting"),
        ("custom-rigid-box-design.html", "Structural design", "Turn a sketch into a die line"),
        ("luxury-gift-packaging.html", "Luxury gift packaging", "Finishes for premium shapes"),
        ("inserts.html", "Inserts & fit planning", "Die-cut inserts for shaped cavities"),
    ],
    "cta_title": "Have a shape in mind?",
    "cta_copy": "Send a sketch, a vector file or a reference photo with the product size. We will confirm whether the outline can be die-cut and wrapped, and what the die involves.",
}

# Hero images for the three newer structures (the original data re-used generic images).
AIDA["round-rigid-boxes.html"]["hero_image"] = "assets/images/ref/js-lid-and-bottom-box-with-candle.webp"
AIDA["round-rigid-boxes.html"]["hero_alt"] = "Round rigid box with a rolled wall and a candle jar in a ring insert"
AIDA["round-rigid-boxes.html"]["hero_caption"] = "Round rigid box reference. Final diameter, lid fit and insert are confirmed on a physical sample."
AIDA["rigid-gift-boxes.html"]["hero_image"] = "assets/images/ref/js-3-1.webp"
AIDA["rigid-gift-boxes.html"]["hero_alt"] = "Rigid gift box with a fitted insert presenting a gift set"
AIDA["rigid-gift-boxes.html"]["hero_caption"] = "Rigid gift box reference. Final structure, wrap and insert are confirmed on a physical sample."
AIDA["custom-shaped-boxes.html"]["hero_image"] = "assets/images/ref/js-3-2.webp"
AIDA["custom-shaped-boxes.html"]["hero_alt"] = "Custom shaped rigid box with a die-cut outline and a printed wrap"
AIDA["custom-shaped-boxes.html"]["hero_caption"] = "Shaped rigid box reference. Final outline, die and wrap are confirmed on a drawing and sample."
