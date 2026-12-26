#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
batch_path = ROOT / "upgrade" / "_auto_batches" / "batch-2026-12-26.json"
batch = json.loads(batch_path.read_text(encoding="utf-8"))

sections_061 = [
 {"h2":"How embossing and debossing differ on a rigid box",
  "paras":[
   "Both finishes are produced by pressing a metal die into the wrap paper that covers a rigid box. Embossing pushes the image up from the inside; debossing pushes it down from the outside. Because the same die-cutting station is used, tooling cost and sampling time are usually identical.",
   "The difference appears when the box is handled. A raised emboss catches overhead light and casts a tiny shadow, so the mark reads even when the box is not perfectly square to the eye. A debossed mark reads as a recess; it is quieter and works best when the surrounding paper has enough texture to hold the shadow."
  ],
  "image": {"src":"assets/images/finish-emboss-deboss.webp","alt":"Embossed and debossed paper samples side by side for comparison.","caption":"Emboss and deboss samples on coated and textured wrap papers.","ai":False}
 },
 {"h2":"Which logo details survive each process",
  "paras":[
   "Thin strokes, tight letter spacing and fine hairlines tend to fill in under a deep die. Embossing exaggerates them because the raised edge catches more light; debossing hides them because the recess fills with shadow. If your logo is mostly thin lines, debossing at a shallow depth is usually safer.",
   "Heavy geometric shapes, crests and monograms behave the opposite way. Embossing gives them a medallion-like presence; debossing can make them look stamped into the paper rather than sitting on top of it."
  ],
  "table": {"caption":"Logo characteristic vs recommended finish.","headers":["Logo trait","Embossing","Debossing"],"rows":[
   ["Bold solid shapes","Strong relief; catches light","Looks stamped; may lose edge on textured stock"],
   ["Thin lines or small type","Can look crisp but fills if too deep","Safer at shallow depth; less prone to visible fill-in"],
   ["Textured or uncoated wrap","Relief is visible; edges can soften","Shadow helps; texture becomes part of the effect"],
   ["Smooth coated wrap","Very clean edges; high contrast","Clean but subtle; may need stronger depth to read"]
  ]}
 },
 {"h2":"Check the back of the wrap before you approve",
  "paras":[
   "Every die press changes the paper from both sides. On the back of the wrap, embossing can leave a bruise and debossing can crack the paper fibers if the cavity is too deep. Hold a sample against raking light and look for white stress lines.",
   "The right depth is the one that gives a clean front without damaging the back. This balance depends on paper thickness, fiber direction and the amount of glue between the wrap and the greyboard. A factory sample on your exact board and paper is the only reliable proof."
  ],
  "cta": {"text":"Request an emboss/deboss sample on your paper","href":"/quote.html#rfq-form"}
 },
 {"h2":"A four-step approval routine",
  "paras":["Run the same artwork through this checklist before approving production:"],
  "list":["Order two proof samples: one embossed and one debossed.","View each under raking light, then straight on, then under soft overhead light.","Check the back of the wrap for bruising or fiber cracking.","Choose the finish that keeps the logo legible at all three viewing angles."],
  "list_ordered": False
 }
]
faqs_061 = [
 ["Does embossing cost more than debossing?","On a rigid box, the same die is normally used for both. Unit price is driven by die size, paper choice and order quantity, not by the direction of the relief."],
 ["Can I combine embossing with foil stamping?","Yes. A foil emboss uses a heated die to raise the foil at the same time. Ask for a foil-emboss proof if your logo needs both metallic color and relief."],
 ["Will embossing crack my wrap paper?","It can, if the paper is thin or the die is too deep for the fiber. Always proof on the production paper before committing."]
]

sections_189 = [
 {"h2":"Why the slot geometry matters more than the foam color",
  "paras":[
   "A jewelry insert has one job: hold each piece so it stays in place when the box is lifted, opened or shipped. The foam or velvet color only frames the product. The slot depth, width and release angle decide whether the ring sits upright, whether the stud post binds, and whether the chain slides.",
   "Ring slots are usually cut as a slit slightly narrower than the band. The foam grips the band by compression. If the slit is too wide, the ring falls over; too narrow, and the customer cannot lift it out without pulling the insert with it."
  ],
  "image": {"src":"assets/images/finish-insert-fit.webp","alt":"Foam insert sample showing product fit inside a rigid box.","caption":"A well-cut insert holds the product without forcing the customer to pull.","ai":False}
 },
 {"h2":"Stud holes, chain channels and fixing points",
  "paras":[
   "Stud earrings need holes that match the post diameter plus a small clearance for the clutch. A hole 0.5 mm larger than the post is usually enough. The clutch should sit below the surface so the lid closes flat.",
   "Chains need a shallow channel that keeps the links from bunching. A small ribbon tab at one end lets the customer lift the chain without catching a fingernail in the foam. The channel depth should be less than the chain link height so the chain stays visible but does not slide."
  ],
  "table": {"caption":"Jewelry insert feature sizing guide. Measurements are starting points; test on the actual piece.","headers":["Feature","Dimension to check","Typical starting point"],"rows":[
   ["Ring slot","Band width + compression","Slot width = band width − 1 mm"],
   ["Stud hole","Post diameter + clutch clearance","Hole diameter = post + 0.5 mm"],
   ["Chain channel","Chain link height","Channel depth ≈ 60% of link height"],
   ["Ribbon tab","Finger access","Tab width ≥ 15 mm; length ≥ 20 mm"]
  ]}
 },
 {"h2":"A simple fit test before production",
  "paras":[
   "Cut a single test insert and load it with real jewelry, not a stand-in. Close the lid, lift the box, turn it upside down, then open it again. Every piece should return to the same position. If anything shifts, adjust the slot before the production cut.",
   "This test also reveals whether the insert is too thick for the box depth. A lid that bows outward means the foam plus the jewelry height exceeds the internal clearance."
  ],
  "cta": {"text":"Request a jewelry insert sample fit test","href":"/quote.html#rfq-form"}
 },
 {"h2":"Balancing inventory with one outer box and several trays",
  "paras":[
   "One of the most efficient jewelry packaging ideas is a single outer rigid box with interchangeable inserts. The shelf look stays consistent across the collection, but each jewelry type gets the right cavity.",
   "Compare inventory by counting SKUs: one box plus four insert trays is usually easier to manage than four separate box sizes. It also gives you flexibility when a new piece is added mid-season."
  ]
 }
]
faqs_189 = [
 ["What foam is best for jewelry inserts?","Cross-linked polyethylene (XLPE) and flocked EVA are common. XLPE cuts cleanly and recovers; flocked EVA adds a soft surface but can shed if the cut edge is not sealed."],
 ["Can the insert be velvet instead of foam?","Yes. Velvet over a compressed fiberboard or foam base works for lighter pieces. It is less durable for sharp posts unless the holes are reinforced."],
 ["Should the insert match the box inner size or outer size?","Always the inner size. Outer dimensions include board and wrap thickness; using them will produce an insert too large to fit."]
]

sections_021 = [
 {"h2":"Where the volume saving comes from",
  "paras":[
   "A collapsible rigid box is delivered flat and folded into shape at your warehouse. The same 200 × 150 × 80 mm box, when assembled, has an outer volume of about 2.4 liters. Flat-packed, a stack of ten units can measure as little as 200 × 150 × 80 mm total — roughly one-tenth of the assembled stack height.",
   "This density change matters most when you pay for ocean freight or when warehouse space is limited. A container that holds 50,000 assembled boxes can often carry several times that number flat-packed."
  ],
  "table": {"caption":"Illustrative volume comparison for a 200 × 150 × 80 mm rigid box. Values assume tight packing and do not include outer cartons.","headers":["State","Approx. volume per 10 units","Units per cubic meter (loose estimate)"],"rows":[
   ["Assembled","24 L","≈ 420"],
   ["Flat-packed","2.4 L","≈ 4,200"]
  ]}
 },
 {"h2":"The cost trade-off: assembly labor vs freight",
  "paras":[
   "Flat-packed boxes reduce inbound freight cost, but they add an assembly step. Measure the time per unit on your packing line, not at a desk. A box that takes 30 seconds to fold is very different from one that takes three minutes.",
   "Add the assembly labor cost to the landed box cost before comparing with a pre-assembled two-piece or magnetic box. In some markets, the freight saving disappears once assembly time is included."
  ],
  "image": {"src":"assets/images/product-collapsible.webp","alt":"Collapsible rigid box in assembled form showing magnetic closure.","caption":"Collapsible rigid box assembled from a flat-packed state.","ai":False}
 },
 {"h2":"Hinge line and cycle testing",
  "paras":[
   "The weakest point of a collapsible box is the living hinge where the base folds. A pre-creased paper wrap handles most normal use, but repeated opening and closing will eventually soften the corner.",
   "Run a ten-cycle open-and-close test on a sample before you approve. If the hinge buckles or the corner tape lifts, ask for a heavier tape or a reinforcement panel inside the fold."
  ],
  "cta": {"text":"Get a collapsible box freight estimate","href":"/quote.html#rfq-form"}
 },
 {"h2":"When flat packing pays off",
  "paras":[
   "Flat packing is the better choice when storage is expensive, when you need to ship empty boxes to a fulfillment center, or when the final pack-out happens in small batches. It is less attractive when the unboxing experience must feel instant and rigid."
  ],
  "list":["You store boxes for more than 30 days before use.","Your pack-out labor cost is below your inbound freight cost.","The product is added to the box at a different location from where boxes are received.","You need the box to ship through postal size tiers that favor flat parcels."],
  "list_ordered": False
 }
]
faqs_021 = [
 ["Are collapsible rigid boxes as strong as assembled rigid boxes?","They are strong enough for most gift and retail use, but the hinge is the weak point. If the box is opened many times, order a sample and test the cycle life."],
 ["Do collapsible boxes need glue or tape to assemble?","Most use self-locking corners and a pre-applied adhesive strip. Some designs add corner tape for extra stiffness. Ask for an assembly video before approving."],
 ["Can a collapsible box have a magnetic closure?","Yes. The magnet is usually set into the front flap and lid during manufacturing, before the box is folded flat."]
]

links_061 = [
 {"href":"/embossing-debossing.html","anchor":"embossing and debossing"},
 {"href":"/hot-foil-stamping.html","anchor":"hot foil stamping"},
 {"href":"/quote.html","anchor":"Request a quote"}
]
links_189 = [
 {"href":"/inserts.html","anchor":"box insert"},
 {"href":"/jewelry-packaging.html","anchor":"jewelry packaging"},
 {"href":"/quote.html","anchor":"Request a quote"}
]
links_021 = [
 {"href":"/collapsible-rigid-boxes.html","anchor":"collapsible rigid boxes"},
 {"href":"/magnetic-closure-rigid-boxes.html","anchor":"magnetic closure rigid boxes"},
 {"href":"/quote.html","anchor":"Request a quote"}
]
related_061 = [{"href":"/hot-foil-stamping.html","title":"Hot Foil Stamping: Coverage, Texture and Rub Tests"},{"href":"/embossing-debossing.html","title":"Embossing & Debossing for Rigid Boxes"}]
related_189 = [{"href":"/jewelry-packaging.html","title":"Jewelry Packaging: Boxes, Trays and Displays"},{"href":"/inserts.html","title":"Inserts & Fit: Foam, Paper and Molded Pulp"}]
related_021 = [{"href":"/collapsible-rigid-boxes.html","title":"Collapsible Rigid Boxes: Flat-Pack Export"},{"href":"/magnetic-closure-rigid-boxes.html","title":"Magnetic Closure Rigid Boxes"}]

meta_desc = {
 "061":"Embossing raises your logo; debossing recesses it. Learn how to choose, proof and approve the right finish on a custom rigid box.",
 "189":"Jewelry box inserts need ring slots, stud holes and chain channels cut to the actual piece. Get a sizing and fit-test guide.",
 "021":"Collapsible rigid boxes cut freight and storage volume but add assembly. Compare volume, cost and hinge life before you choose."
}
summary = {
 "061":"A practical guide to choosing between embossed and debossed logos on custom rigid boxes, with proofing steps and a decision table.",
 "189":"How to size and test ring slots, stud holes and chain channels in a jewelry box insert before production.",
 "021":"Flat-packed rigid boxes save freight and storage volume. See when the assembly trade-off pays off."
}

for a in batch["articles"]:
    iid = a["id"]
    a["meta_desc"] = meta_desc[iid]
    a["summary"] = summary[iid]
    if iid == "061":
        a["sections"] = sections_061; a["faqs"] = faqs_061; a["links"] = links_061; a["related"] = related_061
    if iid == "189":
        a["sections"] = sections_189; a["faqs"] = faqs_189; a["links"] = links_189; a["related"] = related_189
    if iid == "021":
        a["sections"] = sections_021; a["faqs"] = faqs_021; a["links"] = links_021; a["related"] = related_021

batch_path.write_text(json.dumps(batch, ensure_ascii=False, indent=1), encoding="utf-8")
print("batch enriched")
