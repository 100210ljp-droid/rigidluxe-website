# 现有 URL 基线（升级前快照，2026-12-24）

- 页面总数：97 个 HTML（含 404.html）
- 数据来源：对 `site/*.html` 静态产物做正则解析（标题/描述/H1/canonical/robots/图片/内链/外链/CTA/词数）
- 状态码：本地 `python -m http.server` 全部返回 200；线上 `https://rigidluxe.com/` 首页 200
- 用途：作为升级前后对照基线；升级只新增页面与内部改造，**不删除任何有效 URL**

| URL | Title(长度) | H1 | 图片 | 缺Alt | 内链 | 外链 | CTA | 词数 | 处理 |
|---|---|---|---|---|---|---|---|---|---|
| `404.html` | Page Not Found | RigidLuxe Packaging Co., Ltd. (46) | Page Not Found | 1 | 0 | 5 | 1 | 3 | 70 | 保留 |
| `about.html` | About Us | RigidLuxe Packaging Co., Ltd. (40) | About Us | 14 | 0 | 124 | 8 | 11 | 1022 | 保留 |
| `artwork-and-preflight.html` | Artwork &amp; Preflight Checklist | RigidLuxe (45) | Artwork &amp; Preflight Checklist | 4 | 0 | 29 | 7 | 12 | 283 | 保留 |
| `blog.html` | Packaging Blog | RigidLuxe Packaging Co., Ltd. (46) | Packaging Notes for Global Buyers | 10 | 0 | 145 | 8 | 11 | 852 | 保留 |
| `board-paper-thickness.html` | Board &amp; Paper Thickness | RigidLuxe Packaging Co., Ltd. (59) | Board &amp; Paper Thickness | 4 | 0 | 29 | 7 | 12 | 290 | 保留 |
| `book-style-rigid-boxes.html` | Book-Style Rigid Boxes | RigidLuxe Packaging Co., Ltd. (54) | Book-Style Rigid Boxes | 12 | 0 | 126 | 8 | 12 | 1146 | 保留 |
| `bulk-orders.html` | Bulk Orders | RigidLuxe Packaging Co., Ltd. (43) | Bulk Orders | 4 | 0 | 126 | 8 | 12 | 864 | 保留 |
| `candles-packaging.html` | Candle Packaging | Custom Rigid Box Packaging Solutions |... (60) | Candle Packaging | 5 | 0 | 125 | 7 | 9 | 1036 | 保留 |
| `certificates.html` | Factory Certificates &amp; Compliance | RigidLuxe Packaging (59) | Certificates | 4 | 0 | 121 | 7 | 9 | 691 | 保留 |
| `chocolate-packaging.html` | Chocolate Packaging | Custom Rigid Box Packaging Solution... (60) | Chocolate Packaging | 5 | 0 | 125 | 7 | 9 | 1025 | 保留 |
| `collapsible-rigid-boxes.html` | Collapsible Rigid Boxes | RigidLuxe Packaging Co., Ltd. (55) | Collapsible Rigid Boxes | 12 | 0 | 126 | 8 | 12 | 1127 | 保留 |
| `consumer-goods-packaging.html` | Consumer Goods Packaging | RigidLuxe Packaging Co., Ltd. (56) | Consumer Goods Packaging | 5 | 0 | 122 | 7 | 9 | 892 | 保留 |
| `contact.html` | Contact RigidLuxe Packaging | Get a Rigid Box Quote (51) | Contact RigidLuxe | 4 | 0 | 122 | 9 | 11 | 678 | 保留 |
| `corporate-gift-packaging.html` | Corporate Gift Packaging | RigidLuxe Packaging Co., Ltd. (56) | Corporate Gift Packaging | 5 | 0 | 123 | 7 | 9 | 919 | 保留 |
| `cosmetic-packaging.html` | Cosmetic Packaging | RigidLuxe Packaging Co., Ltd. (50) | Cosmetic Packaging | 5 | 0 | 123 | 7 | 9 | 929 | 保留 |
| `custom-box-samples.html` | Custom Box Samples | RigidLuxe Packaging Co., Ltd. (50) | Custom Box Samples | 4 | 0 | 125 | 8 | 12 | 842 | 保留 |
| `custom-printing.html` | Custom Printing | RigidLuxe Packaging Co., Ltd. (47) | Custom Printing | 4 | 0 | 125 | 8 | 12 | 846 | 保留 |
| `custom-process.html` | Custom Rigid Box Process: From Brief to Shipment | RigidLuxe (60) | Custom Process | 4 | 0 | 121 | 7 | 9 | 664 | 保留 |
| `custom-rigid-box-design.html` | Custom Rigid Box Design | RigidLuxe Packaging Co., Ltd. (55) | Custom Rigid Box Design | 4 | 0 | 126 | 8 | 12 | 881 | 保留 |
| `custom-rigid-box-pricing.html` | Custom Rigid Box Pricing | RigidLuxe Packaging Co., Ltd. (56) | Custom Rigid Box Pricing | 4 | 0 | 125 | 8 | 12 | 837 | 保留 |
| `custom-shaped-boxes.html` | Custom Shaped Rigid Boxes | Custom Rigid Box Structure | ... (60) | Custom Shaped Rigid Boxes | 5 | 0 | 127 | 8 | 12 | 1125 | 保留 |
| `customer-reviews.html` | Customer Reviews | RigidLuxe Packaging (38) | Customer Reviews | 4 | 0 | 121 | 7 | 9 | 720 | 保留 |
| `downloads.html` | Packaging Downloads: RFQ Checklist &amp; Templates | RigidLu (62) | Downloads &amp; Checklists | 4 | 0 | 125 | 7 | 9 | 689 | 保留 |
| `drawer-rigid-boxes.html` | Drawer Rigid Boxes | RigidLuxe Packaging Co., Ltd. (50) | Drawer Rigid Boxes | 12 | 0 | 126 | 8 | 12 | 1142 | 保留 |
| `electronics-packaging.html` | Electronics Packaging | RigidLuxe Packaging Co., Ltd. (53) | Electronics Packaging | 5 | 0 | 123 | 7 | 9 | 914 | 保留 |
| `embossing-debossing.html` | Emboss &amp; Deboss | RigidLuxe Packaging Co., Ltd. (51) | Emboss &amp; Deboss | 5 | 0 | 124 | 7 | 9 | 912 | 保留 |
| `equipment.html` | Factory Equipment &amp; Production Machines | RigidLuxe Pack (64) | Equipment &amp; Production Lines | 4 | 0 | 121 | 7 | 9 | 735 | 保留 |
| `exhibitions.html` | Exhibitions | RigidLuxe Packaging (33) | Exhibitions | 4 | 0 | 121 | 7 | 9 | 632 | 保留 |
| `export-documentation-guides.html` | Export Packing &amp; Documentation | RigidLuxe (46) | Export Packing &amp; Documentation | 14 | 0 | 124 | 8 | 11 | 1016 | 保留 |
| `export-documentation.html` | Export Documentation | RigidLuxe Packaging Co., Ltd. (52) | Export Documentation | 4 | 0 | 29 | 7 | 12 | 278 | 保留 |
| `factory-tour.html` | Inside Our Rigid Box Factory: Facility Tour | RigidLuxe (55) | Factory Tour | 4 | 0 | 122 | 7 | 9 | 759 | 保留 |
| `factory-videos.html` | Factory Videos: Production &amp; Quality Check | RigidLuxe (58) | Factory Videos | 4 | 0 | 131 | 7 | 9 | 854 | 保留 |
| `factory.html` | Factory &amp; Manufacturing | RigidLuxe Packaging Co., Ltd. (59) | Factory &amp; Manufacturing | 13 | 0 | 128 | 7 | 9 | 837 | 保留 |
| `faqs.html` | Rigid Box FAQs: MOQ, Cost, Samples &amp; Lead Time | RigidLu (62) | Frequently Asked Questions | 4 | 0 | 121 | 7 | 9 | 1073 | 保留 |
| `fashion-apparel-packaging.html` | Fashion &amp; Apparel Packaging | RigidLuxe Packaging Co., L (63) | Fashion &amp; Apparel Packaging | 5 | 0 | 124 | 7 | 9 | 934 | 保留 |
| `foam-versus-paper-inserts.html` | Paper vs Foam Inserts | RigidLuxe Packaging Co., Ltd. (53) | Paper vs Foam Inserts | 4 | 0 | 29 | 7 | 12 | 284 | 保留 |
| `gallery.html` | Product &amp; Factory Gallery | RigidLuxe Packaging Co., Ltd (61) | Product &amp; Factory Gallery | 29 | 0 | 121 | 7 | 9 | 716 | 保留 |
| `global-packaging-solutions.html` | Global Packaging Solutions | RigidLuxe Packaging Co., Ltd. (58) | Global Packaging Solutions | 14 | 0 | 125 | 8 | 11 | 1039 | 保留 |
| `guides.html` | Rigid Box Buying Guides | RigidLuxe Packaging Co., Ltd. (55) | Rigid Box Buying Guides | 4 | 0 | 131 | 7 | 9 | 765 | 保留 |
| `hair-extensions-packaging.html` | Hair Extensions Packaging | Custom Rigid Box Packaging So... (60) | Hair Extensions Packaging | 5 | 0 | 125 | 7 | 9 | 988 | 保留 |
| `hats-packaging.html` | Hat Packaging | Custom Rigid Box Packaging Solutions | Ri... (60) | Hat Packaging | 5 | 0 | 125 | 7 | 9 | 1025 | 保留 |
| `hinged-lid-rigid-boxes.html` | Hinged-Lid Rigid Boxes | RigidLuxe Packaging Co., Ltd. (54) | Hinged-Lid Rigid Boxes | 12 | 0 | 126 | 8 | 12 | 1117 | 保留 |
| `hot-foil-stamping.html` | Hot Foil Stamping | RigidLuxe Packaging Co., Ltd. (49) | Hot Foil Stamping | 5 | 0 | 123 | 7 | 9 | 901 | 保留 |
| `how-to-order.html` | How to Order | RigidLuxe Packaging Co., Ltd. (44) | How to Order | 4 | 0 | 125 | 8 | 12 | 860 | 保留 |
| `import-costs.html` | Import Cost Planning | RigidLuxe Packaging Co., Ltd. (52) | Import Cost Planning | 4 | 0 | 29 | 7 | 12 | 280 | 保留 |
| `importing-rigid-boxes.html` | Importing Rigid Boxes | RigidLuxe Packaging Co., Ltd. (53) | Importing Rigid Boxes | 4 | 0 | 126 | 8 | 12 | 852 | 保留 |
| `index.html` | Custom Rigid Box Manufacturer | RigidLuxe (41) | Custom Rigid Box Manufacturer in China | 25 | 0 | 174 | 8 | 14 | 2123 | 保留 |
| `industries.html` | Rigid Box Packaging by Industry | RigidLuxe (43) | Rigid Box Packaging by Industry | 23 | 0 | 131 | 7 | 9 | 895 | 保留 |
| `inserts.html` | Inserts &amp; Fit | RigidLuxe Packaging Co., Ltd. (49) | Inserts &amp; Fit | 5 | 0 | 122 | 7 | 9 | 899 | 保留 |
| `jewelry-packaging.html` | Jewelry Packaging | RigidLuxe Packaging Co., Ltd. (49) | Jewelry Packaging | 5 | 0 | 123 | 7 | 9 | 927 | 保留 |
| `logistics-planning.html` | Export Packing &amp; Shipping | RigidLuxe Packaging Co., Ltd (61) | Export Packing &amp; Shipping | 4 | 0 | 126 | 8 | 12 | 854 | 保留 |
| `luxury-gift-packaging.html` | Luxury Gift Packaging | RigidLuxe Packaging Co., Ltd. (53) | Luxury Gift Packaging | 5 | 0 | 123 | 7 | 9 | 917 | 保留 |
| `magnetic-closure-rigid-boxes.html` | Magnetic Closure Rigid Boxes | RigidLuxe Packaging Co., Ltd. (60) | Magnetic Closure Rigid Boxes | 12 | 0 | 126 | 8 | 12 | 1160 | 保留 |
| `magnets.html` | Magnets for Rigid Boxes | RigidLuxe Packaging (45) | Magnets for Rigid Boxes | 4 | 0 | 121 | 7 | 9 | 842 | 保留 |
| `manufacturing-process.html` | Manufacturing Process | RigidLuxe Packaging Co., Ltd. (53) | Manufacturing Process | 14 | 0 | 125 | 8 | 11 | 1081 | 保留 |
| `materials-and-finishes.html` | Rigid Box Materials &amp; Finishes | RigidLuxe (46) | Materials &amp; Finishes | 19 | 0 | 130 | 7 | 9 | 867 | 保留 |
| `materials-library.html` | Materials &amp; Finishes Library: Board, Foil, Inserts | Rig (64) | Materials &amp; Finishes Library | 28 | 0 | 142 | 7 | 30 | 2337 | 保留 |
| `matte-gloss-lamination.html` | Matte, Gloss &amp; Soft-Touch Lamination | RigidLuxe (52) | Matte, Gloss &amp; Soft-Touch Lamination | 5 | 0 | 124 | 7 | 9 | 916 | 保留 |
| `oem-odm-manufacturing.html` | OEM / ODM Manufacturing | RigidLuxe Packaging Co., Ltd. (55) | OEM / ODM Manufacturing | 14 | 0 | 124 | 8 | 11 | 1053 | 保留 |
| `packaging-case-studies.html` | Packaging Case Studies &amp; Design Concepts | RigidLuxe (56) | Packaging Case Studies | 4 | 0 | 121 | 7 | 9 | 753 | 保留 |
| `packaging-knowledge.html` | Packaging Knowledge Base: Rigid Box Terms | RigidLuxe (53) | Packaging Knowledge Base | 4 | 0 | 121 | 7 | 9 | 879 | 保留 |
| `packaging-shipping-tools.html` | Shipping Tools &amp; CBM Calculator | RigidLuxe (47) | Shipping Tools &amp; CBM Calculator | 4 | 0 | 121 | 7 | 9 | 830 | 保留 |
| `paper-and-board.html` | Paperboard &amp; Board | RigidLuxe Packaging Co., Ltd. (54) | Paperboard &amp; Board | 5 | 0 | 124 | 7 | 9 | 931 | 保留 |
| `perfume-packaging.html` | Perfume Packaging | RigidLuxe Packaging Co., Ltd. (49) | Perfume Packaging | 5 | 0 | 123 | 7 | 9 | 918 | 保留 |
| `premium-retail-packaging.html` | Premium Retail Packaging | RigidLuxe Packaging Co., Ltd. (56) | Premium Retail Packaging | 5 | 0 | 123 | 7 | 9 | 927 | 保留 |
| `quality-control.html` | Quality Control | RigidLuxe Packaging Co., Ltd. (47) | Quality Control | 14 | 0 | 124 | 8 | 11 | 1077 | 保留 |
| `quote.html` | Request a Quote | RigidLuxe Packaging Co., Ltd. (47) | Request a Custom Rigid Box Quote | 4 | 0 | 118 | 8 | 4 | 653 | 保留 |
| `ribbon-accessories.html` | Ribbon &amp; Box Accessories | RigidLuxe Packaging (50) | Ribbon &amp; Box Accessories | 4 | 0 | 121 | 7 | 9 | 814 | 保留 |
| `rigid-box-cost-factors.html` | Rigid Box Cost Factors | RigidLuxe Packaging Co., Ltd. (54) | Rigid Box Cost Factors | 4 | 0 | 29 | 7 | 12 | 284 | 保留 |
| `rigid-box-cost-pricing.html` | Rigid Box Cost &amp; Pricing | RigidLuxe (40) | Rigid Box Cost &amp; Pricing | 4 | 0 | 121 | 7 | 9 | 1604 | 保留 |
| `rigid-box-dfm-rfq.html` | How to Prepare a Rigid Box RFQ | RigidLuxe (42) | How to Prepare a Rigid Box RFQ | 4 | 0 | 125 | 9 | 14 | 797 | 保留 |
| `rigid-box-moq.html` | Rigid Box MOQ | RigidLuxe Packaging Co., Ltd. (45) | Rigid Box MOQ | 4 | 0 | 125 | 8 | 12 | 855 | 保留 |
| `rigid-box-structure-selector.html` | Rigid Box Structure Selector | RigidLuxe Packaging Co., Ltd. (60) | Rigid Box Structure Selector | 4 | 0 | 29 | 7 | 12 | 284 | 保留 |
| `rigid-boxes.html` | Custom Rigid Box Structures | RigidLuxe Packaging Co., Ltd. (59) | Custom Rigid Box Structures | 11 | 0 | 128 | 7 | 9 | 855 | 保留 |
| `rigid-gift-boxes.html` | Rigid Gift Boxes | Custom Rigid Box Structure | RigidLuxe... (60) | Rigid Gift Boxes | 5 | 0 | 127 | 8 | 12 | 1165 | 保留 |
| `round-rigid-boxes.html` | Round Rigid Boxes | Custom Rigid Box Structure | RigidLux... (60) | Round Rigid Boxes | 5 | 0 | 127 | 8 | 12 | 1181 | 保留 |
| `sampling-and-production-approval.html` | From Sample to Production: Approval Checklist | RigidLuxe (57) | From Sample to Production: Approval Checklist | 4 | 0 | 125 | 9 | 14 | 799 | 保留 |
| `search.html` | Search RigidLuxe Packaging | Boxes, Materials &amp; Guides (58) | Search results | 4 | 0 | 117 | 5 | 4 | 537 | 保留 |
| `services.html` | Custom Packaging Services: OEM, ODM &amp; Design | RigidLuxe (60) | Packaging Services | 4 | 0 | 128 | 7 | 9 | 699 | 保留 |
| `shipping-delivery.html` | Shipping &amp; Delivery: 40HQ Loading, CBM &amp; Incoterms | (68) | Shipping &amp; Delivery | 4 | 0 | 122 | 7 | 9 | 1043 | 保留 |
| `shoes-packaging.html` | Shoes Packaging | Custom Rigid Box Packaging Solutions | ... (60) | Shoes Packaging | 5 | 0 | 125 | 7 | 9 | 1006 | 保留 |
| `shoulder-neck-rigid-boxes.html` | Shoulder-Neck Rigid Boxes | RigidLuxe Packaging Co., Ltd. (57) | Shoulder-Neck Rigid Boxes | 12 | 0 | 126 | 8 | 12 | 1124 | 保留 |
| `skincare-packaging.html` | Skincare Packaging | RigidLuxe Packaging Co., Ltd. (50) | Skincare Packaging | 5 | 0 | 123 | 7 | 9 | 919 | 保留 |
| `spot-uv-and-varnish.html` | Spot UV &amp; Varnish | RigidLuxe Packaging Co., Ltd. (53) | Spot UV &amp; Varnish | 5 | 0 | 123 | 7 | 9 | 909 | 保留 |
| `surface-finishes.html` | Surface Finishes | RigidLuxe Packaging Co., Ltd. (48) | Surface Finishes | 5 | 0 | 127 | 7 | 9 | 913 | 保留 |
| `sustainable-packaging.html` | Sustainable Packaging | RigidLuxe Packaging (43) | Sustainable Packaging | 4 | 0 | 121 | 7 | 9 | 848 | 保留 |
| `team.html` | Our Team | RigidLuxe Packaging (30) | Our Team | 4 | 0 | 121 | 7 | 9 | 640 | 保留 |
| `top-10-dry-fruit-box-manufacturers.html` | Top 10 Dry Fruit Box Manufacturers | RigidLuxe Packaging (56) | Top 10 Dry Fruit Box Manufacturers: A Buyer&#x27 | 7 | 0 | 135 | 19 | 13 | 3672 | 保留 |
| `top-10-shoe-box-manufacturers.html` | Top 10 Shoe Box Manufacturers | RigidLuxe Packaging (51) | Top 10 Shoe Box Manufacturers: A Buyer&#x27;s Sh | 7 | 0 | 135 | 19 | 13 | 3367 | 保留 |
| `top-10-wine-box-manufacturers.html` | Top 10 Wine Box Manufacturers | RigidLuxe Packaging (51) | Top 10 Wine Box Manufacturers: A Buyer&#x27;s Sh | 7 | 0 | 135 | 19 | 13 | 3521 | 保留 |
| `two-piece-rigid-boxes.html` | Two-Piece Rigid Boxes | RigidLuxe Packaging Co., Ltd. (53) | Two-Piece Rigid Boxes | 12 | 0 | 126 | 8 | 12 | 1171 | 保留 |
| `warehouse-shipping.html` | Warehouse, Packing &amp; Export Shipping | RigidLuxe Packagi (62) | Warehouse &amp; Shipping | 4 | 0 | 122 | 7 | 9 | 718 | 保留 |
| `watches-packaging.html` | Watch Packaging | Custom Rigid Box Packaging Solutions | ... (60) | Watch Packaging | 5 | 0 | 125 | 7 | 9 | 1019 | 保留 |
| `what-are-rigid-boxes.html` | What Is a Rigid Box? | RigidLuxe Packaging Co., Ltd. (52) | What Is a Rigid Box? | 4 | 0 | 125 | 9 | 14 | 812 | 保留 |
| `why-choose-us.html` | Why Choose Us | RigidLuxe Packaging Co., Ltd. (45) | Why Choose Us | 14 | 0 | 125 | 8 | 11 | 1052 | 保留 |
| `wine-packaging.html` | Wine Packaging | Custom Rigid Box Packaging Solutions | R... (60) | Wine Packaging | 5 | 0 | 125 | 7 | 9 | 1029 | 保留 |
| `wrap-papers.html` | Wrap Papers | RigidLuxe Packaging Co., Ltd. (43) | Wrap Papers | 5 | 0 | 123 | 7 | 9 | 897 | 保留 |
