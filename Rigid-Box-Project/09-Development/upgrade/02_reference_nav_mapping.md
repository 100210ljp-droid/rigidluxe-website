# 参考站 → 本站 导航 / 页面映射（执行书表 1 对应交付）

- 参考站：`https://jsbrandpacking.com/`（抓取日期 2026-12-24，Playwright 渲染后取 DOM，共 29 个可见菜单项、168 个站内链接）
- 抓取原始数据：`09-Development/_ref_nav.json`
- 处理方式代码：**保 = 保留并改造**｜**合 = 合并到其他页**｜**转 = 转用途并入行业/盒型页**｜**不 = 不适用**｜**新 = 本站新建**｜**待 = 缺证据暂不上线**

## 1. 参考站一级菜单 → 本站去向

| 参考站菜单 | 参考站子项 | 本站去向（URL） | 处理 | 说明 |
|---|---|---|---|---|
| Paper Box（按用途的纸盒） | Apparel / Electronics / Cosmetic / Beauty & Skincare / Perfume / Wine / Health / Chocolate & Coffee | 转入 `By Industry` 行业页：`fashion-apparel-packaging.html`、`electronics-packaging.html`、`cosmetic-packaging.html`、`skincare-packaging.html`、`perfume-packaging.html`、`wine`（新建 `wine-packaging.html`）、`chocolate`（新建 `chocolate-packaging.html`）、`health`（新建 `health-packaging.html`） | 转 | 执行书要求“参考站 Paper Box 按用途转入行业页”；本站行业页为向量化入口，不照搬参考站 URL |
| Gift Box（按结构的礼盒） | Folding / Book Type Magnetic / Drawer / Lid And Bottom / Flip-top / Christmas | 转入 `Rigid Boxes` 结构页：`collapsible-rigid-boxes.html`（对应 Folding）、`magnetic-closure-rigid-boxes.html`（对应 Book Type Magnetic）、`drawer-rigid-boxes.html`、`two-piece-rigid-boxes.html`（对应 Lid And Bottom）、`hinged-lid-rigid-boxes.html`（对应 Flip-top）；Christmas 归节庆用途 → 标记“待” | 转 | 结构页已全部存在，无需新建；节庆礼盒做“季节限定”说明，独立页待素材与案例到位后上线 |
| Corrugated Box（瓦楞箱） | Clothing / Shoe / Craft & Gift / Mailing / Fruit / Personal Care / Small Appliance | 不建独立瓦楞分类页；瓦楞作为“外箱/运输箱”并入 `logistics-planning.html` 与外箱说明；Fruit 已有 `top-10-dry-fruit-box-manufacturers.html` 文章，Fruit 行业页标“待” | 不 / 待 | 本站定位是高端硬盒（rigid box），瓦楞整箱不是主营；避免稀释硬盒定位。执行书“瓦楞/纸袋/辅料逐项标记”要求已在本表覆盖 |
| Paper Bag（纸袋） | Gift Bags / Shopping Bags / Kraft Paper Bags / packaging materials | 不建；纸袋作为“配套辅料”并入 `ribbon-accessories` 类目与 FAQ 说明；`packaging materials` 归入 `Materials & Finishes Library` | 不 | 同上，非核心品类，避免错误承诺能力 |
| About | Our Factory / Certificates / Exhibition / Customer Reviews / CEO | `factory.html`、`certificates.html`（新建，仅在有证据时显示）、`exhibitions.html`（新建，待真实资料）、`customer-reviews.html`（新建，仅“获准公开”评价）、`about.html` | 合 / 新 | 缺真实资料的页面上线时不进主导航，仅保留 URL 并在页内说明“资料核实中” |
| Services | Custom Process / Inquiry / Design Confirmation / Sample or Bulk Order Confirmation / Packaging Printing / Surface Finished & Feature / Box Die Cutting & Forming / QC Inspection & Packing / Shipping & After-sales Service / Custom Paper Box / Custom Paper Bag / FAQs / Get Quote | 拆入 8 个主菜单：`custom-process.html`、`quote.html`、`custom-rigid-box-design.html`、`sampling-and-production-approval.html`、`custom-printing.html`、`surface-finishes.html`、`manufacturing-process.html`、`quality-control.html`、`logistics-planning.html`、`oem-odm-manufacturing.html`、`custom-box-samples.html`、`quote.html`、`faqs.html`（新建汇总） | 合 | 参考站把服务项全塞进一个下拉，本站按“结构/行业/定制/工厂/服务/资源”分散，降低菜单密度 |
| Custom Process | Inquiry / Design Confirmation / Sample or Bulk Order Confirmation / Packaging Printing / Surface Finished & Feature / Box Die Cutting & Forming / QC Inspection & Packing / Shipping & After-sales Service | 与上一行相同，不单独建“Custom Process”一级菜单；映射到 `how-to-order.html` + `custom-process.html` | 合 | 本站把流程归到 `Our Factory → Manufacturing Process` 与 `Services → Custom Process` 两处 |
| 参考站二级重复项（Paper Box / Gift Box / Corrugated / Paper Bag / About / Services / Custom Process 在移动端展开时重复出现） | — | 本站移动端改为 8 组手风琴，不重复渲染同一菜单 | 合 | 消除参考站移动端菜单冗余 |
| 联系与页脚 | 地址 / 电话 / 邮箱 | 页脚保留地址、邮箱、电话、WhatsApp、微信群二维码；新增 8 列页脚导航 | 保 | 页脚信息保持原有口径，不新增未核实地址/电话 |

## 2. 本站 8 个主菜单 → 页面去向（执行书表 1）

| 主菜单 | 子项 | 对应 URL | 现有状态 |
|---|---|---|---|
| **Rigid Boxes**（盒型） | Magnetic Closure / Two-Piece / Drawer / Book-Style / Collapsible / Shoulder Neck / Hinged Lid / Round / Rigid Gift / Custom Shaped | `magnetic-closure-rigid-boxes.html`、`two-piece-rigid-boxes.html`、`drawer-rigid-boxes.html`、`book-style-rigid-boxes.html`、`collapsible-rigid-boxes.html`、`shoulder-neck-rigid-boxes.html`、`hinged-lid-rigid-boxes.html`、`round-rigid-boxes.html`、`rigid-gift-boxes.html`、`custom-shaped-boxes.html` | 前 7 个已存在；**Round / Rigid Gift / Custom Shaped 为新建**（内容基于结构常识 + 待工厂确认项，先做“可上线说明页”） |
| **By Industry**（行业） | Jewelry / Perfume / Cosmetics / Skincare / Apparel / Chocolate / Wine / Watches / Electronics / Candles / Hats / Shoes / Hair Extensions / Luxury Gift | 14 个行业页 | 已存在 10 个：jewelry / perfume / cosmetic / skincare / fashion-apparel / electronics / luxury-gift / consumer-goods / corporate-gift / premium-retail；**新建 4 个**：`chocolate-packaging.html`、`wine-packaging.html`、`watches-packaging.html`、`candles-packaging.html`、`hats-packaging.html`、`shoes-packaging.html`、`hair-extensions-packaging.html`（共 7 个新建，使行业入口达到 14 项）；`consumer-goods`/`corporate-gift`/`premium-retail` 保留为“综合场景”入口 |
| **Customization**（定制） | Materials & Finishes Library / Printing / Foil Stamping / Embossing & Debossing / Inserts / Magnets / Ribbon & Accessories / Sustainable Packaging | `materials-and-finishes.html`（含新建材料样品库）、`custom-printing.html`、`hot-foil-stamping.html`、`embossing-debossing.html`、`inserts.html`、`magnets.html`（新建）、`ribbon-accessories.html`（新建）、`sustainable-packaging.html`（新建） | 前 5 项存在；后 3 项新建（Magnets / Ribbon & Accessories / Sustainable Packaging） |
| **Our Factory**（工厂） | Overview / Factory Tour / Equipment / Manufacturing Process / Quality Control / Certificates / Warehouse & Shipping / Factory Videos | `factory.html`、`factory-tour.html`（新建）、`equipment.html`（新建）、`manufacturing-process.html`、`quality-control.html`、`certificates.html`（新建）、`warehouse-shipping.html`（新建）、`factory-videos.html`（新建视频中心） | 已在：factory / manufacturing-process / quality-control；**新建 5 个**（其中 Certificates / Factory Videos 资料未齐时页面标注“资料核实中”，不进主导航直链，仅从工厂页进入） |
| **Our Work**（作品） | Product Gallery / Packaging Case Studies / Customer Reviews | `gallery.html`、`packaging-case-studies.html`（新建）、`customer-reviews.html`（新建） | `gallery.html` 已存在；案例中心与评价页新建，**案例为空时隐藏导航项**，原创设计归入 `Design Concepts` |
| **Services**（服务） | OEM & ODM / Structural Design / Samples / Wholesale & Bulk Orders / Custom Process / Shipping & Delivery / FAQs | `oem-odm-manufacturing.html`、`custom-rigid-box-design.html`、`custom-box-samples.html`、`bulk-orders.html`（升级为 大客户采购专区 B）、`custom-process.html`（新建）、`shipping-delivery.html`（新建运输优化中心 D）、`faqs.html`（新建汇总） | 前 4 项存在（bulk-orders 需扩建）；新建 3 个 |
| **Resources**（资源） | Blog / Buying Guides / Packaging Knowledge / Material Guides / Cost & Pricing / Shipping Tools / Downloads | `blog.html`、`guides.html`、`packaging-knowledge.html`（新建）、`materials-and-finishes.html`、`rigid-box-cost-pricing.html`（新建成本报价中心 A，含 6 主题）、`packaging-shipping-tools.html`（新建，含 CBM 计算器）、`downloads.html`（新建） | 前两项存在；后 5 项为新建/扩建 |
| **About & Contact**（关于与联系） | Company / Team / Exhibitions / Why Choose Us / Contact Us | `about.html`、`team.html`（新建，资料待补）、`exhibitions.html`（新建，资料待补）、`why-choose-us.html`、`contact.html`（新建联系页，含地图/邮箱/电话/WhatsApp）+ `quote.html` | about / why-choose-us / quote 存在；team / exhibitions / contact 新建，其中 team 与 exhibitions 资料不足时不进主导航 |

> 主导航落地原则（执行书明确要求“无内容栏目暂不显示”）：导航构建函数只渲染以下两类——① 目标页面存在；② 该栏目标记为 `live`。截止本表，下列新页将在本次升级中写明内容并上线：Round / Rigid Gift / Custom Shaped、Chocolate / Wine / Watches / Candles / Hats / Shoes / Hair Extensions、Magnets / Ribbon & Accessories / Sustainable Packaging、Factory Tour / Equipment / Warehouse & Shipping、Case Studies / Reviews、Custom Process / Shipping & Delivery / FAQs、Packaging Knowledge / Cost & Pricing / Shipping Tools / Downloads、Contact。`Certificates`、`Factory Videos`、`Team`、`Exhibitions`、`Customer Reviews` 五页因缺真实资料，先建页面但**不进主导航直链**，仅在工厂/关于页内以“资料核实中”占位说明出现，符合“缺资料模块暂不上线”要求。

## 3. 站点结构对比（参考站 vs 本站）

| 维度 | 参考站 jsbrandpacking.com | 本站升级后 |
|---|---|---|
| 一级菜单数 | 6 个主菜单 + 2 个顶部按钮（Search / Get Quote） | 8 个主菜单（执行书表 1）+ 独立 `Get a Quote` 按钮 |
| 菜单层级 | 2 级（主项 → 子项），子项按品类混排 | 3 级：主菜单 → 分组标题 → 链接（多列） |
| 移动端 | 菜单展开后重复渲染同一批链接 | 手风琴分组，一次只展开一组，保留键盘/触屏可操作 |
| 行业与结构 | 混在 Paper Box / Gift Box 下 | 分离：盒型归 `Rigid Boxes`，行业归 `By Industry` |
| 资源层 | 无独立博客/指南 | `Resources` 独立 8 项（Blog / Guides / Knowledge / Material Guides / Cost & Pricing / Shipping Tools / Downloads） |
| 信任层 | 客户评价、证书直接放首页 | 无证据不展示；证书/评价/案例进“资料核实中”，获准公开后才上线 |
| 搜索 | 顶部 Search 图标 | 站内搜索（header 就地搜索框 + 结果页/锚点过滤），无结果提示 |
| 面包屑 | 有 | 保留并增强为全站统一 Breadcrumb + BreadcrumbList 结构化数据 |
