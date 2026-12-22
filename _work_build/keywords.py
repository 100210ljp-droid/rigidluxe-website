"""Search demands to validate; no fabricated volume, KD, CPC or live rank. Site is a planning dataset only."""
GROUPS = {
"核心制造商":[
"rigid box manufacturer","custom rigid box manufacturer","rigid box factory","rigid box supplier","rigid packaging manufacturer","custom rigid packaging manufacturer","custom packaging manufacturer","rigid box manufacturing company"],
"产品与结构":[
"magnetic rigid box manufacturer","two piece rigid box manufacturer","drawer rigid box manufacturer","book style rigid box manufacturer","collapsible rigid box manufacturer","shoulder neck rigid box manufacturer","hinged lid rigid box manufacturer","luxury gift box manufacturer","jewelry rigid box manufacturer","cosmetic rigid box manufacturer","perfume box manufacturer","apparel rigid box manufacturer","custom luxury packaging boxes","custom rigid boxes","magnetic closure boxes","magnetic gift boxes","rigid cosmetic boxes","rigid perfume boxes","rigid jewelry boxes"],
"商业采购":[
"custom rigid boxes wholesale","rigid boxes bulk order","rigid box factory direct","custom rigid box supplier","wholesale luxury rigid boxes","rigid box maker","custom box manufacturer","custom boxes wholesale","packaging supplier China","custom packaging for brands","oem rigid box manufacturing","odm rigid packaging","private label rigid boxes","wholesale rigid boxes"],
"成本指南":[
"custom rigid box cost","rigid box pricing","rigid box moq","rigid box sample cost","rigid box production time","rigid box shipping cost","rigid box manufacturer china","custom rigid box price","rigid box wholesale price","how much are custom rigid boxes","rigid box lead time","rigid box die cut cost","rigid box duty","rigid box shipping from china","how to import rigid boxes from china"],
"材料工艺":[
"rigid box materials","greyboard rigid boxes","magnetic box packaging","luxury box finishes","foil stamped rigid boxes","custom foam inserts","specialty paper rigid boxes","rigid box board thickness","rigid box wrap paper","chipboard rigid box","kraft rigid boxes","textured paper packaging","matte lamination boxes","gloss lamination boxes","soft touch lamination","embossed rigid box","debossed rigid boxes","spot uv rigid box","eva foam insert","xpe foam packaging","ixpe packaging","rigid box paperboard insert","custom die cut packaging insert","velvet insert jewelry box","eco friendly rigid box","recyclable rigid boxes","recycled paper gift boxes","collapsible magnetic box packaging"],
}

# intent classification is research hypothesis, not observed SERP evidence.
INTENTS = {
"核心制造商":("Commercial investigation / 商业调研","供应商比较与能力核验","首页（主制造词）；独立指南承接发现研究主意图","区分找中国工厂 vs 本地供应商，避免把每个同义词都算成高购买意图"),
"产品与结构":("Commercial investigation / 以选型为前置的比较","结构用途、规格和采购可行性评估","核心规范独立、应用/式样合并；参数未证前标规划","应用型名称不是结构互斥；产品型词与款式/行业词可能同 SERP"),
"商业采购":("Transactional / Commercial","价格量、供应身份、是否接受定制/批采","采购/报价主路径或符合商品的页；不另造近义重复","直接找批发者需核实业务词；批发/库存/供样承诺未通不得声称"),
"成本指南":("Informational / Commercial research","询价前预算或进口成本估算","指南页；在无已确认区间时不编价格","供应商词可能比问题词更直接转化，两者须按实际 SERP 定"),
"材料工艺":("Informational / Commercial investigation","为什么选、如何影响使用与成本、供应商选择","技术/材料工艺指南与有真实规格的款式页","成分、密度和认证不可猜测；纯词典需求可以单文而非每词一页"),
}
SHARED = ["Country / Region","Search Volume","Volume Period","Keyword Difficulty","Search Intent","CPC","SERP Competition","Related Keywords","Recommended Page Type","Priority","Data Source","Data Status","Notes","Observed SERP Features","Reviewer"]
VALUE_FIELDS = SHARED[:3] + ["Keyword Difficulty","CPC","SERP Competition","Data Source","Volume Period","Data Status"]
PLACEHOLDERS = ["未取得；不计为0","未取得；不计为0","未取得；不计为0","未核；不计为0","未核；不计为0","未判；不计为0","未执行本项目关键词工具查询","不适用（无实测月区间）","D4：研究候选；待标准化采集"]

# Additional evidence-aware queries. Matching is one candidate hypothesis; users still need workflow where SERP is unknown.
EXTRA = [
 ("核心制造商","custom rigid box manufacturer china","commercial","首页", "China sourcing alternatives / 具体源头比较","A 优先级待测：与主站同核心业务"),
 ("产品与结构","custom magnetic closure box manufacturer","commercial","磁吸结构型页", "磁力/开启/法规与材质区分","B 按量验证；先磁吸术语测试而非直接造同义新页"),
 ("产品与结构","rigid box supplier for cosmetics","commercial","化妆品应用页", "与普通结构页区分为结构要求而非重叠","B 应用样盒验证"),
 ("商业采购","custom magnetic boxes small batch","commercial","磁吸结构页/打样指南", "样盒与MOQ条件，不提供未经确认小单门槛","B 先看小单询价质量"),
 ("商业采购","branded rigid packaging supplier","commercial","OEM/ODM 服务", "标签/品牌图案 vs 来样结构复制","B 验证是否采购/竞争调研"),
 ("商业采购","rigid box supplier for importers","commercial","采购与批发支持页", "进口商条款与单据；不可暗示零售库存","B 需求待核"),
 ("成本指南","what affects rigid box price","informational","价格影响因素指南", "询价输入项/总额比较","A 高意图问题，按采购指南布局"),
 ("成本指南","custom rigid box quote","transactional","/quote/", "报价/RFQ，不承诺立即在线价格","A 高优先级，必须实际可用表单"),
 ("成本指南","rigid box sample process","commercial","打样流程", "首样→批准→量产","B 样期费用须确认"),
 ("成本指南","foam insert packing cost","informational","内托类型与定制采购", "把包装保护与成本配合比较","C 低优先，须排除发泡机/化工词"),
 ("材料工艺","how thick is rigid box greyboard","informational","纸板/厚度指南", "千分英制/公制转换，不把定制板统一定死","B 工程问题"),
 ("材料工艺","soft touch lamination durability","informational","覆膜指南", "摩擦/耐候/测试边界","B 验证证据和材料来源"),
 ("材料工艺","paper insert vs foam insert","commercial","内托设计指南", "保护、外观与回收权衡","A 采购选型较独特"),
 ("材料工艺","foil stamping vs embossing","informational","装饰工艺指南", "选风格/同面效果与成本","B 工艺细查"),
 ("材料工艺","fsc paper rigid boxes","commercial","纸张/FSC证认边界", "未确认认证不得写供应FSC","C 先验证材料/链路；避免混入FSC纸品牌词"),
 ("材料工艺","recyclable magnetic rigid box","informational","设计与回收性指南", "材料/磁件/复膜分开可拆","B 研究而不是环保保证"),
 ("商业采购","rigid packaging for luxury retail","commercial","高端零售应用", "精品诉求不是自动“made in”","B 应用文或B2B页面"),
 ("商业采购","custom electronic gift packaging","commercial","电子产品应用页", "装置保护/保修贴/运输实核","B 电子细需"),
 ("成本指南","packaging duty on paper boxes","informational","进口与关税指南", "税号/原产地/两国条约再算","B 需核官方归属；不编税率"),
 ("成本指南","how to ship rigid boxes overseas","informational","海运与出口文件", "体积重量/路线/条款","A 检验出口方案是否完整"),
 ("核心制造商","custom rigid boxes for importers","commercial","英文采购页", "进口商的折扣、文件、样品/混装","B 与“进口商”近义归并"),
]

# Correct supplementary phrases with audit boundaries.
PATCH = {
"custom boxes wholesale":("商业采购","custom boxes wholesale","commercial","仅在有专属行业/应用内容或有证据时；否则由核心盒型及商业页承接","可能瓦楞/邮寄箱多，须查SERP而非见词即收"),
"foil stamped rigid boxes":("材料工艺","foil stamped rigid boxes","commercial","工艺选型页（小量生产证据）","与 hot foil stamping rigid boxes 可能同意图；主词先测"),
"rigid box wholesale price":("成本指南","rigid box wholesale price","commercial","采购/价格指南，单列变体；避免第二首页","待明确成交条款、量价条件"),
"recyclable rigid boxes":("材料工艺","recyclable rigid boxes","informational","材料回收性/环保采购指南","不把可回收等同可堆肥或已认证，也不夸产品"),
"recycled paper gift boxes":("材料工艺","recycled paper gift boxes","commercial","纸张/材料应用指南","成分百分比/供应链证据必要"),
}

GEO_QUERIES = [
("Who manufactures custom rigid boxes?","来源/身份核验型商业调研","实体档案+真实项目链，首屏可追溯", "本司企业身份资料为主","待填已验证法定名称、厂址、工序与有效证明；不得用行业定义冒充本司实体。","A 验证性回答"),
("Where can I buy custom rigid boxes in bulk?","国际采购比较","采购/Bulk process + MOQ+Shipping", "采购与样品页；拒绝编造最低量","真实可采条件、交付起终点、税费角色.","A 表单和真实参数"),
("How do I find a reliable rigid box manufacturer?","供应商尽调","分主题核实及来源引文和测试说明","采购核验指南","可复核资质、流程、现场、样品和运输证据，非保证哪家最好。","A 调研高意向"),
("What is the MOQ for custom rigid boxes?","预算/数量适配","结构化条件答复+工厂确认条款","MOQ/采购报价页","板厚、尺寸、结构、印版/刀模/色、工艺、包装方式、样品的联动规则。","待核"),
("How much do custom rigid boxes cost?","预算/报价条件","费用动因/范围+报价入口","价格指南","尺寸数量结构内托/工艺/模具/物流/DDP责任和税费；没有通用单价。","A 价格意图"),
("What are the different types of rigid boxes?","选型/分类研究","结构谱+简图及鉴别","独立结构/结构目录","两片、磁吸、抽屉、书形、折叠、肩颈、铰链、伸缩、蛤壳/异形/圆等，非互斥。","B 需图文实体"),
("How are luxury rigid boxes manufactured?","制造/质检/工艺知识","步骤及检验节点、物料与公差","制造流程","灰板裁切/包面/内托装配/印刷裱贴/打磨/QC/包装，最终按实际产线。","A 验证后图文"),
("How can I import rigid boxes from China?","跨境采购/责任","来源主体→归类和原产→入口规则→运输/单据","进口指南","不默认DDP含税，不把海运/空运价格当常数，不把工厂自动视为目的国责任者。","A 需各市场法源"),
("What materials are used in rigid box packaging?","材料/工艺对比","材料矩阵、规格适用及回收/接触","已核材料页","greyboard/chipboard, art/specialty纸、贴覆面、磁体/内衬；以测试或供应商数据。","A 证据待缺"),
("Which rigid box supplier offers OEM manufacturing?","制造商选择/商业调研","本司适配与能力边界、比较指南","制造商首页/OEM服务","可核 OEM/ODM定义、图纸/IP/重复印刷/订单谁负责；禁止保证‘可精准引用’。","A 待服务细则"),
("What are MOQ and sampling costs for a magnetic rigid box?","报价比较","磁吸盒结构特定变量","磁吸页/样盒页","按结构/大小、磁件、材料、交期、模具、颜色与开合/保护要求提供实际规则。","待核"),
("How do paperboard and foam inserts protect products?","保护方案比较","方案属性/重量/跌落和装运环境", "内托指南","可测承载/防擦伤/回收对比，必须做实际测试，无法说明就说明须验证。","B 保护技术"),
("Can rigid boxes be flat packed for shipping?","结构/运输比较","可折结构专页+尺寸/装载限制","折叠盒页/运输说明","可收缩件与固定结构不是同一个；需确认运输状态/安装/起订与保护。","B 询盘场景"),
("Are there differences in packaging compliance between countries?","区域/合规采购","按目的国、材料及角色划边界","国际采购资料与进口指南","EU vs UK等不混用，结合风险与文件由法务复核，不提供无来源通用答案。","A 有范围提示"),
("Which finishes are suitable for luxury paper boxes?","饰面/材料选型","覆膜、箔、UV、凹凸矩阵","饰面指南","材料/接触和回收、耐磨、开合应力；不把效果与测试作凭空保证。","B 工艺比较"),
("How do I request a rigid box sample?","下样前准备","按量/目标区/用途与版图提交通道","打样/quote页面","参考样、授权、尺寸/纸张/工艺/样盒费用和时窗与修订边界。","A 转化问题"),
]

LANG = [
 ("German","德语","/de/","德国、奥地利、瑞士德语区优先验证；其他德语渠道另证", ["德国竞争与本地高档设计/认证供给强，工艺、环保、制造工序需令人信服。奥地利和瑞士的规则不可照搬德国。"],"中高：翻译慢（长复合词、工程术语需重组），持续改资料成本大", "更看重准确参数/证据/可回收，别汉译德硬套；样盒与公差问题须专业审稿。","高：先审DE量/难与现有英语业务；只选核心制造商+2结构+样盒/报价最小聚合页，排期30日后决定是否开。","若两页先发需独立完整而非占位，hreflang全站一致；不把DACH都当德国。","德语工艺备料/技术审核与回复责任；地区标注测试，不做薄翻译。"),
 ("French","法语","/fr/","法国为首选，后续比利时、瑞士和加拿大依实际按语言而非强推地理", ["法国设计/本地工厂/法文客户服务强且文化关系敏感，有机会在环保制造工程但门槛高。"],"中高：法律/材料/商业术语及网站知识需转写，日常更新成本中高。","重设计、结构与质量，禁止令人误解本地生产；把实际来源/打样/合作角色讲在近处。","中高：看FR直接相关需求、B2B品牌决策人和法语问答成本；如试选核心制造服务+1特定结构；与英文共用图库，不复制关键词叠页。","若覆盖加拿大法语不能仅为地区重复；本地化主体关系语言、收/报文件及本地采购非自动解决。","投前法语母语审商业口语/报价，后续可预约可说明的响应窗口，不假设瞬时时区客服。"),
 ("Spanish","西语","/es/","优先测墨西哥与西班牙；行业/订单目的港再分，中南美区别研究", ["墨西哥/西语圈的价格、税/运费分层各不同；西班牙EU合规不能代替拉美。","西/南美可能受决策链、进口税、物流、支付影响，未测勿一概。"],"偏高：拉美术语/方式差异，需要多审校地区而非一键翻译；不预设只一套可覆盖所有。","可兼具购买力/工艺需求细分为假设，不将US-mid/low占全语；实物/样品图片要多地区校验。","中：对墨西哥/西班牙各测直接询问与渠道，差异不大时可先一版成熟西语和订单路由；国别只在有独特购买规格/义务才独立。","避免 x-default 与无序国家子目录；以主要语种测试优先，不为国家关键词铺繁复组合。","初期有西语客服或审核顾问，不同国家价格/税/时间表述分别展示；真实案件覆盖不准假设。"),
 ("Italian","意大利语","/it/","意大利与后续主要说意语地区的真实需求区分；瑞士义语尚缺证据", ["Moroni等高端厂/本地供应与制造生态强，须验证针对中国企业可差异化工艺诉求。"],"中：专业术语和设计语境需审校，跨域维护及内容更新成本中。","重工艺与审美，可测定制次级产能/包装内托，不是全国一律低价。","暂低：没有直接显著采购量与可持续客服证据时不独立建全栏；可试用一两个重要问答，观察后3个月再决定。","计划阶段 /it/ 空缺，未发布不生成 hreflang；不为意大利语自动新增国别。","不把多语言全站优惠包装为当地合规/本地制作；产品图与案例引用按真事。"),
 ("Japanese","日语","/ja/","日本实际需求优先，不将邻区汉文化或汉字假定可理解", ["本地日式精细礼盒与工厂供应成熟、质量/追迹与服务关系门槛高，需真实日本买手样本。"],"高：母语审校、工业术语与敬语语境，技术文件系统重建，维护与响应要求高。","重视公差、一致性、样件实物、可稳定复购，非单纯压价；表述上分清出厂与日本最终责任。","中：虽二手宽类别线索，但高精商品可能本地化；先客户试验与英日问答真实审阅。未达项目证据则仅研究不建全站。","若建立，为日语业务专用页/索引结构，实际语言是否完整可见，而不是在英文文本边缘贴句子；不独立做城市词。","优先可联络日本贸易合作方；明确JST/UTC时间与回话，包装交期不含海运/海关不误称。"),
 ("Arabic","阿拉伯语","/ar/","海湾等买手的多语言需求先核实，避免假定海湾客户都用法语或只英文", ["海湾高端礼品与本地供应、区域其他供应丰富，工艺/实物/服务是门槛；不能声称当地客户全用阿语采购。"],"高：自然润色和工程词审校不可少，RTL排版/字体/图像镜像影响与运维成本须入预算。","审美、工艺/展示、适配环境（温度/潮气）可作测试，不能认为低价覆盖所有等级。","中：待UAE/沙特/卡塔尔实际买家、竞争调研；只试核心制造商+1主结构+联系在阿语内容投入真实时启动，不扩多国薄页。","独立 /ar/ 或/ar/ae有明确定位才会采用；全站RTL布局即技术调整，规划非已实施；不用机器批量替代校对。","图文方向和数字/尺寸/单位不混排，给出时区联络；区分GCC各国实际合规，不把UAE当整个中东。"),
 ("Portuguese","葡语","/pt/","巴西与葡萄牙分别测试并选目标；葡语资源须与本地财税/商业服务实测", ["巴西物流/税与本地包装能力限制进口定位；葡萄牙EU背景不同，英文供应竞争大。"],"中高：巴西葡语/欧葡用词、税收术语和本地化维护需分开审校，不能替换开关就宣称适配。","需求价格/保护/交付因国家而异，巴西高端商家重视履约与非纯价比，葡萄牙可用为EU服务测试。","中低暂缓：不是投入最低也不是最确证；先实测BR高精工艺B2B和客户，PT附带。无持续采购线索不建。","不得以语言代码决定对税/法定内容的同一版本；若分别开巴西/葡萄牙内容按本地价值和注释审，不自动复制国家页。","客户在巴西使用葡语时提供可核付款责任和清关证据；别假定所有葡语地区可读巴西葡语。"),
]
