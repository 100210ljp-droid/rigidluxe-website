#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
from pathlib import Path

BATCH = Path('batch-2026-12-31.json')
batch = json.loads(BATCH.read_text(encoding='utf-8'))

meta_desc = {
    '164': 'Foil stamping on textured paper needs coverage proofing. Test the same paper texture, check edge pinholes and run a tape/rub adhesion test.',
    '196': 'Hat boxes must protect crown height and brim width. Measure crown, brim and band, add support blocks, and fit the actual hat before approving the dieline.',
    '159': 'GSM, caliper and points measure different things. Use a paper thickness chart by bulk ratio; do not convert grammage to thickness with a fixed rule.',
}

summary = {
    '164': 'How to proof foil stamping coverage on textured wrap paper, avoid pinholes and check adhesion before approving the production run.',
    '196': 'A measurement guide for round hat boxes: crown clearance, brim channel, support blocks and the pre-approval fit check.',
    '159': 'How to read GSM, caliper and points for rigid box wrap paper, with conversion examples and a printable thickness chart.',
}

sections_164 = [
  {
    'h2': 'Why texture breaks a foil edge',
    'paras': [
      'Foil stamping presses a metallic or pigment layer onto the wrap paper with heat and pressure. On a smooth coated stock the foil spreads evenly and the edge stays sharp. On a textured paper the peaks of the texture touch the die first and the valleys stay uncovered. The result is a dotted edge and pinholes inside solid foil areas.',
      'The same foil and the same machine can pass on one paper and fail on another. That is why the proof must use the production paper, not a substitute. We run foil stamping on a sample swatch from the same mill roll that will wrap the production run. If you are choosing between finishes, our hot foil stamping guide explains how foil, paper and embossing interact.',
    ],
    'image': {
      'src': 'assets/images/finish-hot-foil-stamping.webp',
      'alt': 'Close-up of a hot foil stamped logo on a rigid box lid with crisp edges.',
      'caption': 'Hot foil on a smooth wrap gives the cleanest edge. Texture changes the rules.',
      'ai': False,
    },
  },
  {
    'h2': 'Coverage check: three things to look at under a loupe',
    'paras': [
      'Bring the proof to a 10x loupe or a phone macro lens. You are checking three defects that are invisible at arm length: pinholes inside solid foil, ragged edges where the texture broke the line, and haloing where pressure pushed foil beyond the artwork.',
      'Pinholes mean the texture is too deep for the foil grade or the temperature is too low. Ragged edges mean the die cannot seat flat across the texture peaks. Haloing means pressure is too high for the paper. None of these is fixed by simply changing foil color.',
    ],
    'table': {
      'caption': 'What the loupe tells you about foil coverage on textured paper.',
      'headers': ['Defect', 'Most likely cause', 'Fix to try first'],
      'rows': [
        ['Pinholes in solid areas', 'Texture valleys are deeper than foil reach', 'Use a heavier foil or choose a flatter paper'],
        ['Foil edge looks serrated', 'Die sits on texture peaks only', 'Increase temperature or reduce impression pressure'],
        ['Foil halo around artwork', 'Pressure too high or paper too soft', 'Reduce pressure and check die registration'],
        ['Foil lifts at corners', 'Adhesion failed on high spots', 'Slow the stamping speed and increase dwell time'],
      ],
    },
    'cta': {'text': 'Send your wrap paper for a foil coverage proof', 'href': '/quote.html#rfq-form'},
  },
  {
    'h2': 'Adhesion tests you can repeat on the sample',
    'paras': [
      'A foil proof that looks good can still fail in transit if the bond is weak. We run two simple tests on the sample: a rub test and a tape test. The rub test uses a soft cloth and fifty back-and-forth strokes over the foil area. The tape test presses a standard adhesive tape onto the foil and pulls it away at a consistent angle.',
      'If either test lifts visible foil, the combination of foil, paper and temperature is not production-ready. Record the foil lot number, paper batch, temperature and dwell time so the next proof changes only one variable at a time.',
    ],
    'list': [
      'Run the rub test on the same face that will face outward on the shelf.',
      'Run the tape test at room temperature and again after 30 minutes in a 40 °C environment.',
      'Check curved edges and corners, not just flat centers.',
      'Photograph the tested area and keep it with the approved sample.',
    ],
    'list_ordered': False,
  },
  {
    'h2': 'What to put in the RFQ so coverage is not a surprise',
    'paras': [
      'The fastest way to get a useful quote is to send the wrap paper name or a physical swatch, the foil color reference, the artwork file and the area to be covered. If the wrap is textured, note the texture depth or brand so the factory can choose a foil grade and temperature window before the first proof.',
      'If you also need blind embossing or spot UV on the same box, tell the supplier the order of operations. Foil is usually stamped before embossing and before most spot UV, but some papers need foil after embossing to avoid flattening the texture.',
    ],
  },
]

sections_196 = [
  {
    'h2': 'The three measurements that define a hat box',
    'paras': [
      'A hat box has to fit the crown, the brim and the transition between them. Measure crown height from the inside band to the top of the crown, brim diameter across the widest part of the brim, and band diameter where the hat sits. These three numbers set the inside clearance, not the outside box size.',
      'Do not use the labeled hat size alone. A size 7 fedora and a size 7 baseball cap have very different crown shapes. Always build the dieline from a physical sample of the actual hat, including any trims, feathers or pins that stay on the product.',
    ],
  },
  {
    'h2': 'Crown clearance, brim channel and support blocks',
    'paras': [
      'The crown needs at least 20 mm (0.8 in) of vertical clearance above the highest point so the crown does not press against the lid. The brim needs a flat landing area that is wider than the brim itself so the brim does not curl at the edge. Between the crown and the brim, place a support ring or small blocks that carry the hat weight on the band, not on the crown fabric.',
      'Soft hats need more support because the crown can deform under its own weight. Structured hats need more crown clearance because any contact flattens the shape. The table below gives starting clearances in millimeters and inches for common hat styles.',
    ],
    'table': {
      'caption': 'Starting inside clearances for round rigid hat boxes. All values are minimum; add extra for trims or shipping inserts.',
      'headers': ['Hat style', 'Crown clearance', 'Brim landing width', 'Support type'],
      'rows': [
        ['Structured fedora / trilby', '25 mm / 1.0 in', 'Brim + 15 mm', 'Ring support at band'],
        ['Soft wool felt hat', '30 mm / 1.2 in', 'Brim + 20 mm', 'Cradle + ring support'],
        ['Wide-brim sun hat', '25 mm / 1.0 in', 'Brim + 25 mm', 'Wide rim support'],
        ['Flat cap / unstructured', '20 mm / 0.8 in', 'Brim + 10 mm', 'Foam base pad'],
        ['Bucket hat', '25 mm / 1.0 in', 'Brim + 15 mm', 'Contoured foam insert'],
      ],
    },
    'cta': {'text': 'Request a hat box dieline from your measurements', 'href': '/quote.html#rfq-form'},
  },
  {
    'h2': 'A fit-check you can repeat with the real product',
    'paras': [
      'Before approving the box, place the hat in the sample and close the lid. Rotate the box 90 degrees and open it again. The hat should return to the same position and show no new creases. If the brim shifts or the crown touches the lid, the dieline needs more clearance or a different support layout.',
      'For shipping, add a soft tissue wrap or non-woven pouch between the hat and the box wall. The box protects against crush; the inner wrap protects against surface rub. A rigid box without inner wrap can still scuff the brim during transit.',
    ],
    'list': [
      'Measure the actual hat, not the label size.',
      'Add crown clearance first; a lid that touches the crown is the most common failure.',
      'Support the hat on the band, not on the crown.',
      'Check the fit after rotating the closed box.',
      'Approve a finished sample with the shipping wrap inside.',
    ],
    'list_ordered': False,
  },
  {
    'h2': 'Round boxes vs square boxes for hats',
    'paras': [
      'A round box follows the brim shape and uses space efficiently. A square box is easier to palletize and often costs less to ship because cartons stack with no lost volume. If retail display matters, round hat boxes read as premium. If e-commerce shipping matters, a square or octagonal box may reduce freight cost.',
      'Round rigid boxes need a separate lid and base with a precise fit. We cover the construction points in our round rigid boxes guide. If you are unsure which shape fits your distribution, send the hat dimensions and destination and we can compare both.',
    ],
  },
]

sections_159 = [
  {
    'h2': 'GSM, caliper and bulk: the three paper numbers',
    'paras': [
      'GSM is grams per square meter. It tells you how much the paper weighs, not how thick it is. Caliper is the measured thickness, usually in millimeters or points, where one point equals 0.001 inch or about 0.0254 mm. Bulk is the ratio of thickness to grammage, in cubic centimeters per gram.',
      'Two papers can share the same GSM and have very different calipers. A dense coated stock has low bulk and feels thin for its weight. A fluffy uncoated stock has high bulk and feels thick for its weight. That is why a paper thickness chart that only lists GSM is misleading for rigid box wrapping.',
    ],
  },
  {
    'h2': 'A paper thickness chart with real conversion examples',
    'paras': [
      'Use the table below as a quick reference, but always ask the mill for the caliper of the exact batch. The ranges are typical; specialty papers can fall outside them. For rigid boxes, the wrap paper usually ranges from 120 gsm to 350 gsm, with calipers from 0.12 mm to 0.45 mm.',
    ],
    'table': {
      'caption': 'Paper thickness chart: GSM, typical caliper and bulk. Caliper is measured, not calculated from GSM.',
      'headers': ['GSM (g/m²)', 'Typical caliper (mm)', 'Typical caliper (pt)', 'Bulk (cm³/g)', 'Common use'],
      'rows': [
        ['120', '0.12–0.16', '5–6', '1.0–1.3', 'Tissue, lightweight wrap'],
        ['157', '0.16–0.20', '6–8', '1.0–1.3', 'Standard art paper wrap'],
        ['200', '0.22–0.28', '9–11', '1.1–1.4', 'Premium coated wrap'],
        ['250', '0.28–0.35', '11–14', '1.1–1.4', 'Heavy art / soft-touch wrap'],
        ['300', '0.30–0.42', '12–17', '1.0–1.4', 'Card-like wrap, covers'],
        ['350', '0.38–0.50', '15–20', '1.1–1.4', 'Thick cover stock'],
      ],
    },
    'image': {
      'src': 'assets/images/paperboard-board-samples.webp',
      'alt': 'Stacked paperboard samples showing different thicknesses and textures.',
      'caption': 'Paperboard samples of different calipers. Caliper must be measured, not guessed from GSM.',
      'ai': False,
    },
    'cta': {'text': 'Request a material sample pack with caliper specs', 'href': '/quote.html#rfq-form'},
  },
  {
    'h2': 'How to use caliper when you design a rigid box',
    'paras': [
      'For a rigid box, the board thickness sets the structure and the wrap thickness sets the outside dimensions. If you need an inside dimension of 100 mm and the greyboard is 2.0 mm thick, the outside dimension is roughly 104 mm plus twice the wrap caliper. A 0.3 mm wrap adds another 0.6 mm, so the final outside size is about 104.6 mm.',
      'That small difference matters when the box has to fit a shelf, a shipper carton or an insert. Always ask for inside dimensions, outside dimensions and material thicknesses as three separate lines on the dieline. Do not let the supplier quote only one of them.',
    ],
    'list': [
      'Inside dimension = product clearance.',
      'Outside dimension = shipping carton and shelf fit.',
      'Board thickness = structural stiffness.',
      'Wrap caliper = finish and cover thickness.',
      'Glue layer = small but real; ask for tolerance.',
    ],
    'list_ordered': False,
  },
  {
    'h2': 'Why gsm-to-mm calculators often fail',
    'paras': [
      'Online calculators that convert GSM to millimeters assume a fixed bulk. That works for one paper type at one mill and fails everywhere else. A 300 gsm linen-textured wrap can be 0.35 mm, while a 300 gsm coated cover can be 0.42 mm. Using the wrong number shifts your outside dimensions by a millimeter or more.',
      'The safest approach is to ask the supplier for the mill data sheet, measure a sample with a micrometer, and build the dieline from the measured caliper. If you want help choosing between wrap stocks, our materials and finishes guide lists the properties we check before recommending a paper.',
    ],
  },
]

faqs_164 = [
  ['Can you foil stamp on very rough textured paper?', 'Yes, but coverage may be limited. Deep textures need heavier foils, higher temperature and slower speed. Expect a more organic edge and test adhesion carefully.'],
  ['Does foil color affect coverage on texture?', 'Metallic foils often hide texture better than pigment foils because they reflect light. Matte pigment foils show pinholes more easily.'],
  ['Should foil be stamped before or after embossing?', 'Usually before embossing, so the emboss does not flatten the foil. Some papers need foil after embossing; the factory decides based on the texture and die.'],
  ['How large a foil area is safe on textured paper?', 'There is no fixed limit, but large solid areas show defects more than thin lines or small logos. Test coverage at the actual artwork size.'],
]

faqs_196 = [
  ['What is the best shape for a hat box?', 'Round boxes match the brim and look premium. Square boxes ship more efficiently. Choose based on display needs and freight cost.'],
  ['How much clearance does a hat crown need?', 'At least 20–30 mm (0.8–1.2 in) above the highest point of the crown, plus extra for trims or shipping wrap.'],
  ['Can a single hat box fit multiple hat sizes?', 'Only if the smaller sizes are padded. It is better to design one dieline per crown shape than to compromise the fit.'],
  ['What insert material is best for hat boxes?', 'Foam or paperboard rings work well. The insert must hold the band and keep the crown from touching the lid.'],
]

faqs_159 = [
  ['Is GSM the same as paper thickness?', 'No. GSM is weight per square meter. Thickness is caliper, measured with a gauge. Two papers with the same GSM can have different thicknesses.'],
  ['How many points is 1 mm?', 'One point is 0.001 inch, which equals 0.0254 mm. So 1 mm is about 39.4 points.'],
  ['Why does the same GSM paper feel different?', 'Bulk varies with fiber density and coating. High-bulk papers feel thicker and softer; low-bulk papers feel thinner and stiffer.'],
  ['What caliper should I specify for a rigid box wrap?', 'Most wraps range from 0.15 mm to 0.45 mm. Choose based on the finish, fold radius and how much the wrap contributes to the outside dimension.'],
]

links_164 = [
  {'href': '/hot-foil-stamping.html', 'anchor': 'hot foil stamping guide'},
  {'href': '/custom-printing.html', 'anchor': 'custom printing'},
  {'href': '/quote.html', 'anchor': 'Request a quote'},
]
links_196 = [
  {'href': '/hats-packaging.html', 'anchor': 'hats packaging'},
  {'href': '/round-rigid-boxes.html', 'anchor': 'round rigid boxes guide'},
  {'href': '/quote.html', 'anchor': 'Request a quote'},
]
links_159 = [
  {'href': '/materials-and-finishes.html', 'anchor': 'materials and finishes guide'},
  {'href': '/materials-library.html', 'anchor': 'materials library'},
  {'href': '/quote.html', 'anchor': 'Request a quote'},
]

related_164 = [
  {'href': '/hot-foil-stamping.html', 'title': 'Hot Foil Stamping for Rigid Boxes'},
  {'href': '/custom-printing.html', 'title': 'Custom Printing Options'},
]
related_196 = [
  {'href': '/hats-packaging.html', 'title': 'Hat and Cap Packaging'},
  {'href': '/round-rigid-boxes.html', 'title': 'Round Rigid Boxes'},
]
related_159 = [
  {'href': '/materials-and-finishes.html', 'title': 'Materials and Finishes'},
  {'href': '/materials-library.html', 'title': 'Materials Library'},
]

for a in batch['articles']:
    iid = a['id']
    a['meta_desc'] = meta_desc[iid]
    a['summary'] = summary[iid]
    a['hero_caption'] = 'AI-generated illustration of the packaging discussed in this guide.'
    if iid == '164':
        a['sections'] = sections_164; a['faqs'] = faqs_164; a['links'] = links_164; a['related'] = related_164
    if iid == '196':
        a['sections'] = sections_196; a['faqs'] = faqs_196; a['links'] = links_196; a['related'] = related_196
    if iid == '159':
        a['sections'] = sections_159; a['faqs'] = faqs_159; a['links'] = links_159; a['related'] = related_159

BATCH.write_text(json.dumps(batch, ensure_ascii=False, indent=1), encoding='utf-8')
for a in batch['articles']:
    print(a['id'], a['slug'], '| sections', len(a['sections']), '| faqs', len(a['faqs']), '| meta', len(a['meta_desc']), '| title', len(a['title']))
