#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
from pathlib import Path

batch = json.loads(Path('batch-2026-12-28.json').read_text(encoding='utf-8'))

meta_desc = {
 "154":"Greyboard is not defined by gsm alone. Learn how to specify grammage, caliper and stiffness for a rigid box.",
 "089":"Shoe box dimensions come from the shoe, not a size chart. See how to add tissue, clearance and board thickness.",
 "115":"Custom gift boxes with a logo need artwork, dieline, color proof and signed sample approvals. Read the full guide."
}
summary = {
 "154":"How to specify greyboard for rigid boxes so you describe grammage, measured thickness and stiffness consistently.",
 "089":"A fit-chart approach to shoe box dimensions: measure the shoe, add allowance, then derive inside and outside sizes.",
 "115":"A four-checkpoint sample approval guide for custom gift boxes with a printed or stamped logo."
}

sections_154 = [
 {"h2":"Why gsm alone is not a specification",
  "paras":[
   "Greyboard is a recycled-content board used as the core of most rigid boxes. Factories often describe it by grammage (grams per square meter) because it is easy to weigh. But a higher gsm does not always mean a thicker wall, and thickness does not always mean a stiffer wall.",
   "Density, fiber length and the pressing process all change the relationship. Two 1,200 gsm boards from different mills can measure 1.8 mm and 2.5 mm, and the thinner one can be stiffer if it is denser. That is why a rigid box RFQ should ask for caliper in millimeters and a stiffness check, not only gsm."
  ],
  "image":{"src":"assets/images/paperboard-board-samples.webp","alt":"Stacked paperboard and greyboard samples showing different calipers.","caption":"Board samples of different calipers. The right grade is confirmed with a physical sample.","ai":False}
 },
 {"h2":"Grammage, caliper and stiffness as a system",
  "paras":[
   "Use all three numbers together. Grammage controls raw-material cost and sheet weight. Caliper controls wall thickness, which affects inside clearance and how the box feels. Stiffness controls how much the wall bends under load or pressure.",
   "If you change one, check the other two. A thicker board increases outside dimensions and can change lid fit. A denser board at the same thickness may feel harder but can be harder to wrap cleanly at sharp corners."
  ],
  "table":{"caption":"How greyboard properties map to box performance. Values are typical ranges; confirm with your supplier.","headers":["Property","What it measures","Boxing implication"],"rows":[
   ["Gsm (g/m²)","Mass per unit area","Cost, sheet handling, approximate stiffness"],
   ["Caliper (mm)","Measured thickness","Wall build, inside vs outside dimensions"],
   ["Taber stiffness","Resistance to bending","Stacking strength and lid feel"]
  ]}
 },
 {"h2":"A sample RFQ line you can copy",
  "paras":[
   "When you send a brief, include the box size, product weight and the wall thickness you expect. Then ask the factory to confirm the board grade, measured caliper and whether the stiffness is adequate for your stacking and shipping plan.",
   "Example: rigid box 120 × 80 × 45 mm, product weight 0.4 kg, expected wall caliper 2.0 ± 0.2 mm, to be stacked 6 high in export carton. Please specify gsm, measured caliper and confirm board stiffness is suitable for 6-high stacking."
  ],
  "cta":{"text":"Request a greyboard sample specification","href":"/quote.html#rfq-form"}
 },
 {"h2":"How to inspect a greyboard sample",
  "paras":[
   "Hold a cut edge to the light and look for voids or delamination between layers. Press a corner and then the flat panel: a good board springs back without a permanent dent. Check the caliper with a micrometer at three points, not one, because board thickness can vary across the sheet.",
   "If the box will be laminated or foil-stamped, test the board with the same wrap paper and finish sequence. The board can change how the wrap creases at corners and how the foil releases across the surface."
   ]
 }
]
faqs_154 = [
 ["Is chipboard the same as greyboard?","Chipboard and greyboard are similar recycled-content boards. Some factories use the names interchangeably. Ask for the measured caliper and stiffness to compare them directly."],
 ["Can I use gsm to calculate wall thickness?","No. Gsm and thickness are related by density, which changes by mill and grade. Always request the measured caliper in millimeters."],
 ["Does a thicker board always mean a stronger box?","Not always. Stiffness also depends on board density and construction. A dense, thinner board can outperform a thick, low-density board."]
]
links_154 = [
 {"href":"/materials-and-finishes.html","anchor":"materials and finishes"},
 {"href":"/rigid-boxes.html","anchor":"rigid box"},
 {"href":"/paper-and-board.html","anchor":"paperboard and board"},
 {"href":"/quote.html","anchor":"Request a quote"}
]
related_154 = [
 {"href":"/paper-and-board.html","title":"Paperboard & Board: Choose Grade and Thickness"},
 {"href":"/materials-and-finishes.html","title":"Materials & Finishes: Plan Board, Wrap and Insert Together"}
]

sections_089 = [
 {"h2":"Start with the shoe, not with a size label",
  "paras":[
   "A men's size 10 running shoe and a men's size 10 dress shoe do not share the same outline. One is wider at the toe and one is higher at the heel. The box length, width and height must come from the actual shoe in the orientation it will sit.",
   "The most common orientation is sole-down with the toe pointing to the front wall. Some limited-edition boxes place the shoe on its side for a reveal, which changes which dimension is width and which is height. Confirm the orientation before the dieline is drawn."
  ],
  "image":{"src":"assets/images/article-shoe-box-two-piece.webp","alt":"A two-piece rigid shoebox with the lid lifted, showing the interior fit.","caption":"Two-piece rigid shoebox layout. The right box size is confirmed with the actual shoe and accessories.","ai":False}
 },
 {"h2":"Add allowance for tissue, dust bag and air gap",
  "paras":[
   "After measuring the shoe, add clearance on all six sides. A dust bag adds 2-5 mm depending on fabric. Tissue adds 1-3 mm per layer. A small air gap stops the shoe from pressing the lid when the box is closed.",
   "Do not round up to the nearest standard size until the allowance is included. Rounding first and then adding tissue is a common reason a shoe box ends up too large or the lid bows."
   ],
  "table":{"caption":"Shoe box inside-dimension build-up (example: one low-top sneaker, sole-down, with tissue and dust bag). All values in millimeters; convert by dividing by 25.4 for inches.","headers":["Dimension","Shoe measure","Allowance","Inside box size","Outside box size"],"rows":[
   ["Length","280 mm","+ 6 mm tissue/dust bag","286 mm","≈ 292 mm (add 6 mm wall)"],
   ["Width","110 mm","+ 5 mm air + tissue","115 mm","≈ 121 mm (add 6 mm wall)"],
   ["Height","100 mm","+ 8 mm tissue/lid gap","108 mm","≈ 114 mm (add 6 mm wall)"]
  ]}
 },
 {"h2":"From inside size to outside size",
  "paras":[
   "The inside box size is the product envelope plus allowance. The outside size adds board and wrap thickness on every side. For a two-piece box, add twice the wall thickness to both length and width, and add the base wall plus the lid wall plus clearance to the height.",
   "If the base uses 2.0 mm greyboard plus 0.15 mm wrap on each face, the wall build is roughly 2.3 mm per side. A lid with a 1.5 mm board plus wrap adds roughly 1.8 mm. These numbers change with board grade and wrap weight; always confirm with the factory sample."
  ],
  "cta":{"text":"Send your shoe size range for a box brief","href":"/quote.html#rfq-form"}
 },
 {"h2":"Test the finished box, not the drawing",
  "paras":[
   "Put the shoe, dust bag and tissue inside the sample box. Close the lid, lift it, shake it gently, then open it again. The shoe should return to the same position and the lid should close without force.",
   "If the lid bows outward, either the insert is too tall or the clearance is too small. If the shoe slides, add a paper insert or tissue nest to hold the heel."
   ],
  "list":["Measure the largest shoe in the size range, not only the average.","Record whether the shoe sits sole-down or on its side.","Add dust-bag and tissue thickness to the shoe envelope.","Add board and wrap thickness to every side to get outside dimensions.","Test the sample with the shoe inserted and the box shaken."],
  "list_ordered":False
 }
]
faqs_089 = [
 ["Can one shoe box fit a whole size run?","Usually no. A box sized for the largest shoe will leave too much air for the smallest. If one box must cover a range, size for the largest and add a filler for smaller sizes."],
 ["Should I specify inside or outside dimensions?","State inside dimensions as the product fit requirement and ask the factory to confirm outside dimensions. This prevents confusion over wall thickness."],
 ["Is a rigid shoe box strong enough to ship as an outer carton?","No. A rigid shoe box is a presentation pack. Plan a separate tested outer carton for parcel shipping."]
]
links_089 = [
 {"href":"/shoes-packaging.html","anchor":"shoes packaging"},
 {"href":"/two-piece-rigid-boxes.html","anchor":"two-piece rigid boxes"},
 {"href":"/top-10-shoe-box-manufacturers.html","anchor":"shoe box manufacturers"},
 {"href":"/quote.html","anchor":"Request a quote"}
]
related_089 = [
 {"href":"/shoes-packaging.html","title":"Shoes Packaging: Rigid Shoeboxes for Premium Footwear"},
 {"href":"/top-10-shoe-box-manufacturers.html","title":"Top 10 Shoe Box Manufacturers: A Buyer's Shortlist"}
]

sections_115 = [
 {"h2":"Four checkpoints, not one",
  "paras":[
   "A custom gift box with a logo is approved in four stages: the artwork file, the logo position on the dieline, the color proof, and the finished signed sample. Each stage catches a different class of error. Skipping one is what turns a good screen design into a bad box.",
   "The artwork file confirms vector quality, color references and minimum line weights. The dieline proof confirms the logo will sit where you expect after the box is wrapped. The color proof confirms how the print or foil reads on the actual paper. The signed sample confirms everything together."
  ],
  "image":{"src":"assets/images/sample-flat-print-rigidluxe.webp","alt":"A flat printed proof sample next to a finished rigid box for comparison.","caption":"Flat print proof sample next to a finished rigid box. Production is confirmed against an approved sample.","ai":False}
 },
 {"h2":"Artwork file checklist",
  "paras":[
   "Send vector logos in AI, PDF or EPS format with fonts outlined. Include Pantone or CMYK color references and note any metallic or spot-color requirements. Raster images should be at least 300 dpi at final print size.",
   "Check that thin lines and small type meet the printer's minimums. A 0.25 mm hairline can fill in or break up on textured paper. If the logo will be embossed or foil-stamped, ask for a separate die-line layer."
  ],
  "table":{"caption":"Artwork requirements for logo production on a rigid gift box.","headers":["Element","Requirement","Why it matters"],"rows":[
   ["Logo file","Vector, fonts outlined","Scales cleanly to die size without pixelation"],
   ["Color reference","Pantone or CMYK values","Controls how the factory mixes ink or chooses foil"],
   ["Minimum line weight","≥ 0.25 mm for print; ≥ 0.35 mm for foil/emboss","Prevents fill-in or weak edges"],
   ["Dieline layer","Separate layer showing logo position","Prevents centering errors after wrapping"]
  ]}
 },
 {"h2":"Dieline, color proof and signed sample",
  "paras":[
   "The dieline proof is a flat drawing of the box net with the logo position marked. Check it against the actual box size, not the render. A logo that looks centered on screen can drift once the paper wraps around the corner.",
   "The color proof is made on the production wrap paper. It is the only way to see how ink, foil or lamination interact with the paper texture. Approve it in writing with the paper batch noted. The signed sample is the production reference. Keep it sealed and labeled with the artwork version, date and any exceptions."
  ],
  "cta":{"text":"Request a logo sample approval plan","href":"/quote.html#rfq-form"}
 },
 {"h2":"What to record in your approval log",
  "paras":[
   "Keep one record per order. Note the artwork file name and version, the approved dieline date, the color proof paper batch, and the signed sample ID. If production drifts, this log is the reference that gets you back on target.",
   "Send the approval log to the factory before mass production starts. A factory that knows exactly which sample to match is far less likely to produce a mismatch."
   ],
  "list":["Artwork file name and version number","Approved dieline with logo position and dimensions","Color proof signed off with paper batch","Finished signed sample with date and exceptions noted"],
  "list_ordered":False
 }
]
faqs_115 = [
 ["Can I approve a logo box by photo only?","A photo is useful for a quick check, but color, texture, depth and fit need a physical sample. Always sign a finished sample before production."],
 ["What if the logo wraps around a corner?","Mark the wrap point on the dieline and ask for a folded proof. Logos that cross corners need extra clearance so they do not distort."],
 ["Who keeps the signed sample?","Both you and the factory should keep a sealed, labeled sample. The factory sample is the production target; your sample is the receipt."]
]
links_115 = [
 {"href":"/custom-printing.html","anchor":"custom printing"},
 {"href":"/custom-box-samples.html","anchor":"custom box samples"},
 {"href":"/sampling-and-production-approval.html","anchor":"sample approval"},
 {"href":"/quote.html","anchor":"Request a quote"}
]
related_115 = [
 {"href":"/custom-printing.html","title":"Custom Printing: Artwork, Color and Finish"},
 {"href":"/custom-box-samples.html","title":"Custom Box Samples: Structure, Finish, Insert, Approval"}
]

for a in batch['articles']:
    iid = a['id']
    a['meta_desc'] = meta_desc[iid]
    a['summary'] = summary[iid]
    if iid == '154':
        a['sections'] = sections_154; a['faqs'] = faqs_154; a['links'] = links_154; a['related'] = related_154
    if iid == '089':
        a['sections'] = sections_089; a['faqs'] = faqs_089; a['links'] = links_089; a['related'] = related_089
    if iid == '115':
        a['sections'] = sections_115; a['faqs'] = faqs_115; a['links'] = links_115; a['related'] = related_115

Path('batch-2026-12-28.json').write_text(json.dumps(batch, ensure_ascii=False, indent=1), encoding='utf-8')
print('enriched Day 2 batch')
