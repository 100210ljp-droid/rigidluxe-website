"""PROJECT 02 information architecture: a non-published blueprint, not rendered site pages."""
import re
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
from competitors_parsed import ROWS as COMP
PAGES = []
USED = set()

def add(slug, name, family, status, purpose, primary, secondary, intent, title, desc, h1, hs, links, image, faq, schema, cta="Review your specification and request a confirmed next step.", notes="", gate="", country="Global / International Business English", lang="English"):
    if slug in USED: raise ValueError("duplicate slug " + slug)
    USED.add(slug)
    if (slug != "/" or name != "Homepage") and not re.fullmatch(r"/[a-z0-9/-]+/", slug): raise ValueError(slug)
    if any(x in slug for x in ["china-factory-page","mainland-china","pakistan","/hk/"]): raise ValueError(slug)
    PAGES.append(dict(slug=slug,name=name,family=family,status=status,purpose=purpose,primary=primary,secondary=secondary,intent=intent,title=title,desc=desc,h1=h1,hs=hs,links=links,image=image,faq=faq,schema=schema,cta=cta,notes=notes,gate=gate,country=country,lang=lang))

def product(slug, name, primary, secondary, intent, title, desc, h1, hs, links, img, faq, gate="", notes="", status="独立｜待核可制造范围"):
    add(slug,name,"产品与结构",status,"选择结构和规格；不按行业清单机械制造同义商品目录",primary,secondary,intent,title,desc,h1,hs,links,img,faq,"Organization（引用实体节点）；BreadcrumbList；WebPage；满足真实产品字段与范围时考虑 Product 模型，不用在线库存或虚假 Offer。" if gate else "Organization（引用）；BreadcrumbList；WebPage；资料范围真实再考虑 Product 模型。","样盒/报价；限定结构、目标量、产品情形、预算币种。",notes=notes,gate=gate)
def app(slug, name, primary, secondary, title, desc, h1, hs, links, img, faq, gate="", notes="", status="独立｜以应用新需求与证据为上线门槛"):
    add(slug,name,"行业解决方案",status,"以装入对象和保护/开合/交付需求带动规格，而不复制结构商品",primary,secondary,"Commercial investigation / 行业方案",title,desc,h1,hs,links,img,faq,"Organization（引用）；BreadcrumbList；WebPage / CollectionPage（若确有集合）；不用 Service 假装生产证","按行业提交试装/样品需求；请标明货品重量、形状和关键风险。",notes=notes,gate=gate)
def guide(slug, name, family, status, purpose, primary, secondary, intent, title, desc, h1, hs, links, img, faq, *tags, gate="", notes="", extra="Article；Creator和Organization只关联已验证主体；BreadcrumbList；FAQPage不保证富摘要。"):
    add(slug,name,family,status,purpose,primary,secondary,intent,title,desc,h1,hs,links,img,faq," | ".join([extra,*tags]),notes=notes,gate=gate,cta="从对应规格或已核服务获取下一个可验证步骤。")

