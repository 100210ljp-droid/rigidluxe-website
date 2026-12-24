# -*- coding: utf-8 -*-
"""Cost & pricing centre (Table 6), shipping centre (D) + CBM calculator, glossary, videos, cases."""

COST_TOPICS = [
    {"id": "cost-overview", "title": "How much do custom rigid boxes cost?", "anchor": "cost-overview",
     "direct": "A custom rigid box is priced from four cost blocks that move independently: the board and wrap, the printing and finishing, the insert, and the tooling. A simple two-piece box and a magnetic book-style box with foam insert and foil can differ several times over at the same size.",
     "body": [
         "The first block is the structure: two-piece, magnetic, drawer or collapsible. A two-piece box is usually the lowest-cost structure; a magnetic closure or drawer box adds board, magnets and assembly time.",
         "The second block is the surface: print colours, foil, emboss, lamination and spot UV. Each finish has its own setup or die cost, so a small order carries the same setup spread over fewer units.",
         "The third block is the insert: a paperboard tray is the lowest cost, while EVA, XPE and flocked inserts add material and die cost.",
         "The fourth block is tooling: cutting and creasing dies, foil and emboss dies, and insert dies are one-time costs that stay with the design for repeat orders.",
     ],
     "note": "Figures on this page are illustrative modelling examples, not a quotation. Real prices are project-specific and confirmed in writing."},
    {"id": "cost-magnetic", "title": "Custom magnetic box cost", "anchor": "cost-magnetic",
     "direct": "A magnetic closure box costs more than a two-piece box of the same size because it carries extra board for the flap, a pair of hidden magnets and more hand assembly. Expect the magnetic structure to sit above the two-piece baseline and below a complex shaped box.",
     "body": [
         "The boards are the same greyboard family, but the flap needs a second board panel and the magnet pockets add labour.",
         "Magnets are a low material cost but a precision assembly cost: the pocket has to be routed cleanly so the magnet does not print through the wrap.",
         "The wrap is usually printed with a logo or foil, which adds the finish block on top.",
         "The sample tells you more than the price list: check flap alignment, magnet hold and wrap tension on a physical sample.",
     ],
     "note": "The difference between two magnetic suppliers is often the hand-assembly quality, not the unit price."},
    {"id": "cost-tiers", "title": "Pricing for 500, 1,000 and 5,000 units", "anchor": "cost-tiers",
     "direct": "Unit cost falls as the quantity rises because tooling and setup spread over more units. The step between 500 and 5,000 is usually the steepest drop; above that the curve flattens.",
     "body": [
         "A 500-unit run carries the full die and setup cost across a small quantity, so the unit price is highest.",
         "A 1,000-unit run spreads the same setup further, and the unit price drops noticeably.",
         "A 5,000-unit run is the usual entry point for our factory, where setup is spread across a production-friendly quantity.",
         "The worked example below shows the mechanics with illustrative numbers only.",
     ],
     "note": "This is a modelling example, not a price list. Real quotes are confirmed per project."},
    {"id": "cost-reduce", "title": "How to reduce luxury packaging costs", "anchor": "cost-reduce",
     "direct": "The biggest savings come from simplifying the structure and the insert, not from cutting the board. A sensible structure, a recyclable paperboard insert and a single print pass often save more than negotiating a few percent on the wrap.",
     "body": [
         "Standardise the size: one box that fits two products is cheaper than two sizes, because each size needs its own die and setup.",
         "Simplify the insert: a folded paperboard tray is far cheaper than a die-cut EVA insert and stays recyclable.",
         "Choose one hero finish: foil or emboss on the logo reads premium; doing both plus spot UV drives setup cost up.",
         "Increase the quantity: move to the next quantity tier where the setup is spread further, if storage allows.",
         "Keep the tooling for repeat orders, so the die cost is only paid once.",
     ],
     "note": "Savings are project-specific; the list is a set of levers to discuss on your brief."},
    {"id": "cost-tooling", "title": "Custom packaging tooling costs", "anchor": "cost-tooling",
     "direct": "Tooling is a one-time cost for each new design: cutting and creasing dies for the structure, foil and emboss dies for the finish, and insert dies for the tray or foam. Once made, the tooling is kept for repeat orders.",
     "body": [
         "Structure die: required for the board panels and the folded box outline. A custom shaped box needs a dedicated outline die.",
         "Foil or emboss die: required for each foil or emboss design.",
         "Insert die: required for a die-cut paperboard tray or a foam insert.",
         "Tooling is quoted line by line with the project, and it should be confirmed whether it is a one-time charge.",
     ],
     "note": "Tooling is contract-specific; the quotation should list each die and whether it is one-time."},
    {"id": "cost-shipping", "title": "Rigid box shipping cost calculator", "anchor": "cost-shipping",
     "direct": "Shipping is charged by chargeable weight — the greater of actual weight and volumetric weight — and volumetric weight is calculated from the carton volume (CBM). Use the CBM calculator to get the carton volume first, then compare carrier rates.",
     "body": [
         "Carton volume in cubic metres = length × width × height × number of cartons ÷ 1,000,000 (for dimensions in cm).",
         "Ocean freight is usually quoted per CBM or per container; air and parcel freight use volumetric weight, where 1 CBM is about 167 kg.",
         "Collapsible rigid boxes cut CBM substantially and are the main lever on freight cost.",
         "Use the CBM calculator on the Shipping Tools page to model your cartons, then add carton count and gross weight from your packing list.",
     ],
     "note": "Freight rates change weekly; the calculator gives volume, not a freight quote."},
]

COST_EXAMPLE = {
    "formula": "Unit price = variable cost per unit + (one-time tooling ÷ order quantity)",
    "example": "Variable cost US$2.00 per unit + one-time tooling US$300, at 1,000 units: 2.00 + (300 ÷ 1,000) = US$2.30 per unit.",
    "tiers": [
        ("500 units", 2.00 + 300 / 500), ("1,000 units", 2.00 + 300 / 1000), ("5,000 units", 2.00 + 300 / 5000),
    ],
}

SHIPPING_TOPICS = [
    ("shipping-process", "International shipping process", "From export carton to destination port or door: booking, export clearance, ocean or air freight, and delivery. Confirm the Incoterm and who handles each step."),
    ("shipping-40hq", "40HQ container loading", "A 40HQ holds about 68 CBM. The number of cartons depends on carton size and stacking. Use the CBM calculator with your carton dimensions to model a container load."),
    ("shipping-collapsible", "Flat-packed vs assembled magnetic boxes", "A collapsible magnetic box ships flat and assembles at the destination. It cuts freight volume substantially but adds an assembly step — confirm who assembles and where."),
    ("shipping-volume", "Reduce transport volume", "Collapsible structures, nesting lids and flatter carton packing are the main ways to cut CBM. Each has a trade-off in assembly or protection."),
    ("shipping-incoterms", "EXW / FOB / DDP quote scope", "EXW: buyer collects at the factory. FOB: seller delivers to the named port. DDP: seller delivers duty paid to the destination. Confirm which cost is included in each quote."),
    ("shipping-cbm", "CBM calculation", "Carton CBM = length × width × height × carton count ÷ 1,000,000 for dimensions in cm. Mixed carton sizes are calculated line by line and summed."),
]

VIDEO_PLAN = [
    ("Factory overview", "60–120 s", "Company, location, main workshop and capability snapshot.", "factory.html"),
    ("Magnetic box production", "30–60 s", "Board cutting, wrapping, magnet assembly and finishing for a magnetic closure box.", "magnetic-closure-rigid-boxes.html"),
    ("Two-piece box production", "30–60 s", "Lid and base forming, wrap and final assembly.", "two-piece-rigid-boxes.html"),
    ("Quality inspection", "30–60 s", "Incoming board check, in-line finish check, final inspection and packing.", "quality-control.html"),
    ("Container loading", "30–60 s", "Carton stacking, palletising and container loading.", "warehouse-shipping.html"),
    ("Automatic V-grooving", "15–30 s", "Greyboard V-grooving for box corners.", "manufacturing-process.html"),
    ("Foil stamping", "15–30 s", "Hot foil stamping on a finished wrap.", "hot-foil-stamping.html"),
    ("Logo debossing", "15–30 s", "Blind or foiled deboss on the lid.", "embossing-debossing.html"),
    ("Insert installation", "15–30 s", "Placing a fitted insert into the box.", "inserts.html"),
    ("Finished goods", "15–30 s", "Batch of finished boxes stacked for packing.", "gallery.html"),
]

CASE_STUDIES = [
    # Only completed, approved-public projects may be listed. Empty = honest placeholder.
]

CASE_PLACEHOLDER = "No public case studies are published yet. Only completed projects with written approval to publish are added here. Original design concepts are kept in the Design Concepts section below and are clearly labelled as concepts, not client work."

DESIGN_CONCEPTS = [
    ("Magnetic closure concept — jewellery", "A book-style magnetic box with a velvet insert, shown as a design concept for discussion.", "private-label"),
    ("Drawer concept — chocolate", "A drawer box with a paperboard tray, shown as a design concept for discussion.", "private-label"),
    ("Round concept — candle", "A round box with a ring insert, shown as a design concept for discussion.", "private-label"),
]

GLOSSARY = [
    ("Rigid box", "A packaging format built around a stiff board structure, wrapped or finished on the surface."),
    ("Greyboard", "The stiff board core of a rigid box, specified in gsm or thickness."),
    ("Wrap paper", "The printed or coloured paper laminated onto the board exterior."),
    ("Magnetic closure", "A hidden magnet that holds a flap closed."),
    ("Two-piece box", "A separate lid and base, also called lid-and-base."),
    ("Drawer box", "A sliding tray inside a sleeve, often with a ribbon pull."),
    ("Book-style box", "A hinged box that opens like a book."),
    ("Collapsible box", "A rigid box that ships flat and assembles at the destination."),
    ("Shoulder-neck box", "A lid with a stepped inner shoulder that reveals a neck when closed."),
    ("Hinged-lid box", "A lid attached to the base by a hinge."),
    ("Insert", "The shaped tray, ring or foam that holds the product."),
    ("EVA", "Ethylene-vinyl acetate foam, die-cut for fitted inserts."),
    ("Foil stamping", "Hot metallic foil pressed into the wrap."),
    ("Emboss / deboss", "Raised or recessed relief pressed into the wrap."),
    ("Spot UV", "Raised glossy varnish printed on selected areas."),
    ("Lamination", "A film applied over the printed wrap (matte, gloss, soft-touch)."),
    ("CBM", "Cubic metre — the unit of carton volume used in freight."),
    ("Chargeable weight", "The greater of actual and volumetric weight used for freight charges."),
    ("MOQ", "Minimum order quantity."),
    ("Incoterm", "Trade term defining who pays and handles each step of shipping (EXW, FOB, DDP)."),
    ("BCT", "Box compression test — a measure of how much stacking load a box can take (confirm whether a paperboard box has been tested)."),
    ("Die line", "The vector drawing that defines where a box is cut and folded."),
    ("AQL", "Acceptable quality limit — a sampling standard for inspection (confirm the agreed standard per project)."),
]

DOWNLOAD_CHECKLIST = [
    ("Rigid box RFQ checklist", "The inputs a factory needs for a usable quotation: size, quantity, structure, finish, insert, destination."),
    ("Bulk order brief template", "A template for SKU list, batch plan, delivery schedule, port or postcode and inspection requirement."),
    ("Sample approval checklist", "What to check on a physical sample before releasing production."),
    ("CBM packing worksheet", "A worksheet to record carton dimensions, count and gross weight for freight."),
]


ALL_FAQS = [
    ("What is a rigid box?", "A rigid box is a packaging format built around a stiff board structure (greyboard) wrapped or finished on the surface. It is stiffer than a folding carton and is chosen for protection and presentation."),
    ("How much does a custom rigid box cost?", "It depends on structure, size, finish, insert and quantity. A two-piece box costs less than a magnetic box; foil, emboss and foam inserts each add cost. The Cost & Pricing page explains the cost drivers and a modelling example."),
    ("What is the MOQ for custom rigid boxes?", "Our MOQ starts from 5,000 units per size and structure. The actual MOQ depends on structure, size, materials, tooling and finish."),
    ("How long does production take?", "Lead time is confirmed per project after the sample is approved. Confirm the production window before committing to a launch or holiday date."),
    ("How thick is the greyboard in a rigid box?", "Greyboard is specified in gsm (800 / 1000 / 1200 / 1500) and measured in mm. Grammage and thickness are different figures; both should be confirmed on the quotation."),
    ("Can a rigid box ship flat?", "Yes, a collapsible rigid box ships flat and assembles at the destination. Collapsible boxes reduce freight volume but need an assembly step."),
    ("What structure is best for perfume packaging?", "Perfume boxes usually use a shoulder-neck, two-piece or magnetic structure with a fitted insert to hold the bottle. The cap and bottle weight drive the insert and board choice."),
    ("EVA or paper foam insert — which is better?", "EVA gives clean die-cut cavities and firmer protection; paperboard trays are lighter, cheaper and recyclable. Most eco-focused brands choose a paperboard tray; heavy or fragile items often use EVA."),
    ("How do I verify a rigid box supplier?", "Ask for the company registration name, address, factory video call or visit, a sample, and certificates that match the company name and scope. Check the certificate holder and expiry date."),
    ("How can I reduce shipping cost for rigid boxes?", "Use collapsible structures, pack flatter cartons, and calculate the CBM before shipping. Use the CBM calculator on the Shipping Tools page to model carton volume."),
    ("What do I need to send for a quotation?", "Product size and weight, box size (inside and outside), structure, finish, insert, quantity, artwork status, destination and any reference image."),
    ("Can I request a sample before ordering?", "Yes. Confirm the sample scope, fee, courier cost and lead time before approving. A sample lets you check structure, finish and fit."),
    ("Do you provide OEM / ODM service?", "Yes. OEM and ODM manufacturing is available: private-label production and custom structure development. Confirm the scope with the brief."),
    ("Can two sizes be combined to reach the MOQ?", "Each size needs its own setup. Two sizes at half the MOQ each do not normally combine to reach the MOQ; confirm with the factory."),
    ("Where are you located?", "RigidLuxe Packaging Co., Ltd. is in Shenzhen, China. The full address and contact details are on the Contact page."),
]
