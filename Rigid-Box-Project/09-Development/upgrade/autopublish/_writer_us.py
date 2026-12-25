#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Writer for the RigidLuxe US keyword campaign (phase 1: 24 articles / 8 days).

Plan:     upgrade/autopublish/rigidluxe-us-24-plan.json  (Semrush US, volume>=100, KD<=20)
Progress: upgrade/autopublish/rigidluxe-us-24-progress.json
Batch:    upgrade/_auto_batches/batch-YYYY-MM-DD.json

Usage:
    python upgrade/autopublish/_writer_us.py            # today's (Beijing) batch
    python upgrade/autopublish/_writer_us.py 3          # explicit day number (1-8)
    python upgrade/autopublish/_writer_us.py 3 182      # explicit day + force substitute id 182
"""
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # 09-Development
UPG = ROOT / "upgrade"
AUTO_DIR = UPG / "autopublish"
BATCH_DIR = UPG / "_auto_batches"
PLAN_PATH = AUTO_DIR / "rigidluxe-us-24-plan.json"
PROGRESS_PATH = AUTO_DIR / "rigidluxe-us-24-progress.json"
OLD_PLAN_PATH = AUTO_DIR / "rigidluxe-40day-plan.json"
ARCHIVE_DIR = AUTO_DIR / "archive"

BJ = timezone(timedelta(hours=8))
START_DATE = datetime(2026, 12, 26, tzinfo=BJ).date()  # Day 1, 09:00 Beijing

# keyword -> paragraph scaffold, keyed by 3-digit appendix number
# Direct answer is 40-70 words; every claim is structural/verifiable, no invented numbers.
ANSWER = {
 "061": "Pick embossing when the logo must catch light and feel raised; pick debossing when it must read as a recessed, quiet mark. Both are made in the same die-cutting step on a wrapped rigid box, and both cost the same die. The real choice depends on logo weight, wrap paper texture and whether the box will be viewed at an angle.",
 "189": "A jewelry box insert works only when each piece has its own controlled space. Ring slots need a cut that grips the band without crushing it, stud holes must match the post diameter, and chain fixing points need a channel that stops the chain sliding into one corner. Measure the jewelry first, then cut the insert.",
 "021": "Collapsible rigid boxes pay off when storage and freight volume matter more than a one-second unboxing. Flat-packed, the same box ships at roughly one-third of its assembled height, so more units fit per carton and per container. The trade is assembly time and a slightly softer hinge line, which must be tested before you commit.",
 "154": "Greyboard is specified by grammage, measured thickness and stiffness, and the three do not map one-to-one. A 1,200 gsm board can measure 1.8 mm or 2.5 mm depending on density and finish. Send your box maker the caliper you want in millimeters and the load the board must carry, not the gsm alone.",
 "089": "Shoe box dimensions come from the shoe, not from a size chart. Measure the shoe in the orientation it will sit in the box, add tissue and dust-bag allowance, then add board thickness on every side. A men's size 10 runner and a size 10 heel need different boxes even though the size label matches.",
 "115": "A custom gift box with a logo is approved in four checkpoints: artwork file, logo position on the dieline, color proof, and the finished signed sample. Skipping the third or fourth checkpoint is what produces boxes that look right on screen and wrong in the hand. Approve each in writing before production.",
 "174": "Spot UV works best when the artwork is built for it. Keep the spot layer a separate vector, give it at least 0.5 mm of space from thin rules and small type, and ask for a proof on the actual wrap paper. Lines thinner than 0.25 mm fill in, and light spot UV on dark stock barely shows.",
 "192": "Perfume bottle capacity does not give you box dimensions. A 50 ml bottle and another 50 ml bottle can differ by 20 mm in height once the cap and shoulder are counted. Measure the bottle at the cap, the shoulder and the base, then add clearance for the insert.",
 "118": "Compare three rigid box quotes only after you normalize them. The same box quoted by three factories can hide differences in board grammage, wrap paper, insert type, magnetic strength, tooling cost and freight terms. Put all three on one line-item sheet before you compare the totals.",
 "066": "Blind embossing raises a logo with no foil and no ink, so the relief itself has to carry the mark. Proof it on the actual wrap paper at the actual depth. Shallow dies look flat on textured stock, and deep dies on thin paper can crack the surface fibres from the back.",
 "186": "Packaging foam is not one product. EVA, PE and PU foam differ in density, hardness, recovery and cut accuracy, and the right one depends on what the box has to protect. Build a selection table from weight, contact area and how the customer takes the product out, then test a cut sample.",
 "151": "Minimalist packaging is not the cheapest option and not the emptiest. On a simple rigid box, spend on the paper texture and the white space, then on one finishing step. A good wrap paper with a single blind deboss usually looks more expensive than three competing finishes applied to save face.",
 "164": "Foil stamping on textured paper is decided by coverage, not by the foil brand. Deeply textured wrap, rough uncoated stock and heavy emboss all break the foil edge and leave pinholes. Proof on the production paper, then judge release, edge sharpness and adhesion after a rub test.",
 "196": "A hat box has to hold two things at once: the crown needs headroom so it does not flatten, and the brim needs a channel so it does not fold. Measure crown height, brim diameter and band position, then place support in the gap. Soft hats and structured hats need different inner blocks.",
 "159": "Paper thickness is quoted in three different units, and they are not interchangeable. GSM is weight per square meter, caliper is thickness in millimeters or points, and bulk is the ratio between them. The same 300 gsm stock can be 0.30 mm or 0.45 mm depending on fiber and density, so read the chart, not the gsm alone.",
 "067": "Blind debossing works when the die is built for the letterforms, not just the logo shape. Fine letters need a shallower cut, wider spacing and a paper that can take a crease without cracking. Check the die cavity depth, the letter spacing and the wrap-paper score line on a proof before production.",
 "193": "The most efficient jewelry packaging idea is one outer box with several insert options. A single wrapped rigid box can carry a ring, studs, a necklace or a bracelet depending on which foam or velvet tray is fitted. That cuts inventory variants and keeps the shelf look consistent across the collection.",
 "132": "A magnetic closure box is only as good as its closing feel. Before production, test lid lift, magnet pull, side alignment and the gap after the product is loaded. A box that closes empty can pop open when the product adds weight to the lid, so the check must be done with the real contents inside.",
 "171": "Soft touch lamination feels premium and scuffs easily. On dark boxes every finger mark and every rub by another box shows. Run a scuff test on the actual finish: rub with a clean cloth, a cardboard edge and a thumb, then judge both the mark and how easily it wipes clean.",
 "187": "EVA foam is a closed-cell, resilient foam chosen for cut inserts because it holds a clean shape and recovers after compression. For box inserts, buyers compare density, hardness and cut accuracy. Denser foam supports heavier products; softer foam grips lighter ones. Request a cut sample before approving the tray.",
 "100": "High-end packaging is a sequence, not a material. The buyer opens the lid, sees the product, lifts it out, and puts it back. Each step is a design decision: lid lift, insert grip, finger access and the restore. Design the sequence first, then pick the box and finish that support it.",
 "172": "Matte lamination and gloss lamination are compared on the same printed proof, not on two different files. Run the same artwork with both finishes, then judge reflection, dark-area detail and color shift. Matte deepens color and hides fingerprints; gloss lifts contrast but shows every mark.",
 "145": "Box style should follow the opening, not the budget. A two-piece box lifts, a magnetic box opens like a book, a drawer box slides, and a collapsible box folds flat. Match the opening to how the customer will first see the product, then compare material use and display angle for each style.",
 "179": "A custom foam insert starts with the product drawing, not with a foam block. Send the drawing, the critical dimensions and the way the product will be taken out. The insert is then cut, test-fitted and approved. Slots, finger holes and clearance are checked on the sample, not on the drawing.",
}

# keyword -> concrete, checkable steps for the "how to check" section
STEPS = {
 "061": ["Print one sample with the logo embossed and one with it debossed on the same paper.",
         "Look at both under raking light and at a 45-degree angle, then straight on.",
         "Check the back of the wrap for bruising and check fine strokes for fill-in.",
         "Approve the version whose relief survives all three viewing angles."],
 "189": ["Measure the ring band, stud post and chain link with calipers.",
         "Cut a test insert and fit the actual jewelry, not a stand-in of similar size.",
         "Lift the box and turn it over to confirm nothing falls out of its slot.",
         "Approve the insert only after the pieces sit and release without force."],
 "021": ["Compare the assembled volume with the flat-packed volume for your box size.",
         "Weigh the assembly time per box on the line, not at a desk.",
         "Check the hinge line after ten open-and-close cycles.",
         "Decide from storage cost, freight cost and assembly cost together."],
 "154": ["Ask for the measured caliper in millimeters, not only the gsm.",
         "Check a cut edge of the board under a loupe for voids and delamination.",
         "Press a corner and a flat panel to compare stiffness.",
         "Include thickness tolerance and stiffness in the purchase order."],
 "089": ["Measure the shoe in the orientation it will sit in the box.",
         "Add tissue, dust bag and a small air gap on every side.",
         "Add board and wrap thickness to get the outer size.",
         "Test the finished box with the shoe inserted, then lift and shake."],
 "115": ["Send a vector logo file with the color reference and the required position.",
         "Approve a dieline proof that shows the logo position on the wrap.",
         "Approve a color proof or a printed sample on the production stock.",
         "Sign the finished sample and keep it as the production reference."],
 "174": ["Keep the spot UV artwork on its own layer, as vector shapes.",
         "Set a minimum gap between the spot area and any thin rule or small type.",
         "Ask for a proof on the actual wrap paper, not on plain stock.",
         "Check registration against the printed art before production."],
 "192": ["Measure the bottle at the base, the shoulder and the cap top.",
         "Measure the cap and shoulder diameters separately from the body.",
         "Add clearance on all sides for the insert and for the lift-out.",
         "Test the bottle in a cut insert before approving the box."],
 "118": ["Put the same dimensions, board, paper and insert on every quote request.",
         "List tooling, sampling, shipping and payment terms separately.",
         "Normalize each quote to the same quantity and the same Incoterm.",
         "Compare the totals only after every line item matches."],
 "066": ["Proof the die on the actual wrap paper at the production depth.",
         "Check the raised height with a light from the side, not from above.",
         "Look at the back of the wrap for bruising or fibre cracking.",
         "Rub the relief lightly to confirm the fibre holds."],
 "186": ["List the product weight, contact area and the way it is lifted out.",
         "Match each foam type to those three needs, not to price alone.",
         "Order a cut sample of the leading candidate in the real box.",
         "Test drop, shake and lift-out before approving the tray."],
 "151": ["Choose the wrap paper texture before choosing a finish.",
         "Keep one finishing step and remove the competing ones.",
         "Check the white space on the dieline, not only on screen.",
         "Proof the single finish on the production paper."],
 "164": ["Send the production wrap paper and the foil color reference.",
         "Proof the foil on the textured paper at the production temperature.",
         "Check edge sharpness and pinholes under a loupe.",
         "Run a rub test and a tape test to confirm adhesion."],
 "196": ["Measure the crown height and the brim diameter separately.",
         "Set the crown clearance and the brim channel in the dieline.",
         "Place support where the hat bears weight, not at random.",
         "Fit the actual hat before approving the box."],
 "159": ["Read the caliper in millimeters or points, not the gsm.",
         "Check the bulk ratio for the stock on the mill data sheet.",
         "Do not convert gsm to thickness with a fixed factor.",
         "Confirm the thickness with a caliper on the delivered sheet."],
 "067": ["Set the die cavity depth for the letter weight, not for the logo block.",
         "Widen tight letter spacing slightly before cutting the die.",
         "Proof the lettering on the actual wrap paper.",
         "Check that the wrap score line does not crack over the deboss."],
 "193": ["Choose one outer box size that covers the collection.",
         "Design one insert per jewelry type for that box.",
         "Compare the stock count of one box plus several inserts with several boxes.",
         "Check the shelf look with the inserts swapped in and out."],
 "132": ["Close the empty box and note the lid lift and the magnet pull.",
         "Load the actual product and repeat the close.",
         "Turn the box over and tap it to see if the lid stays shut.",
         "Check side alignment and the gap after loading."],
 "171": ["Rub a clean cloth across the finished panel and note whether a mark appears.",
         "Rub a cardboard edge to simulate box-to-box transport contact.",
         "Check how easily the mark wipes off with a dry cloth.",
         "Repeat on a gloss sample to compare the trade-off."],
 "187": ["Ask for the foam density and hardness for the candidate sheet.",
         "Cut a test slot and check the edge for crumbling or tearing.",
         "Fit the product and lift it out three times.",
         "Approve the foam only after the lift-out feels right in the real box."],
 "100": ["List the four moments: lid open, product seen, product lifted, product returned.",
         "Check the lid lift or hinge action at each moment.",
         "Make sure a finger can reach the product without forcing.",
         "Confirm the product can be put back without folding the insert."],
 "172": ["Print the same artwork twice, one matte and one gloss.",
         "Compare reflection under the same light at the same angle.",
         "Check dark areas for detail loss and color shift.",
         "Approve the finish that matches the brand, not the brightest sample."],
 "145": ["Rank the styles by how the customer first sees the product.",
         "Compare material use and board thickness for each style.",
         "Check the display angle when the box is opened.",
         "Choose the style whose opening is easiest to repeat."],
 "179": ["Send the product drawing with the critical dimensions marked.",
         "Mark the cut slots, finger positions and clearance requirements.",
         "Ask for a test fit sample, not only a drawing approval.",
         "Approve the insert only after the product loads and releases cleanly."],
}

# substitute pool: 4 qualified words from the document, used only on conflict
SUB_FALLBACK = {
 "157": {"keyword": "chipboard vs cardboard", "volume": 170, "kd": 0,
         "h1": "Chipboard vs Cardboard: Cut Edges and Where Each Belongs",
         "slug": "chipboard-vs-cardboard-cut-edges.html"},
 "162": {"keyword": "specialty paper", "volume": 720, "kd": 18,
         "h1": "Specialty Paper: Fold Tests Before It Wraps a Rigid Box",
         "slug": "specialty-paper-fold-test-rigid-box.html"},
 "200": {"keyword": "how to measure a box", "volume": 2400, "kd": 9,
         "h1": "How to Measure a Box: Inside, Outside and Insert Clearance",
         "slug": "how-to-measure-a-box-clearance.html"},
 "183": {"keyword": "custom box inserts", "volume": 320, "kd": 12,
         "h1": "Custom Box Inserts: Paper, Blister and Foam Cost Comparison",
         "slug": "custom-box-inserts-cost-comparison.html"},
}

AI_HERO_STYLE = ("A clean studio product photograph of a single custom rigid box for a packaging "
                 "manufacturer's article. Soft diffused light, plain light gray background, no text, "
                 "no logo, no watermark, no people, no brand marks. 16:9 composition, the box is the "
                 "only subject and fully visible.")
CLUSTER_HERO = {
 "061": "two rigid boxes side by side, one with a raised embossed logo and one with a recessed debossed logo, close-up on the surface.",
 "189": "an open jewelry box with a dark foam insert holding rings, studs and a chain, slots visible.",
 "021": "a collapsible rigid box shown flat-packed next to the same box assembled, on a light surface.",
 "154": "stacked sheets of greyboard of different thicknesses with a caliper beside them.",
 "089": "a shoebox with a shoe lifted above it, fit and clearance visible.",
 "115": "a rigid gift box with a debossed logo pattern and a printed proof sheet beside it.",
 "174": "a dark rigid box with a spot-UV glossy logo catching light, close-up.",
 "192": "a perfume bottle next to a fitted rigid box with an insert, cap and shoulder visible.",
 "118": "three rigid box samples of the same size stacked on a table with a quote sheet.",
 "066": "a rigid box lid with a blind embossed raised logo, raking light across the surface.",
 "186": "three foam insert samples in different textures and colors, EVA, PE and PU, in a rigid box.",
 "151": "a minimalist rigid box with textured paper and a single blind deboss, mostly empty surface.",
 "164": "a foil stamped logo on a textured rigid box, close-up on the foil edge.",
 "196": "a round hat box with a hat fitted inside, crown clearance and brim support visible.",
 "159": "paper swatches of different calipers stacked with a thickness gauge.",
 "067": "a rigid box with fine blind debossed lettering, close-up on the letterforms.",
 "193": "three jewelry packaging boxes with different inserts, ring, studs and necklace, arranged together.",
 "132": "a custom magnetic box half open, magnets at the lid edge visible.",
 "171": "a dark soft-touch rigid box with a fingerprint and a scuff mark visible in raking light.",
 "187": "a sheet of EVA foam foam insert with a cut slot, and a product shape next to it.",
 "100": "a premium rigid box lid lifted, with an insert holding a product, unboxing view.",
 "172": "two identical printed box lids, one matte and one gloss, with reflection difference visible.",
 "145": "four rigid box styles side by side: two-piece, magnetic, drawer and collapsible.",
 "179": "a custom foam insert with cut slots and finger positions beside a product drawing.",
}

GENERIC_TABLE_HEADER = ["Point", "What to check", "Why it matters"]
GENERIC_TABLE_ROWS = [
    ["Board", "Greyboard grammage and measured thickness", "Controls stiffness and print flatness"],
    ["Wrap", "Paper texture and grain direction", "Controls fold sharpness and finish"],
    ["Insert", "Foam type and cut accuracy", "Controls protection and lift-out"],
    ["Finish", "Lamination or coating type", "Controls wear and mark resistance"],
    ["Content", "Product weight and fit", "Decides insert and lid geometry"],
]


def _beijing_now():
    return datetime.now(BJ)


def _today_beijing():
    return _beijing_now().date()


def _day_from_date(d):
    """Day 1 = 2026-12-26 (Beijing). Clamp to 1..8."""
    return max(1, min(8, (d - START_DATE).days + 1))


def _read_json(path, default=None):
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return default


def _read_plan():
    return _read_json(PLAN_PATH, {})


def _read_progress():
    p = _read_json(PROGRESS_PATH, None)
    if p:
        return p
    return {
        "site": "https://rigidluxe.com", "plan_file": str(PLAN_PATH.relative_to(ROOT)).replace("\\", "/"),
        "total_target": 24, "per_day": 3, "last_completed_day": 0,
        "published_count": 0, "remaining_count": 24, "last_run_at": None,
        "history": [], "created_at": _beijing_now().isoformat(timespec="minutes"),
    }


def archive_old_plan():
    """Stop the old 40-day / 120-article schedule but keep it for the record."""
    ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
    moved = []
    for name in ("rigidluxe-40day-plan.json", "rigidluxe-40day-progress.json"):
        src = AUTO_DIR / name
        if src.exists():
            dst = ARCHIVE_DIR / name
            if dst.exists():
                dst = ARCHIVE_DIR / (src.stem + "-archived-2026-12-25" + src.suffix)
            src.replace(dst)
            moved.append(name)
    return moved


def _pick(item):
    """Return a payload dict for one plan item."""
    iid = str(item["id"])
    return {
        "id": iid,
        "slug": item["slug"],
        "day": item["day"],
        "keyword": item["keyword"],
        "volume": item["volume"],
        "kd": item["kd"],
        "cluster": item.get("link_code", ""),
        "cluster_code": item.get("link_code", ""),
        "primary_link": item.get("primary_link", "/rigid-boxes.html"),
        "related_links": item.get("related_links", []),
        "title": item.get("meta_title") or item.get("title", ""),
        "h1": item.get("h1") or item.get("title", ""),
        "meta_desc": "",
        "summary": "",
        "read_time": "7 min read",
        "hero_image": f"assets/images/auto/{item['slug'].replace('.html', '')}-hero.webp",
        "hero_alt": f"{item.get('h1', item.get('title', ''))} — custom rigid box reference",
        "hero_caption": "AI-generated illustration of the box structure discussed in this guide.",
        "ai_hero": True,
        "hero_prompt": f"{AI_HERO_STYLE} Show {CLUSTER_HERO.get(iid, 'an elegant custom rigid gift box')}",
        "direct_answer": ANSWER.get(iid, ""),
        "steps": STEPS.get(iid, []),
        "sections": [],
        "faqs": [],
        "links": [],
        "related": [],
        "cta_title": f"Ready to specify {item['keyword']}?",
        "cta_copy": "Send your product size, quantity, finish and destination. We reply with the next practical step.",
    }


def plan_today(day=None):
    if day is None:
        day = _day_from_date(_today_beijing())
    plan = _read_plan()
    items = [it for it in plan.get("items", []) if it.get("day") == day]
    return day, items


def pick_topics(day=None):
    """Return (day, todo_items). todo = items not yet verified."""
    day, items = plan_today(day)
    if not items:
        return day, []
    prog = _read_progress()
    done = {str(h.get("id")) for h in prog.get("history", [])
            if h.get("status") in ("published", "verified")}
    todo = [it for it in items if str(it["id"]) not in done]
    return day, todo


def write_batch(day=None, force_sub=None):
    day, todo = pick_topics(day)
    if not todo:
        print(f"Day {day}: no topics left (all verified or plan exhausted)")
        return None
    BATCH_DIR.mkdir(parents=True, exist_ok=True)
    now = _beijing_now()
    fname = BATCH_DIR / f"batch-{now.date().isoformat()}.json"
    articles = [_pick(it) for it in todo]
    if force_sub:
        sub = SUB_FALLBACK.get(str(force_sub))
        if sub:
            articles = articles[:-1] + [{
                "id": str(force_sub), "slug": sub["slug"], "day": day, "keyword": sub["keyword"],
                "volume": sub["volume"], "kd": sub["kd"], "cluster": "substitute",
                "primary_link": "/rigid-boxes.html", "related_links": [],
                "title": sub["h1"] + " | RigidLuxe", "h1": sub["h1"], "meta_desc": "", "summary": "",
                "read_time": "7 min read",
                "hero_image": f"assets/images/auto/{sub['slug'].replace('.html', '')}-hero.webp",
                "hero_alt": sub["h1"], "hero_caption": "AI-generated illustration of the box structure discussed in this guide.",
                "ai_hero": True, "hero_prompt": AI_HERO_STYLE + " Show a custom rigid box sample on a light background.",
                "direct_answer": "", "steps": [], "sections": [], "faqs": [], "links": [], "related": [],
                "cta_title": "Ready to specify your box?", "cta_copy": "Send your size, quantity, finish and destination.",
            }]
    batch = {
        "date": now.date().isoformat(), "beijing_time": now.isoformat(timespec="minutes"),
        "day": day, "articles": articles,
    }
    fname.write_text(json.dumps(batch, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {fname} with {len(articles)} articles")
    for a in articles:
        print("  ", a["id"], a["slug"], "|", a["keyword"], "| vol", a["volume"], "KD", a["kd"])
    return str(fname)


if __name__ == "__main__":
    _day = None
    _sub = None
    if len(sys.argv) > 1:
        try:
            _day = int(sys.argv[1])
        except ValueError:
            _day = None
    if len(sys.argv) > 2:
        _sub = sys.argv[2]
    write_batch(_day, _sub)
