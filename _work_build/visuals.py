"""Project 04: the editorial visual asset register and inspectable production briefs, not fabricated photographs."""
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent/'Rigid-Box-Project'/'08-Images'
DIRS=['01-Homepage','02-Magnetic-Rigid-Boxes','03-Two-Piece-Rigid-Boxes','04-Drawer-Rigid-Boxes','05-Book-Style-Rigid-Boxes','06-Collapsible-Rigid-Boxes','07-Shoulder-Neck-Rigid-Boxes','08-Jewelry-Boxes','09-Cosmetic-Boxes','10-Perfume-Boxes','11-Apparel-Gift-Boxes','12-Materials','13-Finishes','14-Inserts','15-Factory','16-Manufacturing-Process','17-Industry-Applications','18-Infographics','19-Blog-Images','20-Mobile-Images','21-Original-Files','22-Approved-WebP']
ASSETS=[]
def add(identifier, sub, stem, title, alt, context, concept, type_='Concept production brief', source='Not produced; visual commission brief for original imagery', status='Planned / not created', files=None, mobile=None):
    assert stem not in {a['stem'][:-6] for a in ASSETS}
    assert alt and not any(x in stem for x in ['logo-','brandname-'])
    ASSETS.append(dict(id=identifier,sub=sub,stem=stem+'.webp',title=title,alt=alt,context=context,concept=concept,type=type_,source=source,status=status,files=files or ('1920×900' if identifier=='H01' else '1600×1200'),mobile=mobile or '',license='To be documented',evidence='Creative visual, not verified product or factory evidence'))

def family(prefix, sub, slugs, kind, contents):
    for i,(stem,alt,concept) in enumerate(contents,1):
        item_id = ('X' if prefix=='C' and i>3 else 'CC' if prefix=='C' else 'C0'+str(i) if prefix=='M' else prefix) + str(i).zfill(2)
        add(item_id,sub,stem+'-concept',stem.replace('-',' ')+f' / {kind} {i}',alt+'. Concept reference; final caption must describe the approved stock.',slugs,concept,'Concept / structure-check specimen',files='1200×1200' if i==1 else '1200×900')
family('M','02-Magnetic-Rigid-Boxes',['/magnetic-closure-rigid-boxes/','/rigid-boxes/'],'Photo direction',[
('magnetic-rigid-box-ivory-front','Ivory magnetic rigid box viewed from the front with its lid closed','Imaginary neutral gift box, warm ivory wrap and champagne-foil sample mark; restrained studio square.'),
('magnetic-rigid-box-black-45-degree','Black magnetic rigid box shown at a 45-degree angle','Three-quarter side and front reveal wall thickness; small side-led lid, no floating elements.'),
('magnetic-rigid-box-open-presentation','Open magnetic rigid box showing the box cavity and fitted insert','One book-style lid pivots horizontally at rear; supported studio base; two small magnet discs visible in the open front edge.'),
('magnetic-rigid-box-concealed-magnet-detail','Detail of the concealed magnet positions in the front edge of a book-style box','An original concept CAD/cutaway illustration. Label A lid edge / B base edge; paired 2 mm sample magnets; explicitly illustrative dimensions and no manufacturer test claim.'),
('magnetic-rigid-box-fitted-insert','Open magnetic rigid box with a die-cut insert holding two blank sample phials','Foam or paper candidate must be named by actual approved material; lid, hinge and base share the same connection.'),
('magnetic-rigid-box-gold-foil-deboss-detail','Ivory magnetic box detail with blank gold-foil monogram and debossed fine border','Monogram shapes are non-branded technical marks, not an endorsement; use actual sample photography before external use.'),
('magnetic-rigid-box-paper-swatches','Three sample magnetic boxes in warm ivory, charcoal and sand papers','Separate closed square boxes with same apparent size; surface colors shown as images not ISO certified colors.'),
('magnetic-rigid-box-jewelry-counter-scene','Small open magnetic jewelry box on a quiet boutique display surface','Fictional unbranded setting; neutral props smaller than the box and no human hand required.'),
])
family('T','03-Two-Piece-Rigid-Boxes',['/two-piece-rigid-boxes/','/rigid-boxes/'],'Photo direction',[
('two-piece-rigid-box-closed','Closed two-piece rigid gift box with an ivory lid and charcoal base','Square lift-off lid sits squarely over the base; understated neutral sweep.'),
('two-piece-rigid-box-separated-lid','Two-piece rigid box with the lid lifted straight upward and separated from the base','Align both parts on the same axis, show the lid skirt and base height; structural cutaway only if fit is illustrated.'),
('two-piece-rigid-box-open-display','Open two-piece rigid box with its lid placed upright behind the base','All parts rest in the picture plane with visible shadows; no floating lid.'),
('two-piece-rigid-box-wall-wrap-detail','Macro of wrapped greyboard edge and folded surface paper on a two-piece box','Concept edge section of kraft/brown board, ivory face sheet and corner wrapper; label as illustration if not a photo.'),
('two-piece-rigid-box-height-comparison','Three two-piece boxes with the same footprint and different neck heights','Keep size differences in vertical dimension; no claimed tolerances; measurable ruler optional in a future engineering asset.'),
('two-piece-rigid-box-insert','Two-piece rigid box opened to show a paperboard divider insert','Fitted paper insert holds three blank cosmetic jars; require validated fit before actual product promotion.'),
])
family('R','04-Drawer-Rigid-Boxes',['/drawer-rigid-boxes/','/rigid-boxes/'],'Photo direction',[
('drawer-rigid-box-closed','Closed slipcase-style drawer rigid box with a small neutral pull ribbon','Flat sleeve and inserted tray shown, logo-free surface texture.'),
('drawer-rigid-box-pulled-open','Drawer rigid box with its tray partly extended along the sleeve axis','Stop condition and overlap between sleeve and tray clearly visible.'),
('drawer-rigid-box-inside-compartment','Top view inside a pulled-out drawer rigid box with a blank fitted insert','Sleeve remains aligned; no impossible tray passing through the sleeve wall.'),
('drawer-rigid-box-sleeve-stop-detail','Cutaway of drawer sleeve stopping edge and tray rail in a paperboard drawer box','Illustrative mechanics; draw stops as positive features and do not imply verified engineering or strength.'),
('drawer-rigid-box-ribbon-pull','Detail of a woven finger ribbon correctly anchored to the front of the inner tray','Distinguish glued attachment inside the tray lip from any decorative exterior ribbon.'),
('drawer-rigid-box-open-insert-display','Open drawer rigid box with small fragrance bottle in a fitted cradle','Bottle fits around existing tray geometry; no implied drop-test performance.'),
])
family('B','05-Book-Style-Rigid-Boxes',['/book-style-rigid-boxes/','/hinged-lid-rigid-boxes/'],'Photo direction',[
('book-style-rigid-box-closed-front','Closed book-style rigid gift box seen from above with the spine at left','Clear spine, flush front edge and quiet textured paper.'),
('book-style-rigid-box-open-display','Book-style rigid box opened from the right around a continuous spine hinge','Keep lid attached to base along spine; hinge direction visible.'),
('book-style-rigid-box-spine-wrap','Detail of the wrapped spine and bending zone between lid and base','One continuous spine hinge, no visible separate floating lid.'),
('book-style-rigid-box-magnet-detail','Open book-style rigid box front edges with paired concealed magnets in lid and base alignment','Small visual cutaway of concealed magnetic closure, with note that pull force requires testing.'),
('book-style-rigid-box-interior-tray','Book-style rigid box with the lid open and a fitted paper inner tray visible','Interior clearance and hinge edge are intact; no implied electronics.'),
('book-style-rigid-box-print-detail','Detail of champagne foil and fine emboss on a charcoal book-style box surface','Unbranded geometric specimen mark; mark components only after sample approval.'),
])
family('C','06-Collapsible-Rigid-Boxes',['/collapsible-rigid-boxes/','/rigid-boxes/'],'Photo direction',[
('collapsible-rigid-box-formed-closed','Formed collapsible magnetic rigid box shown closed','Purely structural neutral form; no claim of exact folding mechanism depth.'),
('collapsible-rigid-box-folded-shipping-state','Reusable magnetic rigid box flattened into a flat shipping panel','Show folding direction, magnetic tabs and connected panels consistently; concept CAD illustration until verified.'),
('collapsible-rigid-box-partly-unfolded','Partially unfolded collapsible rigid box showing connected panels and fold lines','Consistent axes between all panels; no duplicated panel in the cutaway.'),
('collapsible-rigid-box-magnetic-fold-detail','Close-up concept of collapsible magnetic flap and opposing closure tabs','Each tab belongs to a named panel; avoid floating tabs or impossible closures.'),
('collapsible-rigid-box-before-after-assembly','Side-by-side view of the same collapsible box flat and assembled','Equal component count; mark comparison dimensions as illustrative rather than a measured saving.'),
('collapsible-rigid-box-volume-concept','Cubic comparison diagram for two collapsible boxes folded and formed','Mathematical illustration: show separately labelled dimensions and computed third dimension; no universal space savings.'),
])
family('S','07-Shoulder-Neck-Rigid-Boxes',['/shoulder-neck-rigid-boxes/','/rigid-boxes/'],'Photo direction',[
('shoulder-neck-rigid-box-closed','Shoulder-neck rigid gift box with its telescope lid fully seated','Simple unbranded ivory finish and clear horizontal junction.'),
('shoulder-neck-rigid-box-lid-raised','Shoulder-neck rigid box with the lift-off cap raised on the same vertical axis','Show base neck and cap opening; camera sufficient height that gaps are physical rather than editing.'),
('shoulder-neck-rigid-box-neck-profile','Cross-section concept of a wrapped shoulder-neck rigid box','Label sleeve, shoulder ledge and inner base; section cut not claimed to be a commercial stock pattern.'),
('shoulder-neck-rigid-box-lid-fit','Close-up of the shoulder and lid skirt alignment','Gap, paper wrap and shelf visible; no universal mm tolerance quote.'),
('shoulder-neck-rigid-box-height-variants','Model-layout comparison of three shoulder-neck gift boxes at different base neck heights','Keep footprints equal and visible step differences; subject to real factory feasibility.'),
('shoulder-neck-rigid-box-gift-presentation','Shoulder-neck rigid box opened with a blank sample product presentation','Cradle and lid fit align; use final approved specimen for sales application photo.'),
])
family('J','08-Jewelry-Boxes',['/jewelry-rigid-boxes/','/jewelry-packaging/','/inserts/'],'Photo direction',[
('jewelry-ring-rigid-box-velvet-insert','Open small jewelry rigid box with a slit and velvet-like insert for one ring','Blank metal ring-model without brand or gem promise; candidate material labeleventually as actual approved stock.'),
('jewelry-necklace-rigid-box-fitted-insert','Open necklace rigid box with velvet-like lining and ribbon retention','Only structurally feasible two-slot retention model; no tangled or unsupported chain.'),
('jewelry-bracelet-rigid-box-open-view','Open bracelet rigid box with oval padded insert and neutral molded bracelet','Bracelet lies around a fitted support with no forced unrealistic scale.'),
('jewelry-earring-rigid-box-pair-insert','Jewelry box with two matched inset slots for earring-model studs','Two equally sized objects and visible insert relief.'),
('jewelry-gift-set-rigid-box','Jewelry gift set box with ring, chain and matched charm in individually fitted compartments','Candidates for insert details; avoid falsely certified materials or branded jewelry.'),
('jewelry-rigid-box-velvet-edge-detail','Close-up of lined rim and wrapped edge of small jewelry gift box','Distinguish lining from object-contact suitability; final brief only approved materials.'),
('jewelry-rigid-box-foil-monogram','Ivory jewelry rigid box with a generic gold geometric foil circle','Example finish only, no fictitious company monogram.'),
('jewelry-rigid-box-counter-application','Open jewelry box on a refined retail counter beside unbranded blank necklace','Neutral props; box remains principal object.'),
])
family('M','09-Cosmetic-Boxes',['/cosmetic-rigid-boxes/','/cosmetic-packaging/','/skincare-packaging/'],'Photo direction',[
('cosmetic-rigid-box-skincare-kit','Open cosmetic rigid box with three blank skincare containers in a fitted insert','Tubes/jars are unbranded display mockups only; no skin performance or safety claims.'),
('cosmetic-gift-set-rigid-box','Gift set rigid box with blank powder compact and refill-shaped packages','Distinct lid and base, varied cavities support shapes.'),
('cosmetic-rigid-box-makeup-palette-insert','Open cosmetic box with paperboard tray cradling a palette and pencil-shaped prop','No floating bottles; internal spacing realistic.'),
('cosmetic-rigid-box-closed-display','Satin paper cosmetic hard box shown closed with minimal blind emboss','Unbranded contrast accent and discreet paper texture.'),
('cosmetic-rigid-box-foil-detail','Close-up of pale champagne foil on sand wrap paper for cosmetic rigid box','Neutral simple mark; foil should not be presented as certified or certified-compatible stock.'),
('cosmetic-rigid-box-kit-interior-angle','Three-quarter view inside a cosmetic set with jar cavities and finger notches','Bottle and insert orientations match consistent product scale.'),
])
family('P','10-Perfume-Boxes',['/perfume-rigid-boxes/','/perfume-packaging/'],'Photo direction',[
('perfume-rigid-box-single-bottle','Closed vertical single-bottle perfume hard box with blank label space','Fragrance inside not shown if closure state is closed; surface has unobtrusive tactile texture.'),
('perfume-rigid-box-double-set','Open double perfume rigid box with two matching blank bottles in fitted cradle','Symmetrical neck supports and bottom seats; sensible bottle-to-lid clearance.'),
('perfume-fragrance-gift-box-presentation','Fragrance gift set rigid box open with blank flacons and an unmarked sample card','Only plain non-descriptive props; avoid claiming contact/chemical safety.'),
('perfume-rigid-box-single-open-insert','Single perfume rigid box opened to reveal base and bottle-cradle structure','No lid floating; visible structural clearance.'),
('perfume-rigid-box-cradle-detail','Detail of a perfume rigid box with sculpted foam-style cradle and exposed rim','Use explicit illustrative construction until actual insert method documented.'),
('perfume-rigid-box-gold-deboss-surface','Macro of warm ivory paper, recessed border and blank champagne foil stripe on a perfume box','Concept detail only; actual foil and board must be matched for production.'),
])
family('A','11-Apparel-Gift-Boxes',['/apparel-rigid-boxes/','/fashion-apparel-packaging/','/corporate-gift-packaging/'],'Photo direction',[
('apparel-gift-rigid-box-closed','Shallow charcoal rigid clothing gift box with a pale paper band','Folded linen fabric fits the closed volume; no emblazoned consumer brand.'),
('luxury-apparel-rigid-box-open','Open rectangular rigid apparel gift box with neatly folded neutral fabric','Width and depth proportionate to garment dimensions.'),
('corporate-gift-rigid-box-set','Corporate gift rigid box open with a notebook, blank card and simple thermal mug prop','Generic objects only; fit and packing capability require approved model.'),
('premium-gift-set-rigid-box-insert','Premium gift box with compartments holding blank samples of common objects','Do not manufacture electrical/regulated items without evidence.'),
('apparel-rigid-box-fabric-fit','Top view of lightly folded textile inside an apparel rigid box with paper wrap','Lid and cavity proportions consistent.'),
('apparel-rigid-box-blind-emboss-detail','Detail of blind emboss on charcoal textured apparel box paper','Neutral geometric artwork; final brief to confirm visible texture.'),
])
# Materials and finishes: separate asset per surface, no falsely identical image duplicates.
mats=[('grey-greyboard-stack','Greyboard sheets showing grey board core and different thickness edges','Concept illustration; edge stack labelled thickness only if measured stock provided.'),
('white-art-paper-sheet','White coated art paper sheet with smooth printable surface','Unbranded paper sheet with raking studio light.'),
('ivory-specialty-paper-swatch','Ivory specialty paper with fine embossed botanical-like texture','Blank decor and sample swatch; no brand marks.'),
('charcoal-textured-paper-swatch','Charcoal textured paper swatch with visible short fiber relief','Raking light without invented microtexture or claimed fiber certification.'),
('kraft-paper-surface-swatch','Warm brown kraft wrapping paper with natural-looking fibers','Unbranded sheet, described as texture not proof of fiber composition.'),
('sand-colored-paper-swatch','Neutral sand-colored paper wrapping swatch with subtle grain','Lightly varied local tone; avoid exact Pantone reference without measurement.'),
('black-paper-surface-swatch','Deep matte black paper wrapping sheet with soft grain','No under-stated gloss on a surface labeled matte.'),
('wrap-paper-greyboard-overlay','Illustrative assembly of wrapping paper, adhesive line and greyboard substrate','Illustrated cutaway; adhesive quantity and chemical claim not defined.'),
('greyboard-thickness-comparison-technical','Technical illustration comparing uncoated greyboard thickness callouts','Axis/thickness values may appear only as illustrative labels, not specified factory range.')]
for i,(stem,alt,concept) in enumerate(mats,1):
    add(f'MA{i:02}','12-Materials',stem+'-concept',f'Material specimen {i}',alt,['/materials-and-finishes/','/paper-and-board/','/wrap-papers/' if i in (3,4,5,6,7,8) else '/paper-and-board/'],concept,'Concept / material reference',files='1200×900')
fin=[('matte-lamination-surface','Matte black laminate surface on a rigid box corner','Low reflection diffuse surface, neutral raking illumination.'),
('gloss-lamination-surface','High-gloss pale box corner showing a restrained reflected studio light','No exaggerated chrome-like reflection.'),
('soft-touch-coating-surface','Velvety soft-touch-like coated black paper close-up','Named as concept finish, no tactile, durability or recyclability assertion until material test.'),
('hot-foil-gold-stamped-rigid-box','Warm champagne-gold foil geometric detail on ivory rigid box paper','A soft reflected streak and neutral studio card','Gold foil finish; sample'),
('silver-foil-stamped-rigid-box','Cool silver foil fine-line motif on graphite-colored box surface','Restrained sheen on the foil only; not metallic-painted paper claim.'),
('embossed-rigid-box-ivory','Embossed raised geometric motif on a heavy ivory box face','Physical-looking edge relief under grazing light; proof required for real raised depth.'),
('debossed-rigid-box-charcoal','Dark debossed geometric inset on charcoal rigid box face','Controlled shadow along one edge; no black-logo branding.'),
('spot-uv-rigid-box-design','Spot UV raised sheen over an otherwise matte printed neutral pattern','Uncoated style localized geometric contrast, no global plastic certification.'),
('hot-foil-vs-emboss-detail','Side-by-side conceptual detail of unstamped substrate, gold foil and blind emboss','Technical finish comparison; describe as visual illustration, not paired physical samples.')]
for i,(stem,alt,concept,*_ ) in enumerate(fin,1):
    add(f'F{i:02}','13-Finishes',stem+'-concept',f'Finish specimen {i}',alt,['/surface-finishes/','/hot-foil-stamping/' if i in (4,5,9) else '/embossing-debossing/' if i in (6,7,9) else '/matte-gloss-lamination/' if i in (1,2,3) else '/spot-uv-and-varnish/'],concept,'Concept / finish reference',files='1200×900')
ins=[('eva-foam-insert-cutout','EVA-style foam insert model with die-cut cavity for a small neutral bottle','Thickness/density conceptual, render cavity and finger notches.'),
('xpe-foam-insert-mailing-box','Concept of XPE-style cushion insert inside an open plain box','Only show as named type if accepted for informational concept; explicit visual not performance evidence.'),
('ixpe-foam-insert-support','Concept of IXPE-style foam insert showing two differently shaped cavities','Label hypothetical insert only; final image must reference approved stock.'),
('paperboard-insert-folded-tray','Folded unprinted paperboard insert with a fitted bottle-shaped cutout','Show folds and cavity, blank no real bottle brand.'),
('velvet-lined-insert-ring-slot','Velvet-style lined insert in small jewelry box with a ring slit','Lining as appearance only, not confirmed jewelry-grade contact material.'),
('custom-die-cut-insert-fit-diagram','Isometric diagram of die-cut insert, cavity and outlined product silhouette','Technical concept with named geometry; no unverified delivery tolerances.')]
for i,(stem,alt,concept) in enumerate(ins,1):
    add(f'I{i:02}','14-Inserts',stem+'-concept',f'Insert material or construction {i}',alt,['/inserts/','/guides/foam-versus-paper-inserts/','/materials-and-finishes/'],concept,'Concept / insert reference',files='1200×900')
# Factory photographs are deliberately not generated. Supplied original photos go in this register with exact verified captions.
factory=['Greyboard cutting','Paper printing','Paper lamination','Hot foil stamping','Die cutting','Box wrapping','Corner folding','Box forming','Box assembly','In-process quality inspection','Finished-box inspection','Export carton packing','Warehouse','Finished products display']
for i,topic in enumerate(factory,1):
    add(f'FA{i:02}','15-Factory',f'factory-{topic.lower().replace(" ","-").replace("-","-")}-photo','Factory reference slot: '+topic,'Factory photo for '+topic+'; actual equipment and action pending verification.',['/manufacturing-process/' if i not in (10,11,12) else '/quality-control/' if i in (10,11) else '/export-packaging-and-shipping/','/about/'], 'Real facility photograph required: '+topic+'. Do not infer an operation, a manufacturer identity, or specific equipment from an industry stock image.','Real photo only','Await supplied original with permission; factory and photographer to confirm','Await real photograph','1200×800')
for i,(t,alt,slug) in enumerate([
('customer-inquiry','Customer inquiry sending specification to named supply-contact placeholder','/how-to-order/'),
('design-confirmation','Packaging design confirmation comparing structure requirements and product','/custom-rigid-box-design/'),
('material-selection','Material selection matching paper, greyboard and insert samples to product','/materials-and-finishes/'),
('sample-production','Proposed sample production check before sample approval','/custom-box-samples/'),
('sample-approval','Reference approval comparing sample against project criteria','/guides/sampling-and-production-approval/'),
('bulk-production','Bulk production planning and controlled workflow steps','/manufacturing-process/'),
('quality-inspection','Finished product inspection reference and acceptance boundaries','/quality-control/'),
('packing','Export carton packing of finished rigid boxes','/export-packaging-and-shipping/'),
('international-shipping','International shipping step with exporter and importer handover','/export-packaging-and-shipping/')],1):
    add(f'W{i:02}','16-Manufacturing-Process',f'rigid-box-workflow-step-{i:02}-{t}-concept',f'Workflow {i}: {t.replace("-"," ")}',alt+' | Editable concept infographic; workflow subject to factory verification.',[slug],'One of nine numbered steps on an editable SVG/HTML-capable infographic. Warm ivory card on soft white; charcoal sans type, one champagne accent. Same baseline and pictogram stroke across desktop and mobile. No service guarantee or response time.','Original vector infographic brief','No image generated yet; typography and icons require editorial review',status='Planned / not created',files='1600×900 with 480×2160 vertical reflow')
family('Z','17-Industry-Applications',['/luxury-gift-packaging/'],'Concept photograph',[
('luxury-jewelry-packaging-concept','Open small rigid jewelry box with unbranded blank jewelry on neutral display surface','Quiet minimalist boutique vignette; prop smaller than box with natural angle.'),
('premium-cosmetic-packaging-concept','Two plain sample cosmetics and fitted rigid set box on restrained beige display','Prop shapes fit cavity; no health benefits or logos.'),
('perfume-gift-packaging-concept','Blank perfume flask displayed with matching rigid lid and box','Glass, lid and box at coherent physical scale; no fake perfume brand.'),
('fashion-packaging-concept','Folded neutral knitwear and partly open rigid apparel gift box','Fabric and box proportions consistent.'),
('corporate-gift-packaging-concept','Neutral rigid gift set with blank notebook and unbranded pen beside closed box','No unsupported corporate discounts or package claims.'),
('luxury-retail-packaging-concept','Closed ivory rigid box in a quiet retail shelf display setting','A few balanced neutral retail props; avoid unsupported certification or store brand.'),
('electronics-gift-packaging-concept','Open rigid box with generic unbranded earbud-shaped model if battery not implied; concept only','No certified electrostatic or transport performance; avoid charging claims.'),
('premium-consumer-goods-packaging-concept','Plain neutral cosmetic jars with fitted rigid gift box in naturally lit domestic scene','Focus remains on packaging structure, no people.'),
])
for i in range(1,13):
    add(f'BL{i:02}','19-Blog-Images',f'rigid-box-editorial-cover-{i:02}-concept',f'Editorial concept cover {i}','Concept cover related to rigid box specification topic '+str(i)+'; replace with approved topical design before publication.',['/guides/rigid-box-dfm-rfq/'] if i in (1,2,3) else ['/guides/artwork-and-preflight/','/materials-and-finishes/'], 'Editorial visual brief only. Assign after verified article title and choose plan image distinct from product mains; no claims illustrated as factual data.','Concept editorial cover','Await finalized article and original visual',files='1600×900',mobile='Distinct 4:5 crop only if not cutting the focal subject; optional responsive crop if editorially safe.')
# Separate mobile art direction and derivatives. Final alt content must be checked against actual mobile crop.
add('HM01','20-Mobile-Images','rigid-box-manufacturer-hero-mobile-concept','Mobile hero composition','Concept mobile hero with a single ivory magnetic rigid box on warm neutral ground; the three-box desktop composition is not squeezed into this frame.','[' + "'/'" + ']','Separate mobile composition: one principal ivory magnetic rigid box and one partly visible smaller sample box on right lower field. Left/top clear for H1 and CTA; no subtitle bake-in; desktop hero objects not simply cropped.','Concept mobile hero','No created source image',files='1080×1200 (proposed 9:10, confirm layout)',mobile='First-screen Eager candidate, selected only after measurement; art direction pending.')
# Mobile breakpoints apply to each image in HTML, not separate photos.
for b in [1,2,3,4,5]:
    add(f'BLM{b:02}','20-Mobile-Images',f'rigid-box-editorial-cover-{b:02}-mobile-concept',f'Mobile editorial derivative {b}','Mobile derivative concept for editorial cover '+str(b)+'; source layout and focal crop require visual review.',['/guides/rigid-box-dfm-rfq/'],'Only create when article cover is approved; keep focal object in center-safe area of the 4:5 crop. Do not distort or crop captions.','Derivative / mobile crop','Pending design; duplicate objects are not new source photography',files='960×1200',mobile='Uses approved original artwork; may be a crop or art-directed companion.')
# True finished-header review register is populated only by a reviewed render harvest, not fabricated as present here.
add('H01','01-Homepage','custom-rigid-box-manufacturer-hero-concept','Homepage hero','Concept studio arrangement of ivory magnetic book-style and two-piece rigid boxes with a neutral drawer box; no real company logo or verified production claim.','[' + "'/'" + ']','Warm ivory/sand seamless setting; three hero structures on an implied diagonal at mid-right, smaller group at front. 1920×900 at 16:9-ish wide: reserve left 38-42% for dark H1 and CTA. Closed box in focus, restrained warm softbox, subtle folded paper relief, no floating lid. Use a coherent family; not a crowded SKU catalogue. Render as concept and label it.','Concept hero art direction','AI concept image generated at concept stage: Editorial_commercial_product_p_2026-12-18T23-13-42.png','Concept generated · pending structural and legal review before WebP approval',files='1920×900',mobile='Use the separately art-directed HM01, not a destructive crop.')
for i,(stem,alt,purpose) in enumerate([
('premium-rigid-box-collection-concept','Collection concept of six unbranded ivory, charcoal and sand rigid boxes of different structures','Homepage Premium Rigid Box Collection'),
('custom-packaging-solutions-concept','Concept of six retail types with one practical packaging solution each','Homepage Custom Packaging Solutions'),
('manufacturing-capabilities-concept','Proposed process illustration separating actual-machine photo slots from factory identity claims','Homepage Manufacturing Capabilities (do not show generated factory as real)'),
('materials-and-finishes-concept','Arrangement of unprinted swatches and tonal finish details for rigid box papers','Homepage Materials and Finishes'),
('box-customization-concept','Open neutral rigid box with changeable insert and sample swatches arranged beside it','Homepage Box Customization'),
('quality-inspection-reference-concept','Proposed inspection record illustration with caliper, approved sample and dimensions, not a fabricated photo','Homepage Quality Inspection; photo to be replaced by real inspection'),
('global-packaging-solutions-concept','Closed neutral rigid box with export carton illustration using only abstract route and quantities not yet confirmed','Homepage Global Packaging Solutions; no invented network or countries')],2):
    add(f'H{i:02}','01-Homepage',stem,'Homepage supporting image H'+str(i).zfill(2),alt,['/'],'Warm neutral light; image is specific to '+purpose+'. Respect actual usable content; never imply a certification, unsupported overseas office or a process not approved.','Home page supporting visual brief','Pending image production; fictional concepts, not verified evidence',files='1600×1000')

assert len(ASSETS)==len({a['stem'] for a in ASSETS})
assert all(a['id'] for a in ASSETS)
