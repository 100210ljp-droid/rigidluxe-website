#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
from pathlib import Path

BATCH = Path('batch-2026-12-30.json')
batch = json.loads(BATCH.read_text(encoding='utf-8'))

meta_desc = {
    "066": "Blind embossing depends on die depth and paper texture. Proof the raised logo on your production wrap and check fibre cracking on the back.",
    "186": "EVA, PE and PU foam differ in density, hardness and cut accuracy. Compare them by weight, contact area and lift-out, then approve a cut sample.",
    "151": "Minimalist packaging costs more in paper than in finishes. Spend on the wrap texture and one finishing step, and remove the rest.",
}

summary = {
    "066": "How to proof a blind embossed logo on real wrap paper, judge relief height, and catch fibre cracking before the run.",
    "186": "A selection table for packaging foam types, plus the cut-sample checks that decide which insert suits a gift set.",
    "151": "Where a minimalist rigid box earns its money, how to set proofing priorities, and which finishes to cut.",
}

# ---------------------------------------------------------------- 066
sections_066 = [
    {
        "h2": "What blind embossing actually is",
        "paras": [
            "Blind embossing is a steel die that presses a shape into the wrap paper without ink, foil or varnish. The paper is pushed down and the fibres are stretched, so the mark exists only as relief and shadow. Because there is no color on the surface, the die depth and the paper structure are the only two things carrying the logo.",
            "That is why blind embossing behaves differently on every wrap stock. A smooth, dense paper takes a crisp, shallow impression; a heavily textured cotton paper swallows the relief; a soft, loosely woven paper cracks at the corners of the die. The same die that looks sharp on one project can look flat on the next.",
            "If you are comparing it with a debossed version of the same mark, read our guide to embossing and debossing first. Blind embossing is the raised member of that pair, and it needs a different proofing standard."
        ],
        "image": {
            "src": "assets/images/finish-emboss-deboss.webp",
            "alt": "Rigid box surface showing an embossed and a debossed logo mark under directional light.",
            "caption": "Embossed relief on the left, debossed recess on the right. Blind embossing uses the raised side with no ink or foil.",
            "ai": False
        }
    },
    {
        "h2": "Relief height, die depth and paper thickness",
        "paras": [
            "Three numbers decide whether a blind emboss reads as a logo or as a dent: the die cavity depth, the measured thickness of the wrap paper, and the density of the stock. None of them alone tells you the visible relief height. The relief that comes out of the die is the paper minus the compression it takes, and compression depends on how soft the stock is.",
            "As a working rule for a 0.3 to 0.5 mm wrap paper, a 0.5 to 0.8 mm die cavity gives a visible but flat-looking mark, and 0.9 to 1.2 mm gives a clearly raised mark. Above roughly 1.5 mm the die starts to work the paper rather than shape it, and on textured stock you will see raised fibres around the edge of the mark instead of a clean shoulder.",
            "These are guidelines for a normal die, not a specification. Paper density varies far more between mills than grammage suggests, so the numbers below are best used to describe the intent to your box maker, and to structure the proof you then judge."
        ],
        "table": {
            "caption": "Blind embossing starting points for a rigid box lid. Die depth in millimeters; relief height must be confirmed on the physical proof.",
            "headers": ["Wrap paper", "Measured caliper", "Starting die cavity", "Expected result", "Main risk"],
            "rows": [
                ["Smooth coated stock", "0.25-0.30 mm", "0.6-0.9 mm", "Crisp, visible relief", "Die shows through as a hard edge"],
                ["Textured cotton wrap", "0.30-0.45 mm", "0.9-1.2 mm", "Soft, tactile relief", "Relief partly lost in the texture"],
                ["Uncoated, uncoated-surface paper", "0.20-0.30 mm", "0.4-0.6 mm", "Soft shadow, low contrast", "Fibres crack at sharp corners"],
                ["Faux leather / soft-touch wrap", "0.50-0.80 mm", "0.8-1.2 mm", "Deep, premium-looking relief", "Embossing flattens the grain permanently"],
                ["Metallic / pearlescent wrap", "0.25-0.35 mm", "0.5-0.8 mm", "Bright highlight on the raised edge", "Micro-cracking shows as dark lines"]
            ]
        },
        "cta": {"text": "Send your wrap paper details for a proof plan", "href": "/quote.html#rfq-form"}
    },
    {
        "h2": "Proofing steps that catch the failures before production",
        "paras": [
            "A blind emboss proof is judged on three surfaces: the front of the paper, the back of the paper, and the mark under a moving light. The front tells you whether the shape reads. The back tells you whether the fibres survived. The moving light tells you whether the relief is even.",
            "Look at the back of the wrap after the die lifts. A shallow bruise that stays inside the wrap thickness is normal. A bruise deeper than the paper, a shadow of the die visible from the back, or a network of cracked fibres means the die is too deep for that stock or the press pressure is too high. Both are corrected by changing the die or the paper, not by pressing harder.",
            "Then move the light. A brand that is still legible when the light is directly overhead is a flat, dead mark. A brand that appears and disappears as you tilt the box is a working blind emboss: it uses the surface rather than color."
        ],
        "list": [
            "Proof on the actual production wrap paper, not on a substitute stock.",
            "Check the raised height with a light from the side, not from directly above.",
            "Look at the back of the wrap for bruising deeper than the paper or cracked fibres.",
            "Rub the relief lightly with a fingertip to confirm the fibre holds.",
            "Tilt the box under a single light source and check the mark still reads.",
            "Record the approved die depth on the purchase order so the run is repeatable."
        ],
        "list_ordered": False
    },
    {
        "h2": "Where blind embossing fits against other finishes",
        "paras": [
            "Blind embossing is the quietest finish in the range. It adds no color and no shine, so it works on tonal and monochrome designs where a foil would look loud. It is also the finish most damaged by paper choice, which is why the proof has to happen on the production stock.",
            "If you want a visible mark that stays visible under retail lighting, pair blind embossing with a paper whose texture does not swallow it, or use a foil stamp instead. If you want depth without shine and without touching the surface, blind debossing is the sibling option."
        ],
        "table": {
            "caption": "Blind embossing compared with the finishes buyers usually consider at the same time.",
            "headers": ["Finish", "Visible mark", "Paper sensitivity", "Adds color or shine", "Best fit"],
            "rows": [
                ["Blind embossing", "Raised relief, shadow only", "High", "No", "Tonal, minimal, matte designs"],
                ["Blind debossing", "Recessed cavity, shadow only", "High", "No", "Fine lettering, subtle depth"],
                ["Foil stamping", "Reflective metallic edge", "Medium", "Yes", "Logos needing high contrast"],
                ["Spot UV", "Glossy area on matte field", "Low", "No", "Pattern and texture contrast"],
                ["Full matte lamination", "No relief at all", "Low", "No", "Base finish under the others"]
            ]
        }
    }
]

faqs_066 = [
    ["Is blind embossing visible in a photograph?", "Yes, but it depends on light direction. A blind emboss reads best in raking light; flat lighting makes the mark look nearly absent. That is why product photography for blind embossed boxes should use a side light."],
    ["Can blind embossing be combined with foil stamping?", "They are usually separate steps on separate areas. A blind emboss and a foil stamp in the same position will fight each other, so the artwork should keep them apart."],
    ["What causes fibre cracking around a blind emboss?", "Too much die depth for the paper, or a sharp corner in the die shape. Reducing the cavity depth or rounding the die corner usually solves it."],
    ["Does blind embossing work on textured wrap paper?", "It works, but the relief is partly lost in the texture. Use a deeper die, or choose a smoother stock if the mark has to read clearly."]
]

links_066 = [
    {"href": "/embossing-debossing.html", "anchor": "embossing and debossing"},
    {"href": "/materials-and-finishes.html", "anchor": "materials and finishes"},
    {"href": "/quote.html", "anchor": "Request a quote"},
]

related_066 = [
    {"href": "/embossing-debossing.html", "title": "Embossing & Debossing for Rigid Boxes"},
    {"href": "/materials-and-finishes.html", "title": "Materials and Finishes for Rigid Box Wrapping"},
]

# ---------------------------------------------------------------- 186
sections_186 = [
    {
        "h2": "Three foam families, three different jobs",
        "paras": [
            "Packaging foam is usually described by trade name, but the buyer-relevant properties are density, hardness, resilience and how cleanly the sheet cuts. Three families cover almost all luxury rigid box inserts: closed-cell EVA foam, polyethylene PE foam, and open-cell PU foam. Each behaves differently in a die-cut tray.",
            "EVA foam is the default for jewelry and electronics trays. It is closed-cell, so it does not absorb moisture, it holds a sharp cut edge, and it recovers its shape after compression. PE foam is softer, cheaper per sheet and lighter, and it tolerates a wider temperature range without becoming brittle. PU foam is open-cell and breathable, which some buyers prefer for products that should not sit against a sealed surface.",
            "If you are still weighing paper against foam, our comparison of foam and paper inserts sets out the trade-offs in full. The short version is that foam wins on protection and cut precision, and paper wins on presentation and recyclability."
        ],
        "image": {
            "src": "assets/images/finish-insert-fit.webp",
            "alt": "Die-cut foam insert fitted inside a rigid gift box, holding the product in shaped cavities.",
            "caption": "A die-cut tray holds the product in shaped cavities. Cut quality and foam density decide whether the piece lifts out cleanly.",
            "ai": False
        }
    },
    {
        "h2": "Select the foam from the load, not from the price list",
        "paras": [
            "Three numbers describe the job: the weight of the product, the surface area that touches it, and the way the customer takes it out. A heavy item held on a large flat foam pad will sink into soft foam over time in a hot warehouse; the same item on a small, deep cavity holds its position. A delicate item that the customer pinches and lifts needs softer foam or a pull tab, because a hard cavity traps the piece.",
            "Use this table as the starting shortlist. Foam density is usually quoted in kilograms per cubic metre or as a Shore hardness value; both are useful, but only the density tells you how much compression the material will take before it bottoms out."
        ],
        "table": {
            "caption": "Foam selection guide by product load and contact area. Confirm every choice with a cut sample in the production box.",
            "headers": ["Product profile", "Typical contact area", "Foam family", "Density to look for", "Design note"],
            "rows": [
                ["Ring, stud, earring (under 50 g)", "Under 20 cm2", "EVA (soft)", "Low density, cut precision first", "Shallow slot, no compression needed"],
                ["Bracelet or watch (200-600 g)", "40-120 cm2", "EVA (medium)", "Medium density", "Full-length slot plus finger relief"],
                ["Bottle or heavy bottle (1-3 kg)", "Over 200 cm2", "EVA (firm) or PE", "High density", "Deep cavity, support under the base"],
                ["Fragile glass or ceramic", "80-200 cm2", "PU or EVA (medium)", "Medium density, low resilience", "Contact points only, padded void"],
                ["Electronics or a device", "150-400 cm2", "PE or EVA (firm)", "High density, clean edge", "Full perimeter support, no hard contact"]
            ]
        },
        "cta": {"text": "Send your product weight and dimensions for a foam recommendation", "href": "/quote.html#rfq-form"}
    },
    {
        "h2": "What to check on the cut sample",
        "paras": [
            "The sample decides the approval, and it should be cut from the same sheet and the same tool as the production run. A hand-cut sample from a different sheet tells you nothing about the die-cut edge quality.",
            "Check the edge first. A clean die-cut edge in EVA is a straight wall with no tearing and no visible crumb. If the edge crumbles or shows a torn lip, the die is blunt or the foam is too hard for the tool, and the same defect will appear on every tray in the run.",
            "Then check the fit and the lift-out. The product should sit in the cavity with no rocking, and it should come out without force. If it needs a fingernail, the cavity is over-compressed; if it floats, the cavity is loose and the product will move in transit."
        ],
        "list": [
            "Ask for the density and hardness of the specific sheet used, not a generic foam name.",
            "Order a die-cut sample cut from the production sheet and tool.",
            "Check the cut edge under a loupe for crumbling, tearing or a torn lip.",
            "Fit the actual product and lift it out three times.",
            "Turn the closed box upside down and shake it to confirm the product stays put.",
            "Approve the foam in writing, with the sheet reference, before the run."
        ],
        "list_ordered": False
    },
    {
        "h2": "How foam insert thickness changes the box",
        "paras": [
            "Foam thickness is a packaging decision, not a free choice. The insert must be at least as thick as the product is tall, plus the material below it, plus enough depth for the finger access that lets a customer take the piece out. That depth then has to be added to the inside height of the box.",
            "A worked example: a perfume bottle 120 mm tall including the cap is fitted in a 30 mm EVA tray. The tray occupies 30 mm of the inside height, so the inside height of the box must be at least 120 + 30 = 150 mm, with the finger cut-outs formed into the side wall rather than stacked on top. Adding a 2.3 mm wall build per side gives an outside height of about 154.6 mm. This is the same arithmetic used when you specify a rigid box size, and the insert is usually the part buyers forget."
        ],
        "table": {
            "caption": "Example: fitting a 120 mm bottle into a foam tray and sizing the rigid box around it. Millimeters; divide by 25.4 for inches.",
            "headers": ["Step", "Value", "Note"],
            "rows": [
                ["Bottle height with cap", "120 mm", "Tallest point of the product"],
                ["Foam tray thickness", "30 mm", "Cavity depth plus finger relief"],
                ["Minimum inside height", "150 mm", "120 + 30 mm"],
                ["Wall build per side", "2.3 mm", "Board plus wrap"],
                ["Outside height", "approx. 154.6 mm", "150 + 2 x 2.3 mm"]
            ]
        }
    }
]

faqs_186 = [
    ["Which foam is best for a jewelry gift set?", "EVA is the most common choice because it cuts sharply, holds a shaped slot and recovers after compression. Use a soft density for rings and studs, and a firmer density for a watch or a bracelet."],
    ["Is PE foam cheaper than EVA foam?", "Generally yes per sheet, but PE is softer and less precise at cut edges. The right comparison is the finished tray, not the sheet price."],
    ["Can foam inserts be recycled?", "Closed-cell EVA and PE foam are technically recyclable, but recovery streams for them are limited and almost never curbside. Most buyers treat a foam insert as a separate disposal decision from the board and paper."],
    ["How thick should a foam insert be?", "At least the product height plus finger access, with the finger relief formed into the side wall rather than added on top of the stack. Size the box from the tray, not from the product."]
]

links_186 = [
    {"href": "/inserts.html", "anchor": "inserts"},
    {"href": "/foam-versus-paper-inserts.html", "anchor": "foam and paper inserts"},
    {"href": "/quote.html", "anchor": "Request a quote"},
]

related_186 = [
    {"href": "/inserts.html", "title": "Inserts: EVA, Paperboard, XPE and Trays"},
    {"href": "/foam-versus-paper-inserts.html", "title": "Foam vs Paper Inserts: Which to Choose"},
]

# ---------------------------------------------------------------- 151
sections_151 = [
    {
        "h2": "Minimalist is a restraint problem, not a decoration problem",
        "paras": [
            "A minimalist rigid box is not an empty box. It is a box where every visible element was decided on purpose. The failure mode is not too little decoration; it is too many cheap signals competing for attention, and a finish that was added because it was available rather than because it supported the paper.",
            "The physical spend on a minimalist box sits in three places: the wrap paper, the board, and the printing or finishing time. Buyers who cut the paper grade to save money end up with a box that reads cheap no matter what is printed on it, because texture is the first thing a hand notices.",
            "This matters most in the categories where minimalist boxes sell: jewelry, spirits, fragrance, premium tea and small gift sets. The product is small, the margin for error is small, and the box is often the only physical evidence of the brand."
        ],
        "image": {
            "src": "assets/images/wrap-papers-samples.webp",
            "alt": "Assorted wrap papers for rigid boxes showing different textures, tones and finishes side by side.",
            "caption": "Texture is the first thing a hand reads on a minimal box. Choose the wrap paper before you choose a finish.",
            "ai": False
        }
    },
    {
        "h2": "Where the money should go",
        "paras": [
            "Rank the spend in this order and resist every addition that jumps the queue. First the wrap paper texture, because it is seen, felt and lit. Second the board specification, because a soft board makes a premium paper look like a folded carton. Third the white space on the dieline, which costs nothing but layout discipline. Fourth and last, one finishing step.",
            "One finishing step means one. A blind deboss on a tactile paper, or a foil stamp, or a spot UV on the logo only. When two finishes land on the same face of the box, they compete, and the box reads as decorated rather than resolved."
        ],
        "table": {
            "caption": "Recommended spend order for a minimalist rigid box. Each row is a decision, not a price.",
            "headers": ["Priority", "Where to spend", "What to specify", "What to avoid"],
            "rows": [
                ["1", "Wrap paper texture", "Named stock, weight and hand-feel, proofed on a real sample", "Choosing the board first and taking whatever paper is in stock"],
                ["2", "Board specification", "Measured caliper and grammage written on the order", "Thin board to hit a price point"],
                ["3", "White space", "Logo clear space defined on the dieline in millimeters", "Filling empty panels with extra print"],
                ["4", "One finishing step", "A single deboss, foil or spot UV in one position", "Emboss plus foil plus spot UV on one face"],
                ["5", "Printing", "One or two spot colors, or no print at all", "Full four-color process for a single-color design"]
            ]
        },
        "cta": {"text": "Send your concept for a minimalist build recommendation", "href": "/quote.html#rfq-form"}
    },
    {
        "h2": "Proofing priorities for a simple design",
        "paras": [
            "On a minimal box, the proof is not a formality; it is the only quality control you get, because there are no decorative elements to hide a fault. Set the proof order so that the material is judged before the mark.",
            "Ask for a paper sample first and hold it under the same light the product will be shot and displayed in. Then approve the printed proof on that same stock. Then approve the finished sample with the single finish applied. Approving them in the reverse order wastes a sample, because a colour decision made on plain stock rarely survives contact with the real wrap.",
            "On a light, textured wrap, check the white space by placing the physical sample on a table and viewing it from the distance at which it will be shelved. If the logo looks small from two meters, it will look small on the shelf. That distance check is the cheapest part of the approval process."
        ],
        "list": [
            "Choose the wrap paper texture before choosing a finishing step.",
            "Reduce the finish list to one process and remove the competing ones.",
            "Check the white space on the dieline in millimeters, not only on screen.",
            "Proof the single finish on the production paper, not on a substitute.",
            "View the physical sample from shelf distance before signing.",
            "Write the paper name and the finish on the purchase order."
        ],
        "list_ordered": False
    },
    {
        "h2": "Minimalist and luxury are not opposites",
        "paras": [
            "Minimal packaging is a style, and luxury packaging is a quality level. A minimal box can be completely luxurious if the paper, the board and the fit are right, and a heavily decorated box can be cheap. The two axes are independent, and buyers who treat minimal as a proxy for inexpensive get the worst of both.",
            "If your collection also needs a heavier, more decorative counterpart, our luxury gift packaging guide shows how the same structure and board can be finished two ways without changing the tooling."
        ]
    }
]

faqs_151 = [
    ["Does minimalist packaging mean cheaper boxes?", "Not necessarily. Minimalism removes decorative cost, but a high-grade wrap paper, a correctly specified board and careful assembly still apply. Minimal designs often cost more per unit because the material quality is visible."],
    ["Is a logo even needed on a minimalist box?", "Often yes, but as one element rather than a headline. A small blind deboss or a single foil stamp on a generous field of paper reads as confident; a large printed logo reads as a label."],
    ["Can a minimalist box still have inserts and accessories?", "Yes. Restraint on the outside and a considered insert on the inside is a common combination for jewelry and spirits. The two decisions are made separately."],
    ["How many finishes should a minimal box carry?", "One on the outside is a good rule. Any second finish should be on a different face or a different structure, such as the inside of the lid."]
]

links_151 = [
    {"href": "/materials-and-finishes.html", "anchor": "materials and finishes"},
    {"href": "/luxury-gift-packaging.html", "anchor": "luxury gift packaging"},
    {"href": "/quote.html", "anchor": "Request a quote"},
]

related_151 = [
    {"href": "/materials-and-finishes.html", "title": "Materials and Finishes for Rigid Box Wrapping"},
    {"href": "/luxury-gift-packaging.html", "title": "Luxury Gift Packaging for Premium Brands"},
]

for a in batch['articles']:
    iid = a['id']
    a['meta_desc'] = meta_desc[iid]
    a['summary'] = summary[iid]
    if iid == '066':
        a['sections'] = sections_066; a['faqs'] = faqs_066; a['links'] = links_066; a['related'] = related_066
    if iid == '186':
        a['sections'] = sections_186; a['faqs'] = faqs_186; a['links'] = links_186; a['related'] = related_186
    if iid == '151':
        a['sections'] = sections_151; a['faqs'] = faqs_151; a['links'] = links_151; a['related'] = related_151

BATCH.write_text(json.dumps(batch, ensure_ascii=False, indent=1), encoding='utf-8')
for a in batch['articles']:
    print(a['id'], a['slug'], '| sections', len(a['sections']), '| faqs', len(a['faqs']),
          '| meta', len(a['meta_desc']), '| title', len(a['title']))
