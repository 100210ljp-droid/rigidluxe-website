"""Inert planning briefs. A blueprint is not a published URL, offer or finished article."""
FIELDS = ['品名与唯一卖点', '用途与结构', '板材/面纸规格', '颜色、印刷与工艺', '保护内托', '打样与量产条件', '费用币种与有效期', '待确认证据与负责人']
FIELDS_EN = ['Product type / unique purpose', 'Opening and components', 'Board and wrap specifications', 'Print and finishes', 'Insert and protection', 'Sampling and production conditions', 'Quotation currency and validity', 'Missing evidence and owner']

def P(slug, family, name, keyword, sources, gate, state='结构差异化 brief'):
    return dict(slug=slug, family=family, name=name, keyword=keyword, sources=sources, gate=gate, state=state)

def links(slug, ids):
    assert slug not in ids and all(i in IDS for i in ids), (slug, ids)
    return list(ids)

# Each row describes a distinct decision or interface. Rows with the same copy are not launch-ready.
PRODUCTS = [
    P('/two-piece-rigid-boxes/', 'PRODUCT', '两片式硬盒', 'two piece rigid box manufacturer', ['WITS-AU'], '盖和底配合方向、失效力、内托、打开方式、盒壁板厚与包边测试；不能与带铰链或磁吸产品同日承诺。'),
    P('/magnetic-closure-rigid-boxes/', 'PRODUCT', '磁吸闭合硬盒', 'magnetic rigid box manufacturer', ['WITS-AU','EU-PPWR'], '磁件类型/位置/极向、胶粘与闭合测试、操作风险/儿童场景、目的国与回收处置；不能只说“更环保”。'),
    P('/drawer-rigid-boxes/', 'PRODUCT', '抽屉硬盒', 'drawer rigid box manufacturer', ['WITS-AU'], '拉套管式组件、行程限位、内托抗移动、反复抽拉的配合公差、纸质或布带拉手需求。'),
    P('/book-style-rigid-boxes/', 'PRODUCT', '书型硬盒', 'book style rigid box manufacturer', ['WITS-AU'], '需辨别书形翻盖、书铰链和功能磁吸的重叠；书脊、铰链跨距、开合角度、翻页受力与磁件选用待确认。'),
    P('/collapsible-rigid-boxes/', 'PRODUCT', '折叠硬盒', 'collapsible rigid box manufacturer', ['WITS-AU'], '折叠状态及各折角、复位稳定、可拆件/磁件、组装方法、体积和装载测量；不得拿普通硬盒运费冒充折叠盒。'),
    P('/shoulder-neck-rigid-boxes/', 'PRODUCT', '肩颈式硬盒', 'shoulder neck rigid box manufacturer', ['WITS-AU'], '盖套下口台阶、颈位与提拉间隙、内容物露出高度、贴合与装填，样盒需核开合并记录摩擦掉色。'),
    P('/hinged-lid-rigid-boxes/', 'PRODUCT', '铰链翻盖硬盒', 'hinged lid rigid box manufacturer', ['WITS-AU'], '与书形、磁吸与通用翻盖的合并规则：若开合/铰接/支持功能重合不得独自上线；铰链连接强度、限位和盖板受力待确认。'),
    P('/luxury-gift-boxes/', 'STYLE', '高端礼赠套装', 'luxury gift box manufacturer', ['WITS-AU'], '礼赠场景与多件装数量、尺寸组合、外观与保护权衡；仅在有独特套装开发、内托布局或预算定位后独立。'),
    P('/jewelry-rigid-boxes/', 'STRUCTURED', '珠宝硬盒结构款', 'jewelry rigid box manufacturer', ['WITS-AU'], '首饰类别/克重、防擦伤、戒指或项链固定与取放、材料接触；如珠宝行业页同主意图则合并。'),
    P('/cosmetic-rigid-boxes/', 'STRUCTURED', '化妆品硬盒结构款', 'cosmetic rigid box manufacturer', ['WITS-AU','EU-PPWR'], '瓶罐/管/粉盘尺寸、露液、压力与取放；材料接触和外观迁移风险需条件与证据，不与行业页强行分拆。'),
    P('/perfume-rigid-boxes/', 'STRUCTURED', '香水硬盒结构款', 'perfume box manufacturer', ['WITS-AU','EU-PPWR'], '瓶形、瓶颈内托、芳香液体风险、运输和高温场景、装填公差；不能仅凭名称独立于香氛行业页。'),
    P('/apparel-rigid-boxes/', 'STRUCTURED', '服装硬盒结构款', 'apparel rigid box manufacturer', ['WITS-AU'], '折叠布品或配件尺寸、束带/防潮层、开合受压、运输装载；先与时尚行业同意图验证，不做低质重页。'),
]

INDUSTRIES = [
    P('/jewelry-packaging/', 'INDUSTRY', '珠宝包装采购方案', 'jewelry rigid box supplier', ['WITS-AU'], '首饰类别/数量/预算、安全风险（公开测试问题，不编保护保证）；与珠宝结构款以 SERP 和证据择一并设重定向预案。'),
    P('/cosmetic-packaging/', 'INDUSTRY', '彩妆包装采购方案', 'cosmetic rigid box supplier', ['WITS-AU'], '容器形状/尺寸、运输环境、内容物接触与外观；不凭彩妆名称推断合规。'),
    P('/skincare-packaging/', 'INDUSTRY', '护肤品包装采购方案', 'skincare rigid box supplier', ['WITS-AU'], '瓶/罐组合、避光或防压是否有证据、成套拆盒次序；不能开空泛减塑副页。'),
    P('/perfume-packaging/', 'INDUSTRY', '香水包装采购方案', 'perfume rigid box supplier', ['WITS-AU'], '瓶肩与底座、内托适配、多种香型的装填/包装稳定性；核不同国家/内容物的合规与材料接触。'),
    P('/fashion-apparel-packaging/', 'INDUSTRY', '时尚服装包装采购方案', 'fashion packaging supplier', ['WITS-AU'], '服装尺寸、配饰/软袋、内托纸、折痕和回弹/防潮；仅与结构页不同的选型和测样内容。'),
    P('/luxury-gift-packaging/', 'INDUSTRY', '奢华礼赠包装采购方案', 'luxury gift packaging supplier', ['WITS-AU'], '先与 style 合并审计；礼赠场合、多件保护、批次组合和个性化决策须有实样证据。'),
    P('/electronics-packaging/', 'INDUSTRY', '电子配件包装采购方案', 'electronics rigid box supplier', ['WITS-AU'], '仅限核实适合的消费电子/配件，范围不自动包括电池。静电、跌落、堆码、运输标识与保修贴须核; 不能声称工业/医疗认证。'),
    P('/consumer-goods-packaging/', 'INDUSTRY', '消费品包装采购方案', 'consumer goods rigid box supplier', ['WITS-AU'], '大众如何成为差异？先拆香氛/护理/电子/葡萄酒等 MECE 子细分，若仍是结构拼接或空集合暂不独立。'),
    P('/corporate-gift-packaging/', 'INDUSTRY', '企业礼赠包装采购方案', 'corporate gift box supplier', ['WITS-AU'], '礼品组合、多品内托、不同批次品牌版本、配送和可回收包装；个人化不是必然经济可做。'),
    P('/premium-retail-packaging/', 'INDUSTRY', '高端零售包装采购方案', 'retail rigid box supplier', ['WITS-AU'], '区别于礼赠，重货架展示、有限陈列/取放、条件易读、门店补货和尺寸组合；须实际渠道规格支撑。'),
]

MATERIALS = [
    P('/materials-and-finishes/', 'RESOURCE_HUB', '材料与饰面总览', 'rigid box materials', ['EU-PPWR'], '总览供分配主题，真实规格以板上实测为准；芯片板/灰板术语在各地未必恰好对应同一物性。'),
    P('/paper-and-board/', 'MATERIAL', '纸板与板厚选型', 'rigid box board thickness', ['EU-PPWR'], '区分 greyboard、chipboard、surface paper/core board 用语；克重/厚度/含水/挺度/重量不为通用常数。'),
    P('/wrap-papers/', 'MATERIAL', '包面纸选择', 'rigid box wrap paper', ['AU-PACK'], '原纸供应与可核认证链、纹理/覆膜/贴合后变化与不同基材适配待核。'),
    P('/surface-finishes/', 'MATERIAL_HUB', '表面饰面架构', 'luxury box finishes', ['EU-PPWR','AU-PACK'], '起样看可用组合和色彩，表面接触/摩擦/迁移与来源；无证不承诺回收或堆肥。'),
    P('/inserts/', 'MATERIAL_HUB', '结构与保护内托', 'custom die cut packaging insert', ['WITS-AU'], '适用是否纸质/泡沫/EVA、物理密度与厚度、接触防擦、保护测试；工厂真实承制范围未核。'),
    P('/hot-foil-stamping/', 'FINISH', '烫印与颜料箔', 'foil stamped rigid boxes', ['WITS-AU'], '需有实机照片与项目验证；冷热箔、纸面 acceptability、版费与最低经济批量。'),
    P('/embossing-debossing/', 'FINISH', '压凸与压凹', 'embossed rigid box', ['WITS-AU'], '需工具/压印支撑与表面厚度、设计线宽等实际规则；两种效果合页避免机械拆词。'),
    P('/matte-gloss-lamination/', 'FINISH', '哑光、亮光与触感覆膜', 'soft touch lamination', ['EU-PPWR','AU-PACK'], '需已确认薄膜种类、摩擦与耐候/易污、表面接触及可拆可回收证据；不能以 touch 代性能。'),
    P('/spot-uv-and-varnish/', 'FINISH', '局部 UV 与上光', 'spot uv rigid box', ['EU-PPWR'], '需确认可承印纸材、效果耐磨/迁移、耐划及返工限制；不假设所有油墨均可食品接触。'),
]

BUY = [
    P('/how-to-order/', 'BUYING', '下单工作流', 'custom rigid box quote', ['OWN-GATE'], '流程咨询→DFM/报价→样盒→修改→批准→量产→检查→出口，每节点范围、责任人及凭据实测后再称全流程或有交期。'),
    P('/custom-box-samples/', 'BUYING', '样盒类型与批准', 'rigid box sample process', ['OWN-GATE'], '样盒可确认结构、材料、效果、测试或产前批准；同批生产样实际提供/核对方法待核。'),
    P('/rigid-box-moq/', 'BUYING', 'MOQ 条件页', 'rigid box moq', ['OWN-GATE'], '不公布未经工厂确认的统一件数、折扣或不同尺寸能否混单；分结构与工艺的 MOQ 列位置。'),
    P('/custom-rigid-box-pricing/', 'BUYING', '材料/尺寸/数量/保护费用影响', 'custom rigid box cost', ['OWN-GATE'], '不提供通用 USD 单价、汇率或已核准费率；可列为报价变量和交付理解。'),
    P('/custom-rigid-box-design/', 'BUYING', '设计与 DFM', 'rigid box design service', ['OWN-GATE'], '先确认是否承接真实设计、谁拥有图纸及结构版权、结构样是否供核。'),
    P('/bulk-orders/', 'BUYING', '量产与批次管理', 'rigid box wholesale', ['OWN-GATE'], '成批可用质检、放行/异常/库存与复购条件待确认。未证不称库存批发。'),
    P('/importing-rigid-boxes/', 'BUYING', '国际采购与国际清关概览', 'how to import rigid boxes from china', ['EU-PPWR','UK-EPR'], '原产、角色、目的地、材质、HTS/CN、关税和产品检验分项；不在正式文案给无源税率。'),
    P('/export-packaging-and-shipping/', 'BUYING', '出口纸箱、装运与交期边界', 'rigid box shipping cost', ['OWN-GATE'], '样品/货物体积、MOQ 装载、包装验收、目的国路线、清关与成本变量待核；DDP/EXW 等合同义务不混用。'),
    P('/custom-printing/', 'BUYING', '印刷与图稿准备', 'custom printed rigid boxes', ['OWN-GATE'], '确定印刷方式/色彩/打样而不是所有工艺一概印版；图稿可含专色字体大小及多语种问题。'),
]

MANUFACTURING = [
    P('/manufacturing-process/', 'FACTORY', '制造流程', 'rigid box manufacturing process', ['OWN-GATE'], '只在确认工厂实际流程后编；拟列开料/印刷/裱纸/贴角/包边/装磁/内托/终检，不是绝对顺序。'),
    P('/quality-control/', 'FACTORY', '检验计划与质量边界', 'rigid box quality control', ['OWN-GATE'], '需工序真实检验方法、样本/接受标准、原料/成品放行、追溯数据；不把第三方检测保证写在本厂。'),
    P('/about/', 'FACTORY', '真实公司介绍', 'rigid box factory', ['OWN-GATE'], '法人、主体地址、历史、工厂面积/人员、股东或品牌未取得；网站不得编实体或近厂照片。'),
    P('/why-choose-us/', 'FACTORY', '客户验证与边界', 'rigid box manufacturer china', ['OWN-GATE'], '可核实行动如下一工作步骤：样品/范围/报价/交付。避免“全行业最多”无据语。'),
    P('/oem-odm-manufacturing/', 'FACTORY', 'OEM / ODM 服务', 'oem rigid box manufacturing', ['OWN-GATE'], '定义是否按图制造、结构开发/模具归属、白样、授权包装/保密、复购与大货公差；OEM/ODM不保证。'),
    P('/global-packaging-solutions/', 'FACTORY', '国际市场与出口服务', 'global rigid box supplier', ['WITS-AU','EU-PPWR','UK-EPR'], '已核实出口国家、地区合规、出口单据和本地支持尚未取得；不准编国家页或服务库存。'),
]

GUIDES = [
    P('/guides/what-are-rigid-boxes/', 'GUIDE', '什么是硬盒以及和折叠纸盒的区别', 'what is a rigid box', ['WITS-AU'], '说明灰板骨架、包纸与内托；folding carton 不等同瓦楞邮寄箱。结构例图须注明真实/概念。'),
    P('/guides/rigid-box-structure-selector/', 'GUIDE', '硬盒结构与开合选型', 'types of rigid boxes', ['WITS-AU'], '以结构组件图和决策矩阵区分二片、磁吸、书形、抽屉、折叠；不要强迫每个同义结构独立。'),
    P('/guides/rigid-box-dfm-rfq/', 'GUIDE', '设计可行性、尺寸测量与 RFQ 输入', 'rigid box quote', ['OWN-GATE'], '可给输入清单，不许填现成价格/公差；外/内尺寸、净空、数量性质、应用、重量和目的地分别列。'),
    P('/guides/board-paper-thickness/', 'GUIDE', '纸板克重、厚度和包面后变化', 'rigid box board thickness', ['OWN-GATE'], '核对材质参数标准/来源及实际可采规格；mm、in、gsm 不自动换算成强度。'),
    P('/guides/foam-versus-paper-inserts/', 'GUIDE', '泡沫和纸质内托取舍', 'paper insert vs foam insert', ['EU-PPWR','AU-PACK'], '须提供真实内托材料/性能、保护目标、成本变量和处置条件。不能只比视觉或环保口号。'),
    P('/guides/sampling-and-production-approval/', 'GUIDE', '首样到生产的放行流程', 'rigid box sample process', ['OWN-GATE'], '报样、修版、签样、量产首检/终检证据、返工/索赔边界，未核不得说同批生产样或免费打样。'),
    P('/guides/rigid-box-cost-factors/', 'GUIDE', '硬盒报价中的尺寸、数量、结构和饰面', 'what affects rigid box price', ['OWN-GATE'], '不编抽样金额、不计固定值。页表列变量和不同询价的可比条件。'),
    P('/guides/artwork-and-preflight/', 'GUIDE', '图稿、预检、专色与多语言包装', 'packaging artwork checklist', ['OWN-GATE'], '说明字体/专色/方向、授权、保密、不同工艺的二次审样的通用依据；不要未经验收取画由AI印刷。'),
    P('/guides/import-costs/', 'GUIDE', '进口成本与交付条款的预算边界', 'rigid box import cost', ['EU-PPWR','UK-EPR'], '分出厂、国际运费、结关税/增值税、其他费用；税号/关税/承担角色随商品与目的国核对。'),
    P('/guides/export-documentation/', 'GUIDE', '国际采购文件与验收清单', 'rigid box export documents', ['OWN-GATE'], '提单/发票/装箱单/原产地/批准记录为类别参考，实际哪些适用与哪些由谁提供须合同确认。'),
]

# Product and channel verification gates are maintained in planning.py.

TOOLS = [
    P('/templates/packaging-brief/', 'TEMPLATE', '采购简报模板', 'rigid box specification', ['OWN-GATE'], '填入结构、客户项目需要、重量、尺寸/单位、数量性质及目的地；不填写单价、MOQ 或交期。'),
    P('/templates/artwork-release/', 'TEMPLATE', '图稿与放行记录模板', 'packaging quality checklist', ['OWN-GATE'], '待签署字段仅规划；不得宣称有GDPR等隐私担保。'),
]
