"""Illustrative internal links for planning. A target exists only where linked from a supporting page."""
LINKS = {
'/': [
('/rigid-boxes/','Compare rigid box structures'),('/materials-and-finishes/','Materials, finishes and inserts'),('/manufacturing-process/','Review the manufacturing workflow'),('/custom-box-samples/','Plan a sample'),('/export-packaging-and-shipping/','Plan export packing'),('/global-packaging-solutions/','International supply'),('/guides/rigid-box-dfm-rfq/','Specification checklist'),('/quote/','Request a quote')],
'/rigid-boxes/': [('/magnetic-closure-rigid-boxes/','Magnetic closure'),('/two-piece-rigid-boxes/','Two-piece'),('/drawer-rigid-boxes/','Drawer'),('/book-style-rigid-boxes/','Book style'),('/collapsible-rigid-boxes/','Collapsible'),('/shoulder-neck-rigid-boxes/','Shoulder neck'),('/hinged-lid-rigid-boxes/','Hinged lid'),('/inserts/','Inserts and fit'),('/quote/','Request a structure-specific quote')],
'/quote/': [('/rigid-boxes/','Box structure'),('/guides/rigid-box-dfm-rfq/','Specifications'),('/custom-box-samples/','Sample planning'),('/contact/','Contact route')],
'/contact/': [('/quote/','Quote request'),('/custom-box-samples/','Sample planning')],
'/manufacturing-process/': [('/quality-control/','Inspection and acceptance'),('/oem-odm-manufacturing/','OEM / ODM scope'),('/custom-box-samples/','Approved sample'),('/quote/','Plan a build')],
'/quality-control/': [('/custom-box-samples/','Sample approvals'),('/guides/sampling-and-production-approval/','Production approval'),('/how-to-order/','Ordering workflow')],
'/oem-odm-manufacturing/': [('/custom-rigid-box-design/','Structural development'),('/guides/artwork-and-preflight/','Artwork release'),('/custom-box-samples/','Sample scope')],
'/custom-rigid-box-design/': [('/inserts/','Fit and insert'),('/custom-box-samples/','Physical validation'),('/oem-odm-manufacturing/','Service boundaries')],
'/about/': [('/manufacturing-process/','Production scope'),('/quality-control/','Inspection controls'),('/global-packaging-solutions/','Global project planning')],
'/why-choose-us/': [('/about/','Identity verification'),('/guides/rigid-box-dfm-rfq/','Assess a supplier brief')],
'/global-packaging-solutions/': [('/importing-rigid-boxes/','Destination checks'),('/export-packaging-and-shipping/','Export packing'),('/guides/import-costs/','Landed cost boundaries')],
'/export-documentation-guides/': [('/export-packaging-and-shipping/','Shipment guide'),('/guides/export-documentation/','Document roles'),('/guides/import-costs/','Cost boundaries')],
'/materials-and-finishes/': [('/paper-and-board/','Board grades'),('/wrap-papers/','Wrap papers'),('/surface-finishes/','Surface finishes'),('/inserts/','Inserts'),('/guides/rigid-box-dfm-rfq/','Quote brief')],
'/paper-and-board/': [('/guides/board-paper-thickness/','Board thickness'),('/wrap-papers/','Surface paper'),('/custom-box-samples/','Sample verification')],
'/wrap-papers/': [('/paper-and-board/','Board grades'),('/matte-gloss-lamination/','Lamination finish'),('/custom-box-samples/','Sample verification')],
'/surface-finishes/': [('/hot-foil-stamping/','Foil stamping'),('/embossing-debossing/','Emboss and deboss'),('/matte-gloss-lamination/','Lamination'),('/spot-uv-and-varnish/','Spot UV and varnish'),('/custom-printing/','Print planning')],
'/inserts/': [('/guides/foam-versus-paper-inserts/','Foam versus paper'),('/materials-and-finishes/','Material planning')],
'/how-to-order/': [('/custom-box-samples/','Sampling'),('/rigid-box-moq/','Minimum conditions'),('/export-packaging-and-shipping/','Delivery scope'),('/quote/','Quote request')],
'/custom-box-samples/': [('/guides/sampling-and-production-approval/','Sample approval'),('/custom-rigid-box-pricing/','Cost conditions'),('/quality-control/','Inspection scope')],
'/rigid-box-moq/': [('/custom-rigid-box-pricing/','Price comparisons'),('/how-to-order/','Ordering stages')],
'/custom-rigid-box-pricing/': [('/guides/rigid-box-cost-factors/','Cost variables'),('/guides/import-costs/','Import budgeting')],
'/bulk-orders/': [('/quality-control/','Batch controls'),('/export-packaging-and-shipping/','Shipping scope')],
'/importing-rigid-boxes/': [('/guides/import-costs/','Cost boundaries'),('/guides/export-documentation/','Documents'),('/guides/artwork-and-preflight/','Artwork checks')],
'/export-packaging-and-shipping/': [('/guides/import-costs/','Transport term comparison'),('/guides/export-documentation/','Documents'),('/quote/','Shipping question')],
'/custom-printing/': [('/guides/artwork-and-preflight/','Artwork checks'),('/surface-finishes/','Finishing scope')],
'/templates/packaging-brief/': [('/guides/rigid-box-dfm-rfq/','Specification checklist'),('/quote/','Send a brief')],
'/templates/artwork-release/': [('/custom-box-samples/','Sample scope'),('/guides/artwork-and-preflight/','Artwork checks')],
}
# Cross-route pages. Requests under existing canonical pages are planned as fragments, not extra indexable URLs.
for section, entries in {
'PRODUCTS':[('/rigid-boxes/','Structure catalogue'),('/materials-and-finishes/','Materials and finishes'),('/inserts/','Inserts'),('/custom-box-samples/','Sample'),('/quote/','Quote')],
'INDUSTRIES':[('/rigid-boxes/','Structures'),('/custom-box-samples/','Sample'),('/quality-control/','Inspection'),('/guides/rigid-box-dfm-rfq/','Specification'),('/quote/','Quote')],
'MATERIALS':[('/materials-and-finishes/','Materials hub'),('/paper-and-board/','Board'),('/custom-box-samples/','Sample'),('/guides/foam-versus-paper-inserts/','Insert choice')],
'BUY':[('/how-to-order/','Workflow'),('/custom-box-samples/','Samples'),('/quality-control/','Quality'),('/quote/','Quote')],
'GUIDES':[('/rigid-boxes/','Structures'),('/materials-and-finishes/','Materials'),('/custom-box-samples/','Samples'),('/rigid-box-moq/','MOQ conditions'),('/quote/','Quote')],
}.items():
    for r in globals().get(section,[]):
        if r['slug']=='/materials-and-finishes/':continue
        LINKS[r['slug']] = ([x for x in entries if x[0]!=r['slug']] + [('/quote/','Quote')]) if r['slug']!='/quote/' else entries
LINKS.setdefault('/cosmetic-packaging/', []).append(('/cosmetic-rigid-boxes/','Cosmetic structure candidate: assess overlap before launch'))
LINKS.setdefault('/jewelry-packaging/', []).append(('/jewelry-rigid-boxes/','Jewelry structure candidate: assess overlap'))
LINKS.setdefault('/fashion-apparel-packaging/', []).append(('/apparel-rigid-boxes/','Apparel structure candidate: assess overlap'))
LINKS.setdefault('/perfume-packaging/', []).append(('/perfume-rigid-boxes/','Perfume structure candidate: assess overlap'))
LINKS.setdefault('/luxury-gift-packaging/', []).append(('/luxury-gift-boxes/','Luxury gift style: compare with industry page intent'))
LINKS.setdefault('/book-style-rigid-boxes/', []).append(('/hinged-lid-rigid-boxes/','Possible overlap between hinged and book style'))
LINKS.setdefault('/two-piece-rigid-boxes/', []).append(('/magnetic-closure-rigid-boxes/','Compare complementary closure systems'))
LINKS.setdefault('/global-packaging-solutions/', []).append(('/contact/','Route a question'))
LINKS.setdefault('/how-to-order/', []).append(('/contact/','Route an inquiry'))
LINKS.setdefault('/manufacturing-process/', []).append(('/how-to-order/','Project workflow'))
LINKS.setdefault('/about/', []).append(('/contact/','Contact route'))
