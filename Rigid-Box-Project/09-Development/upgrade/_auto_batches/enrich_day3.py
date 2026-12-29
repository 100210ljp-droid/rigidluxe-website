#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
from pathlib import Path

batch = json.loads(Path('batch-2026-12-29.json').read_text(encoding='utf-8'))

meta_desc = {
    "174": "Spot UV artwork must be a separate vector layer with safe margins. Learn how to set up files, proof on wrap paper and avoid registration failures.",
    "192": "Perfume bottle capacity does not determine box size. Measure the cap, shoulder and base, then build the insert clearance from the actual bottle.",
    "118": "Three rigid box quotes can hide different specs. Normalize board, wrap, insert, tooling and freight terms before comparing totals."
}

summary = {
    "174": "How to prepare spot UV artwork for a rigid gift box so the gloss layer aligns with the printed art and small details do not fill in.",
    "192": "A measuring guide that turns perfume bottle dimensions into a fitted rigid box size with insert clearance and sample checks.",
    "118": "A line-item method for comparing rigid box manufacturer quotes on the same quantity, materials, insert and Incoterm."
}

# Article 174: spot uv artwork
sections_174 = [
    {
        "h2": "Why spot UV needs its own artwork layer",
        "paras": [
            "Spot UV is a clear, glossy coating that is printed on top of the paper. It is not a color; it is a varnish that catches light. On the production file, the printer needs a separate layer that shows exactly where the varnish goes and, just as importantly, where it does not.",
            "If the spot layer is left in the same channel as the CMYK art, the printer has to select it by hand. That selection can drift by a fraction of a millimeter, especially on a textured wrap paper. A separate layer eliminates that guesswork and gives the pre-press team a clean mask to work from."
        ],
        "image": {
            "src": "assets/images/finish-spot-uv.webp",
            "alt": "Rigid box lid showing a glossy spot-UV pattern on matte black wrap paper.",
            "caption": "Spot UV creates contrast by leaving surrounding areas matte. Mask accuracy is checked on the physical proof.",
            "ai": False
        }
    },
    {
        "h2": "Minimum sizes and safe margins",
        "paras": [
            "Spot UV looks sharpest when the coated area is at least 0.5 mm away from thin printed rules and small type. When varnish touches a hairline, the wet film can wick sideways and make the line look thicker. On dark paper, light spot UV is almost invisible unless it catches a strong highlight, so large solid shapes work better than hairline details.",
            "A safe rule is to keep spot UV areas at least 1.0 mm from folded edges. The varnish layer is slightly harder than the paper and can craze if it crosses a sharp bend. For best results, mark these margins on a separate layer and send it as a locked PDF."
        ],
        "table": {
            "caption": "Spot UV file and production limits for rigid box wrapping paper. Values are guidelines; confirm with your printer.",
            "headers": ["Element", "Minimum / guideline", "Why it matters"],
            "rows": [
                ["Spot layer format", "Vector shapes on separate layer", "Clean mask, easy registration"],
                ["Gap to thin rules", "≥ 0.5 mm", "Prevents wicking and thickening"],
                ["Gap to fold edge", "≥ 1.0 mm", "Reduces varnish cracking"],
                ["Fine detail", "Avoid lines < 0.25 mm", "May fill in or look faint"],
                ["Dark stock coverage", "Use large solid shapes", "Light gloss is hard to see on dark paper"]
            ]
        },
        "cta": {"text": "Request a spot-UV proof plan", "href": "/quote.html#rfq-form"}
    },
    {
        "h2": "Registration and proofing before production",
        "paras": [
            "Spot UV is the last printing step. It is laid down after the four-color image and after any lamination, but before the box is formed. Because the paper is flat when the UV is applied, registration is normally good. The risk appears after wrapping, when the paper is stretched around corners and pressed into place.",
            "Always proof on the actual wrap paper, not on a plain coated sheet. Texture changes how the varnish sits, and a proof on smooth stock will not show you the real gloss level. Check the proof under raking light, soft overhead light and straight on to make sure the spot layer reads in every condition."
        ],
        "list": [
            "Build the spot UV as a separate vector layer in your artwork file.",
            "Add at least 0.5 mm clearance around thin rules and small type.",
            "Keep spot UV at least 1.0 mm away from scored fold lines.",
            "Request a proof on the production wrap paper, not a substitute.",
            "Inspect the proof under raking, overhead and straight-on light."
        ],
        "list_ordered": False
    }
]

faqs_174 = [
    ["Can spot UV be applied over foil stamping?", "Yes, but the foil surface is non-porous. Test adhesion first; some foil finishes repel UV varnish."],
    ["Does spot UV change the color underneath?", "It deepens and enriches the printed color slightly, especially on dark areas. Always compare a varnished proof to an unvarnished one."],
    ["Is spot UV the same as high-gloss lamination?", "No. Spot UV is a raised varnish applied only to selected areas. Gloss lamination covers the whole surface with a thin film."]
]

links_174 = [
    {"href": "/custom-printing.html", "anchor": "custom printing"},
    {"href": "/embossing-debossing.html", "anchor": "embossing and debossing"},
    {"href": "/quote.html", "anchor": "Request a quote"}
]

related_174 = [
    {"href": "/custom-printing.html", "title": "Custom Printing: Artwork, Color and Finish"},
    {"href": "/embossing-debossing.html", "title": "Embossing & Debossing for Rigid Boxes"}
]

# Article 192: perfume bottle sizes
sections_192 = [
    {
        "h2": "Why milliliters do not set box dimensions",
        "paras": [
            "A 50 ml perfume bottle can be tall and slim or short and wide depending on the shoulder shape, neck height and cap design. The box must fit the bottle, not the volume printed on the label. Start by measuring the actual bottle with the cap fitted, because the cap is usually the widest or tallest point.",
            "Record three measurements: base length and width, shoulder width, and total height from the table to the top of the cap. The insert is cut from the shoulder and body outline, with small finger cut-outs so the bottle lifts out without tilting."
        ],
        "image": {
            "src": "assets/images/auto/perfume-bottle-sizes-box-measure-hero.webp",
            "alt": "Clear glass perfume bottle standing next to a fitted white rigid box with a die-cut insert.",
            "caption": "AI-generated illustration of a perfume bottle and fitted box. Dimensions are confirmed with the actual bottle.",
            "ai": True
        }
    },
    {
        "h2": "Build inside and outside dimensions from the bottle",
        "paras": [
            "Add clearance between the bottle and the insert on every side. A typical EVA or flocked insert holds the bottle with 1.5 to 2.0 mm of compression, so the insert cavity is slightly smaller than the bottle. The inside box size is the insert outline plus a small air gap. The outside size adds board and wrap thickness to every side.",
            "For example, a bottle measures 60 mm × 35 mm at the base, 40 mm at the shoulder, and 120 mm tall including a 25 mm cap. Adding 3 mm finger access to the height and 2 mm insert wall around the base gives an inside box size of roughly 64 mm × 39 mm × 123 mm. With 2.3 mm wall build per side, the outside becomes about 68.6 mm × 43.6 mm × 127.6 mm."
        ],
        "table": {
            "caption": "Example perfume box size build-up for one 50 ml style. All dimensions in millimeters; divide by 25.4 for inches.",
            "headers": ["Dimension", "Bottle measure", "Insert / clearance", "Inside box", "Outside box (2.3 mm wall)"],
            "rows": [
                ["Length", "60 mm", "+ 2 mm insert wall", "62 mm", "≈ 66.6 mm"],
                ["Width", "35 mm", "+ 2 mm insert wall", "37 mm", "≈ 41.6 mm"],
                ["Height", "120 mm", "+ 3 mm finger access", "123 mm", "≈ 127.6 mm"]
            ]
        },
        "cta": {"text": "Send your bottle dimensions for a fitted box", "href": "/quote.html#rfq-form"}
    },
    {
        "h2": "Test-fit checklist before approving the insert",
        "paras": [
            "The insert sample should hold the bottle upright with no tilt when the box is closed. When you lift the bottle, it should release smoothly from the cavity. If you have to pull hard, the insert is too tight; if the bottle rocks, the cavity is too loose.",
            "Close the box and turn it slowly in each direction. The bottle should stay in place and the cap should not press against the inside of the lid. This test catches insert depth errors that a drawing cannot show."
        ],
        "list": [
            "Measure the bottle with the cap fitted.",
            "Record base, shoulder and total height separately.",
            "Add finger access and insert wall to get inside size.",
            "Add wall and wrap thickness to get outside size.",
            "Test the bottle in the sample insert under slow rotation."
        ],
        "list_ordered": False
    }
]

faqs_192 = [
    ["Should the insert hold the bottle by the body or the cap?", "Usually the body. Holding by the cap can transfer impact to the neck during shipping."],
    ["Can one box fit multiple perfume bottle sizes?", "Only if the bottles share the same base and shoulder outline. Different silhouettes need different inserts."],
    ["Is the cap height included in the box height?", "Yes. The cap is usually the tallest point and must clear the inside of the lid."]
]

links_192 = [
    {"href": "/perfume-packaging.html", "anchor": "perfume packaging"},
    {"href": "/inserts.html", "anchor": "inserts"},
    {"href": "/quote.html", "anchor": "Request a quote"}
]

related_192 = [
    {"href": "/perfume-packaging.html", "title": "Perfume Packaging: Rigid Boxes for Fragrance Brands"},
    {"href": "/inserts.html", "title": "Inserts: EVA, Paperboard, XPE and Trays"}
]

# Article 118: rigid box manufacturers compare quotes
sections_118 = [
    {
        "h2": "Put every quote on the same specification",
        "paras": [
            "The fastest way to waste time with three rigid box manufacturers is to ask for a price without a shared specification. One quote may use 1,200 gsm greyboard, another 1,500 gsm, and a third a lower grade with a heavier wrap. The totals will look different, but they will not describe the same box.",
            "Send one brief to all three suppliers. Include inside and outside dimensions, board grade or caliper, wrap paper name or gsm, insert material and thickness, closure type, finish list and the exact quantity you want to compare. Ask each supplier to respond to every line."
        ],
        "image": {
            "src": "assets/images/auto/rigid-box-manufacturers-compare-quotes-hero.webp",
            "alt": "Three rigid box samples in different colors lined up next to a blank quotation comparison sheet.",
            "caption": "AI-generated illustration of quote samples. A fair comparison starts with the same specification sent to every supplier.",
            "ai": True
        }
    },
    {
        "h2": "Line items to normalize before comparing",
        "paras": [
            "Tooling covers embossing dies, foil stamps, cutting dies and printing plates. Some factories amortize tooling into the unit price; others list it separately. Sampling can be a flat fee or a per-unit price. Freight terms change the landed cost unless you normalize to the same Incoterm, such as FOB or DDP.",
            "Payment terms and lead time also belong on the comparison sheet. A lower unit price with 50% deposit and 90-day lead time may cost more than a slightly higher price with shorter terms. Record all of them in one place before making a decision."
        ],
        "table": {
            "caption": "Quote comparison template for three rigid box manufacturers. Fill one row per supplier.",
            "headers": ["Line item", "Supplier A", "Supplier B", "Supplier C"],
            "rows": [
                ["Unit price at target quantity", "", "", ""],
                ["Board grade / caliper", "", "", ""],
                ["Wrap paper gsm / finish", "", "", ""],
                ["Insert material / thickness", "", "", ""],
                ["Tooling (die, plate, stamp)", "", "", ""],
                ["Sampling cost", "", "", ""],
                ["Incoterm / freight basis", "", "", ""],
                ["Payment terms", "", "", ""],
                ["Lead time", "", "", ""]
            ]
        },
        "cta": {"text": "Request a specification-based quote", "href": "/quote.html#rfq-form"}
    },
    {
        "h2": "A worked example: why totals alone mislead",
        "paras": [
            "Imagine three quotes for 5,000 rigid boxes. Supplier A quotes $2.10 FOB with tooling included. Supplier B quotes $1.95 FOB plus $1,200 for dies. Supplier C quotes $1.85 DDP but uses a 1.5 mm board instead of the requested 2.0 mm.",
            "At first, Supplier C looks cheapest. After you add Supplier A's included tooling, Supplier B's tooling, and normalize Supplier C to the requested 2.0 mm board and FOB terms, the ranking can reverse. The only way to see this is to keep every assumption on the same sheet."
        ],
        "list": [
            "Send the same brief and dieline to every supplier.",
            "Separate unit price, tooling, sampling and freight.",
            "Normalize to the same Incoterm and quantity.",
            "Confirm board, wrap and insert match the brief.",
            "Compare the adjusted total, not the headline price."
        ],
        "list_ordered": False
    }
]

faqs_118 = [
    ["Should I compare quotes at the same quantity?", "Yes. Unit price falls as quantity rises, so compare at your actual planned order size."],
    ["Is tooling usually included in the unit price?", "Sometimes. Ask each supplier to break it out so you can compare the real recurring cost."],
    ["What if one quote is missing an insert?", "Add the missing item or exclude it from all quotes. Never compare a complete quote to an incomplete one."]
]

links_118 = [
    {"href": "/rigid-boxes.html", "anchor": "rigid boxes"},
    {"href": "/custom-box-samples.html", "anchor": "custom box samples"},
    {"href": "/quote.html", "anchor": "Request a quote"}
]

related_118 = [
    {"href": "/rigid-boxes.html", "title": "Rigid Boxes: Structures and Specifications"},
    {"href": "/custom-box-samples.html", "title": "Custom Box Samples: Structure, Finish, Insert, Approval"}
]

for a in batch['articles']:
    iid = a['id']
    a['meta_desc'] = meta_desc[iid]
    a['summary'] = summary[iid]
    if iid == '174':
        a['sections'] = sections_174; a['faqs'] = faqs_174; a['links'] = links_174; a['related'] = related_174
    if iid == '192':
        a['sections'] = sections_192; a['faqs'] = faqs_192; a['links'] = links_192; a['related'] = related_192
    if iid == '118':
        a['sections'] = sections_118; a['faqs'] = faqs_118; a['links'] = links_118; a['related'] = related_118

Path('batch-2026-12-29.json').write_text(json.dumps(batch, ensure_ascii=False, indent=1), encoding='utf-8')
print('enriched Day 3 batch')
