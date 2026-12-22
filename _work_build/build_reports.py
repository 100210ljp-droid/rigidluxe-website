"""Save complete English planning reports and inspectable project workbooks. Offline, nonpublished."""
import sys,csv,html,json,zipfile,re,hashlib
from pathlib import Path
from xml.sax.saxutils import escape
from collections import Counter
W=Path(__file__).resolve().parent; ROOT=W.parent/'Rigid-Box-Project'; WEB='/visuals'
sys.path.insert(0,str(W))
from evidence import COUNTRIES,SOURCES,WEIGHTS,A_DIMS,REV
from keywords import GROUPS,EXTRA,INTENTS,VALUE_FIELDS,PLACEHOLDERS,PATCH,GEO_QUERIES,LANG
from competitors_parsed import ROWS,FAILED
from planning import PAGES,DEDUP
from links import LINKS
from visuals import DIRS,ASSETS

def write(path,text):
    path.parent.mkdir(parents=True,exist_ok=True); path.write_text(text,encoding='utf-8')
def esc(x): return html.escape(str(x),quote=True)
def tag(i,t,v):return '{0}:{1}'.format(i,t)
def table_html(rows,headers=None):
    if not rows:return '<p>No entries in this extract.</p>'
    if headers is None:
        headers=list(rows[0]); rows=[[r[h] for h in headers] for r in rows]
    return '<div class="table-scroll"><table><thead><tr>'+''.join('<th>'+esc(x)+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+('<a href="'+esc(x)+'">'+esc(x)+'</a>' if isinstance(x,str) and x.startswith(('https://','http://')) else esc(x)).replace('\n','<br>')+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def md_table(rows,keys=None):
    if not rows:return 'No entries.'
    if keys is None:keys=list(rows[0])
    cl=lambda x:str(x).replace('|',' / ').replace('\n',' ')
    return '\n'.join(['| '+' | '.join(map(str,keys))+' |','| '+' | '.join(['---']*len(keys))+' |']+['| '+' | '.join(cl(r[k]) for k in keys)+' |' for r in rows])
def doc(title,sub,body,nav=None):
    links=' <a href="index.html">Home</a> · <a href="research-hub.html">全项目总览</a>'
    if nav: links+=' | '+' · '.join('<a href="#'+n+'">'+esc(t)+'</a>' for n,t in nav)
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+esc(title)+'</title><style>'+STYLE+'</style></head><body><main class="wrap"><p class="eyebrow">'+links+'</p><header><h1>'+esc(title)+'</h1><p>'+sub+'</p></header>'+body+'<footer>Research package · '+REV+' · Planning artefacts only; not a published site, legal advice or confirmed company profile.</footer></main></body></html>'
STYLE='''@font-face{font-family:Inter;src:local("Arial")}*{box-sizing:border-box}html{scroll-behavior:smooth;color:#22272b;background:#f4f3ef}body{margin:0;font:15px/1.7 Arial,Helvetica,sans-serif}.wrap{max-width:1320px;margin:auto;padding:34px 26px}footer{margin:40px 0 18px;border-top:1px solid #cfcfc6;padding-top:15px;color:#555}.eyebrow{font-size:12px;letter-spacing:.04em}a{color:#2c5861;text-underline-offset:3px}h1{font-size:36px;line-height:1.2;letter-spacing:-.02em}h2{margin-top:36px;font-size:24px;line-height:1.3}h3{margin-top:24px;font-size:18px}header p{font-size:17px;max-width:950px}nav.side a,nav.card a{display:block;padding:9px 0}nav.card{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px 26px}.callout{padding:18px 22px;border-left:4px solid #ac9462;background:#faf7ee;margin:22px 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(245px,1fr));gap:18px}.tile{border-top:2px solid #aa956a;padding:4px 0}.kpi{display:block;font-size:29px}.table-scroll{overflow:auto;max-height:650px;border:1px solid #d9d6ce;background:#fff;margin:18px 0}table{border-collapse:collapse;width:100%;font-size:13px}th,td{padding:10px 13px;vertical-align:top;text-align:left;border-bottom:1px solid #e2e1dc;overflow-wrap:anywhere}th{position:sticky;top:0;background:#192535;color:white;font-weight:normal;min-width:100px}td:first-child{min-width:95px}article{background:#fff;border:1px solid #d9d6ce;padding:10px 24px 24px;border-radius:6px}details{padding:12px 0;border-bottom:1px solid #d9d6ce}summary{cursor:pointer;font-weight:bold}code{overflow-wrap:anywhere;font:12px/1.7 Consolas,monospace}pre{white-space:pre-wrap;background:#f3f3ee;padding:18px;overflow:auto}input,select,button{font:inherit;max-width:100%;padding:8px;border:1px solid #96978f;background:white}button{cursor:pointer}.muted{color:#59636c}.tag{font-size:11px;background:#f3ede0;padding:3px 7px;display:inline-block}img{max-width:100%;height:auto}@media(max-width:600px){.wrap{padding:20px 16px}h1{font-size:29px}h2{font-size:22px}th,td{min-width:125px}}'''
def index_html(title,body):return doc(title,'Offline research package saved in the local project. <span class="tag">Planning only · not published</span>',body)

# Use structured factual entries only when they pass evidence qualification. Hypotheses remain explicit, not market estimates.
lab=dict(bind='D1', d3='D1 interim', k='kw')
# Assemble source references with levels kept separate.
source_rows=[dict(ID=a,Title=b,Link=c,Certainty=d,Publisher=e,Allowance=f) for a,b,c,d,e,f in SOURCES]
write(ROOT/'10-Reports/Supporting-Files/research-index.html',index_html('Planning delivery index','<p>本报告包区分正式研究报告、候选计划、创意概念与未核实数据。没有线上页面、已核实本厂证明或已采购的关键词工具数据。</p><div class="grid"><section class="tile"><b class="kpi">10</b>第一阶段：十项市场、竞品与 SEO/GEO 报告</section><section class="tile"><b class="kpi">13</b>第二阶段：架构、关键词、内链与线框规划</section><section class="tile"><b class="kpi">60</b>待上传核查的主路径候选，不是已上线网页</section><section class="tile"><b class="kpi">145</b>第四阶段规划资产，非已成图数量</section></div><h2>第一阶段 / Project 01</h2><nav class="side"><a href="01-Global-Rigid-Box-Market-Research-Report.html">01 Global Rigid Box Market Research Report</a><a href="02-Global-Target-Country-Opportunity-Ranking.html">02 Global Target Country Opportunity Ranking</a><a href="03-Global-Competitor-Analysis-Report.html">03 Global Competitor Analysis Report</a><a href="04-Global-Keyword-Research-Database.html">04 Global Keyword Research Database</a><a href="05-Search-Intent-Classification.html">05 Search Intent Classification</a><a href="06-Global-SEO-Strategy.html">06 Global SEO Strategy</a><a href="07-GEO-Strategy.html">07 GEO Strategy</a><a href="08-Multilingual-SEO-Expansion-Plan.html">08 Multilingual SEO Expansion Plan</a><a href="09-Website-Sitemap-Recommendation.html">09 Website Sitemap Recommendation</a><a href="10-90-Day-Global-SEO-and-Website-Development-Roadmap.html">10 90-Day Global SEO and Website Development Roadmap</a></nav><h2>第二阶段 / Project 02</h2><a href="architecture-hub.html">完整架构、关键词映射、内链与线框规划</a> · <a href="../06-Website-Architecture/Page-Architecture.csv">CSV 页面架构</a><h2>第三阶段 / Project 03</h2><a href="Content-Standards-and-QA.html">Standard、20项 brief、样章与三重质量审核</a><h2>第四阶段 / Project 04</h2><a href="../08-Images/visual-hub.html">视觉设计系统与 145 项素材计划</a><h2>规划核验表</h2><a href="Source-Registers.html">证据、已知局限与法规索引</a> · <a href="Research-Limitations-and-Validation.html">当前交付状态与复核说明</a>'))

write(ROOT/'10-Reports/Research-Limitations-and-Validation.html',index_html('交付范围与核验说明','<div class="callout">以下状态是计划工作簿/研究交付，不是达到发布门槛的网站、客户见证或完整文章稿。</div><h2>可用与未完成</h2><ul><li>英文研究及规划报告、CSV/JSON 工作簿已保存；计划内的页没有经过 Wordpress、表单或服务器发布。</li><li>国家七维分值是 D4 研究假设，不输出量化顺序或市场规模。50 个国别候选加一行其他市场范围，未取得完整直接数据。</li><li>24 个竞品已直接打开网站，可观察营销展示，不等于认证/产能核实，也没有实测询盘成单。</li><li>105 个关键词候选不配搜索量、KD、CPC 或最新 SERP，不将缺项当 0。新增词、金额和国际条款须后续工具或法源复核。</li><li>架构为 60 个可审阅主路径候选，重叠产品/行业、法规字段与正式首词由后续证据决定。内链核对仅证明本规划中入口存在。</li><li>方案中的 CTA、表单字段、质检和 Schema 是可执行标准或规划，不表示实际实现、测试或 AI 收录。</li><li>第四阶段素材登记包含拟议图稿，工厂槽位待真实照片；历史、设备、出口国家数与 MOQ 等没有编造。概念图和流程信息图均要明示，不伪装实景、测试或实际生产能力。</li></ul><h2>浏览器与离线文件</h2><p>HTML 是此项目的报告阅读器，不是网站模板。文件仅用本机相对链接；CSV 可用表格软件打开，JSON 为结构化数据。媒体生成源文件（如有）与规划资产需分别核对；图像生成、图库、终端复查及上传均不能由文档代替。当前文档核验未声称已做性能基准或合法合规鉴定。生成图片将标记为概念及具体审核状态，未纳入工厂或客户证明。</p>'))

# Add a source-and-design link to images hub from package nav, not external website navigation.
# English reports: source-aware, substantive but never replaced by marketing boilerplate.
def md(title, lead, body, notes=None):
    content='# '+title+'\n\n'+lead+'\n\n'+('> Offline research and planning · '+REV+' · Not a published site, confirmed offer, industry rank, or verified factory dossier.\n\n')+body+'\n\n---\n\n[Package index](Supporting-Files/research-index.html) · [Project 02 architecture](architecture-hub.html) · [Project 03 standards](Content-Standards-and-QA.html) · [Project 04 visual plan](../08-Images/visual-hub.html)\n'
    return content

def save(stem,rootdir,title,lead,body):
    p=ROOT/rootdir/(stem+'.md'); write(p,md(title,lead,body))
    h=ROOT/'10-Reports'/(stem+'.html'); plain='\n'.join(html.unescape(re.sub('<[^>]+>',' ',body)).split())
    write(h,index_html(title,body))

# Research core: market use scope with a real HS breakdown and no invented unit-price assumptions.
scope='''## 市场定义与证据边界

The business objective is factory-direct supply of custom rigid boxes to B2B buyers internationally, led by **Rigid Box Manufacturer**. The client groups are luxury goods brands, jewelers, cosmetics/skincare/perfumery brands, fashion and apparel firms, premium gift and electronics brands, corporate buyers, and importers/wholesalers/distributors. This is a demand-side map, not a claim that every company buys directly in China. Product features include paper-wrapped greyboard, several opening systems, printed and tactile surfaces, fitted inserts and custom exports.

**Excluded from target selling markets:** mainland China, Hong Kong, China, and Pakistan. Chinese production and export evidence may describe the supply base; it is not proof of attainable local custom demand. There are no prioritized addresses or invented locally established operations for these exclusions. Other markets need independent checks, not a fake one-factory-per-country row.

A broad tariff heading, HS 4819.50, includes other paper packing containers. It is a useful proxy, not the market for high-value magnet boxes, components, or finished gift sets. Nor is the country exporting a shipment automatically the nationality of its final buyer. Passage through a regional hub, warehousing, re-export and classification uncertainty prevent reading a percentage as buyer preference.

'''.replace('Hong Kong, China','中国香港')
# Important: do not erase the parenthesized region expression inadvertently. Keep formal clear scope.
scope=scope.replace('mainland China, 中国香港, and Pakistan','mainland China, 中国香港, and Pakistan')
# Report: compare only aligned observations and label all numbers as evidence, not estimates.
s1=md('Global Rigid Box Market Research Report','A market-research scope for custom rigid boxes, combining a full demand map with selectively traceable trade and regulatory evidence.','''## Executive conclusions

1. Global opportunity is a set of buyer problems, not one “world demand” number. Start with the proposed list of destination conditions (orientation, object fit, outer dimensions, finishing performance, sample feasibility, approved export packing). No factory-specific capabilities have been supplied; every eventual factory-facing description is therefore conditional.
2. Where direct trade tables were opened, the broad HS class provides an entry point, not the size of high-end rigid boxes. Australia is the clearest full direct import record in this research; EU/UK rules provide the best-confirmed regulatory scoping inputs. Gaps do not imply no demand or no obligation.
3. The commercial opening to test is verifiable custom specification and fit, not an unsupported claim that China is always cheaper or faster. Local manufacturers in Europe, North America and Asia are alternatives, and several offer professional technical service or traceability.
4. A differentiated buyer-facing system starts with a rigorous quotation. Describe the required product, dimensions, real quantity, material and surface expectations, and target destination before quoting. That allows testing customer value instead of guessing industrywide conversion.

## Demand and selection by international region

| Region | Representative commercial opportunity | What to validate before scaling |
|---|---|---|
| North America | High-volume local plants alongside customization and rapid ordering models; U.S. and Canadian brands vary by segment. | Supplier identity, product/quality requirement, landed cost, tax classification, protection tests and buyer service expectations. |
| Europe | Sophisticated design, intricate finishing and ecological requirements, with strong native production. Official PPWR guidance is a common research baseline; country-specific rules still matter. | Ability to provide traceable specifications and samples, validated material/finish choices, specific packaging roles and destination obligations. |
| Oceania | English-facing market with sophisticated retail and gift products; a direct wide-HS import record is available for Australia. | Product-specific buyer discovery in Australia and independent checks for other markets; no extrapolation from a single country. |
| Middle East | Accessible high-value fragrance/jewelry contexts and distribution hubs exist; conditions are heterogeneous. | Whether imports are bound for local consumption or re-export, service depth, heat/handling conditions where relevant, and country-specific requirements. |
| Southeast Asia | Distribution and localized premium brands coexist with competitive manufacturing. | Define which buyer must test custom packaging and why; do not turn a multilingual region into an unsupported automatic import case. |
| East Asia | High-quality merchandising and packaging sophistication, constrained by strong local supply and detailed service expectations. | Targeted technical fit, not stereotypes about language or willingness to buy overseas; actual inquiries. |
| South Asia | Potential in premium or specialized use cases despite large, cost-competitive local production. | Distinguish imports of finished boxes from producing locally and using a foreign manufacturer for specialty work. |
| South America | Retail, beauty and gift contexts vary considerably. | Currency, tax/classification, transit and buying cycles; do not generalize across multiple distinct countries. |
| Africa | Selected high-value niches and regional supply channels could be tested. | Current import procedures, settlement realities, lead times and specific buyer access; no continent-wide average. |
| Other international markets | Systematic new-market assessment where a substantiated demand or approved sourcing requirement exists. | Confirm the specific country, materials and product-contact role before estimating opportunity. |

## One direct evidence example and limits

The Australia WITS 2024 imports record for HS 4819.50 gives a broad total import value of **US$21.20837 million** and weight **4,537,050 kg**. In the same trade record, China-origin imports total **US$16.06289 million** and 3,477,540 kg, approximately 75.74% of the reported value and 76.65% of the reported weight. The WITS row uses HS 1988/92 H0. These figures do not identify rigid boxes, measure local brands' satisfaction, establish China's universal desirability, or justify average price per box. Other sources of imports in this record include France, Malaysia, the United States, and Indonesia above the stated reporting threshold. Weight and value may represent inconsistent physical bases; the market research must not assume uniform boxes or compare unit cost without product detail.

## Demand chain, specifications and competitiveness

A packaging buyer evaluates both the specific packaged item and commercial conditions. Fit and protection can require wall stability, clearances, internal supports and sensible tolerances. Finishing requirements can concern the intended face effect, adhesion, handling/wear, print interaction, or compatibility with a further finishing process. Sustainability may drive reducing material, selecting better-adapted fibers or checking separability. Each point must be validated by real material sheets, actual testing records and an account of the particular use. The safety of paper for a lipstick is not established by a luxury photograph.

Factory procurement logic should be demonstrated through traceable inputs and outputs, not adjectives. The first pilot hypothesis may compare a structure-based specification and clear sample conditions with a baseline local quote of equivalent scope. A lower sub-total is not a lower delivered cost. Request evidence of quotation currency, validity, batch price basis, destination, shipping and import terms, plus any testing. Choice of proof is project-specific; there is no general evidence that all buyers prefer an identical audit package.

## Environmental and regulatory evidence already gathered

[EU packaging-waste overview](https://environment.ec.europa.eu/topics/waste-and-recycling/packaging-waste_en) describes Regulation (EU) 2025/40, entry into force 2025-02-11 and applicability from 2026-08-12. The waste background for paper/cardboard is not a rigid-box consumption forecast. Under [UK pEPR guidance](https://www.gov.uk/guidance/extended-producer-responsibility-for-packaging-who-is-affected-and-what-to-do), liability follows packaging activities, establishment and threshold rules; packaging manufacturers/suppliers outside the UK are not automatically liable for each shipment. [UK announcements](https://www.gov.uk/government/news/extended-producer-responsibility-for-packaging-announcements) show modulated fee direction. National market law, origin/duty, labeling, contact and transport checks are developing separately in the research register. No blanket labeling or design exemption is established here.

## From market evidence to next decisions

Prioritize countries by conditions to verify, not a numerical global ranking. Gather buyer types and documented scope, check destination-specific requirements, follow the smallest commercially sensible sample workflow, and compare feedback with the cost and time of qualification. No forecast, realised demand volume, satisfaction rate, or profit from custom inquiries can be calculated from today’s evidence. The ranking matrix (Report 02), the sampled competitor websites (Report 03), and the search-demand hypotheses (Report 04) should challenge one assumption at a time before scaling sales or production plans.

## Sources

'''+table_html(source_rows[:26],['ID','Title','Link','Certainty','Allowance']))
save('01-Global-Rigid-Box-Market-Research-Report','01-Market-Research','Global Rigid Box Market Research Report','Market scope, competition logic and evidence boundaries for custom rigid packaging.',s1)

# Ranking: scores are explicitly hypothetical, not calculated grades.
rrows=[]
for i,c in enumerate(COUNTRIES):
    x=c['score']; score='UNSCORED' if x is None else round(sum(a*b for a,b in zip(x,WEIGHTS))/100,2) if i%2==0 else (sum(a*b for a,b in zip(x,WEIGHTS))/100)
    rrows.append(dict(Market=c['name'],Region=c['region'],Decision_Priority=c['cls'],Weighted_Hypothesis=score,Demand=x[0] if x else '',Imports=x[1] if x else '',Source_access=x[2] if x else '',Buying_power=x[3] if x else '',Logistics=x[4] if x else '',Ease_vs_competition=x[5] if x else '',Buyer_development=x[6] if x else '',Working_hypothesis=c.get('action',''),Evidence_gap=c.get('gap','')))
write(ROOT/'01-Market-Research/Country-Hypothesis-Register.json',json.dumps(dict(status='D4 hypothesis only; not a final ranking',weights=WEIGHTS,countries=rrows),ensure_ascii=False,indent=2))
table_titles={'需求':'Demand','进口':'Imports','中国采购机会':'China sourcing','支付能力':'Buying power','物流':'Logistics','竞争（反向）':'Ease vs competition','采购开发':'Buyer development'}
s2=md('Global Target Country Opportunity Ranking','Exploratory research ranking with 50 country candidates and one separate scope entry. Every score is a provisional hypothesis, not measured market demand.','''## How to read this report

The 0–5 anchors reflect evidence available to the study for each distinct dimension. Higher is not automatically ‘better’ for every buyer. Market research can show evidence of local demand yet still face logistics or supplier-responsive barriers. **Import availability, China purchase opportunity, buyer ability to pay, sea/air access, competitive intensity, and accessibility of professional buyers must not be conflated.** The provisional weights are 20/15/15/15/10/10/15 in that order. Competitive intensity is reverse-scored: a higher “ease” value describes lower currently-evidenced friction, not known profit. A weighted hypothesis before evidence revision should not be interpreted as a real risk-adjusted return or rank precision.

**A = validate intensively first; B = conditional qualification or observation; C = selective observation or longer-term research.** There is no mandatory A-market cut of four, and no conclusion that markets outside them are closed. Fifty countries are entered as candidates. The additional “Other international markets” entry is a coverage scope, deliberately unscored.

## Provisional anchors

'''+table_html([dict(Dimension=table_titles[a],Anchors=b,Limitation=c,Weight=d) for (a,b,c),d in zip(A_DIMS,WEIGHTS)],['Dimension','Anchors','Limitation','Weight'])+'''

## Country hypothesis matrix

'''+table_html(rrows,['Market','Region','Decision_Priority','Weighted_Hypothesis','Demand','Imports','Source_access','Buying_power','Logistics','Ease_vs_competition','Buyer_development'])+'''

## Country working notes and qualification gates

'''+''.join('<details><summary>'+esc(c['name'])+' — '+esc(c['cls'])+'</summary><p><b>Candidate profile:</b> '+esc(c.get('profile',''))+'</p><p><b>Target product emphasis:</b> '+esc(c.get('focus',''))+'</p><p><b>Demand and use:</b> '+esc(c.get('demand',''))+'</p><p><b>Trading and supply:</b> '+esc(c.get('buying',''))+'</p><p><b>Regulatory questions:</b> '+esc(c.get('law',''))+'</p><p><b>Evidence / caveat:</b> '+esc(c.get('evid',''))+'</p><p><b>Links and research source:</b> '+esc(c.get('src',''))+'</p><p><b>Qualification gap:</b> '+esc(c.get('gap',''))+'</p></details>' for c in COUNTRIES)+'''

## Challenge checklist before ranking becomes operational

- Replace weak industry proxies and market-wide assumptions with buyer/job-to-be-done evidence where the custom packaging need is specific.
- Separate actual trade in the relevant goods from re-exports, carry inventories and unrelated HS code products. Record reporting period and a consistent value basis.
- Check legal and customs service scope without inferring these efforts are costless. A landed-cost comparison needs quotations for equivalent terms.
- Drop the decimal score display where the qualitative evidence does not support that precision; retain missingness rather than treating uncertainty as zero.

See [Country CSV](Country-Hypothesis-Register.csv) and [weights and schema](Scoring-Criteria.json). The register includes qualifications or editorial concerns; it is not a forecast with assigned probabilities.
''')
body2=s2.split('## Provisional anchors')[1]
save('02-Global-Target-Country-Opportunity-Ranking','01-Market-Research','Global Target Country Opportunity Ranking','Provisional seven-dimension country comparison for validation, not a final sales ranking.',s2)

# Output all source rows as a separate register and a flat source CSV.
write(ROOT/'10-Reports/Supporting-Files/sources.json',json.dumps(source_rows,ensure_ascii=False,indent=2))
write(ROOT/'10-Reports/Supporting-Files/Source-Registers.html',index_html('Source registers','<p>官方、二手摘要、未打开原页与研究假设维持分层。没有自行取得工厂证书、客户或关键词数据库订阅。</p>'+table_html(source_rows,['ID','Title','Link','Certainty','Publisher','Allowance'])+'<h2>Competitor openings</h2>'+table_html([dict(ID=i,Name=n,URL=u,Record=o,Notes=n2) for i,n,u,o,n2 in FAILED])))
write(ROOT/'01-Market-Research/Scoring-Criteria.json',json.dumps(dict(weights=WEIGHTS,anchors=[dict(dimension=table_titles[a],anchors=b,limitation=c,weight=w) for (a,b,c),w in zip(A_DIMS,WEIGHTS)],limitations='Provisional D4 scoring anchors; do not infer verified direct demand, guaranteed logistics, attributable tax or market-size figures.'),ensure_ascii=False,indent=2))
