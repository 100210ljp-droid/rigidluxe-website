"""Continue generating the remaining English planning reports (Reports 3-10) and export data files."""
import sys,csv,json,re
from pathlib import Path
from collections import Counter
W=Path(__file__).resolve().parent; ROOT=W.parent/'Rigid-Box-Project'
sys.path.insert(0,str(W))
from evidence import COUNTRIES,SOURCES,WEIGHTS,A_DIMS,REV
from keywords import GROUPS,EXTRA,INTENTS,VALUE_FIELDS,PLACEHOLDERS,PATCH,GEO_QUERIES,LANG
from competitors_parsed import ROWS,FAILED
from planning import PAGES,DEDUP
from links import LINKS
from visuals import ASSETS

# Re-use helpers from build_reports
exec((W/'build_reports.py').read_text(encoding='utf-8').split('# Output all source rows')[0])

# CSV utilities
def write_csv(path,rows,keys):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys); w.writeheader(); w.writerows(rows)

# 03 Competitor analysis
crows=[]
for r in ROWS:
    crows.append(dict(ID=r['id'],Name=r['name'],URL=r['url'],What_the_site_claims=r['observations'][:400]+'…' if len(r['observations'])>400 else r['observations'],Nav=r['nav'],Evidence_level='D5 / competitor website self-statement'))
for i,n,u,o,n2 in FAILED:
    crows.append(dict(ID=i,Name=n,URL=u,What_the_site_claims=o,Nav='',Evidence_level='D3 / could not fetch'))
write_csv(ROOT/'02-Competitor-Analysis/Competitor-Web-Evidence.csv',crows,['ID','Name','URL','What_the_site_claims','Nav','Evidence_level'])
s3=md('Global Competitor Analysis Report','24 competitor and near-competitor website entries examined for marketing structure, product positioning and claims; evidence is self-reported unless otherwise noted.','''## What was reviewed

Direct page observations from 24 international or China-export packaging websites, plus three sites that could not be fetched. Each record is a website self-statement, not an independent verification of production, capacity, certification or customer. The entries cover general custom box platforms, international manufacturers and suppliers, specialty luxury box producers, and rigid-box-dedicated providers.

## Key positioning patterns

- **Structure-led navigation:** Most rigid-box specialists present boxes by opening style. This supports Project 02’s decision to group products by structure rather than by isolated keyword synonyms.
- **Instant-quotation promise:** Several sites advertise rapid online quotation. This is not evidence that every structure, finish or destination can be quoted reliably without a sample; it is a design convention.
- **Factory / OEM claims:** China-export sites describe area, staff, output and equipment. These claims should be treated as starting points for due diligence, not evidence.
- **Western local manufacturing:** U.S. and European competitors emphasize local proximity, fast service and traceability. These advantages should not be dismissed; the project positioning should compare on specification, sample discipline and clear scope.
- **Certifications and awards:** FSC chain-of-custody numbers, ISO mentions, EPV labels and customer references appear on competitor sites. Equivalent claims for this project require the actual certification documents, scope and validity dates.

## Distinguishable opportunity areas

1. Make the manufacturing workflow inspectable in English without promising outcomes that cannot be verified.
2. Define sample, inspection and export scope clearly; many competitor sites compress these into generic five-step diagrams.
3. Separate product structure, material/finish and industry-use pages only when real content differs, avoiding the thin-duplicate pages observed on some general-box platforms.
4. Treat “custom packaging” platform sites as traffic competitors but not as evidence of buyer preference for one-size-fits-all ordering.

## Limitations

- No login or quote was executed on any site.
- Failed fetches (Ruisen, oyeBoxes, Salinas) are excluded from conclusions, not counted as evidence of absence.
- Country of a phone number, domain extension or office address does not prove production location.

## Evidence register

'''+table_html(crows,['ID','Name','URL','What_the_site_claims','Evidence_level'])+'''

Full raw observations are available in [Competitor-Web-Evidence.csv](Competitor-Web-Evidence.csv).
''')
save('03-Global-Competitor-Analysis-Report','02-Competitor-Analysis','Global Competitor Analysis Report','24 website observations across international, Western local and China-export rigid box suppliers.',s3)

# 04 Keyword research database
krows=[]
for group,words in GROUPS.items():
    intent,question,page,note=INTENTS[group]
    for w in words:
        krows.append(dict(Keyword=w,Group=group,Intent=intent,Recommended_page_type=page,Notes=note,Search_Volume=PLACEHOLDERS[0],Keyword_Difficulty=PLACEHOLDERS[3],CPC=PLACEHOLDERS[4],Data_Source=PLACEHOLDERS[6],Data_Status='D4 candidate; no tool run'))
for g,w,intent,page,risk,note in EXTRA:
    krows.append(dict(Keyword=w,Group=g,Intent=intent,Recommended_page_type=page,Notes=risk+' | '+note,Search_Volume=PLACEHOLDERS[0],Keyword_Difficulty=PLACEHOLDERS[3],CPC=PLACEHOLDERS[4],Data_Source=PLACEHOLDERS[6],Data_Status='D4 extra candidate'))
for w,(g,word,intent,page,note) in PATCH.items():
    krows.append(dict(Keyword=w,Group=g,Intent=intent,Recommended_page_type=page,Notes=word+' | '+note,Search_Volume=PLACEHOLDERS[0],Keyword_Difficulty=PLACEHOLDERS[3],CPC=PLACEHOLDERS[4],Data_Source=PLACEHOLDERS[6],Data_Status='D4 patched caution'))
write_csv(ROOT/'03-Keyword-Research/Global-Keyword-Candidates.csv',krows,['Keyword','Group','Intent','Recommended_page_type','Search_Volume','Keyword_Difficulty','CPC','Data_Source','Data_Status','Notes'])
s4=md('Global Keyword Research Database','Candidate keyword list grouped by intent. No search volume, KD, CPC or live rank has been collected; placeholders are explicit.','''## Database scope

The database contains:
- 84 base candidate keywords in five intent groups.
- 21 additional keywords with proposed intent and landing-page hypotheses.
- 5 patch notes for ambiguous or risky terms.

All numbers are intentionally left as placeholders. Recording fabricated values would violate the project’s evidence rule.

## Groups and intent

'''+table_html([dict(Group=g,Intent=i,Typical_question=q,Page=p,Caution=n) for g,(i,q,p,n) in INTENTS.items()],['Group','Intent','Typical_question','Page','Caution'])+'''

## Missing data fields

- Search Volume: not yet obtained from any tool.
- Keyword Difficulty: not yet obtained.
- CPC: not yet obtained.
- SERP Competition: not yet evaluated.
- Data Source: no paid or logged-in tool used.
- Data Status: D4 candidate.

## Next step to make this operational

Run a consistent keyword tool session (Google Keyword Planner / Ads, Semrush, Ahrefs or equivalent) for each target market/language, recording date, language, location, currency and device. Then fill the placeholders and decide page-level mapping with SERP observation.

Full list: [Global-Keyword-Candidates.csv](Global-Keyword-Candidates.csv).
''')
save('04-Global-Keyword-Research-Database','03-Keyword-Research','Global Keyword Research Database','Keyword candidate list with explicit missing-volume placeholders and intent grouping.',s4)

# 05 Search intent classification
intents=[dict(Keyword=w,Group=g,Observed_intent=intent,Recommended_page_type=page,Conflict_risk=note) for g,words in GROUPS.items() for w in words for intent,question,page,note in [INTENTS[g]]]
write_csv(ROOT/'03-Keyword-Research/Search-Intent-Classification.csv',intents,['Keyword','Group','Observed_intent','Recommended_page_type','Conflict_risk'])
s5=md('Search Intent Classification','Map each keyword group to a page family and flag overlap risks before URL decisions are finalized.','''## Classification rules

1. **Core manufacturer terms** go to the homepage, because the site is positioned as a rigid box manufacturer.
2. **Structure / product terms** go to the product catalogue, merged where SERP intent overlaps.
3. **Industry terms** become separate pages only when the use case adds fit, protection or compliance content beyond structure.
4. **Material / finish terms** become resource guides or are attached to relevant product pages.
5. **Commercial / buying terms** route to RFQ, samples or purchase-process pages.
6. **Cost / guide terms** become informational guides that lead to quote forms.

## High-overlap cases requiring SERP check

- “cosmetic rigid boxes” vs “cosmetic packaging”
- “jewelry rigid boxes” vs “jewelry packaging”
- “book-style rigid boxes” vs “hinged-lid rigid boxes”
- “luxury gift boxes” vs “luxury gift packaging”

Do not create two indexable URLs for the same SERP intent. If the search results are identical, choose the more defensible page and redirect or canonicalize the other.

'''+table_html(intents[:20],['Keyword','Group','Observed_intent','Recommended_page_type','Conflict_risk'])+'''

Full mapping: [Search-Intent-Classification.csv](Search-Intent-Classification.csv).
''')
save('05-Search-Intent-Classification','03-Keyword-Research','Search Intent Classification','Intent-to-page mapping with overlap warnings for product vs industry terms.',s5)

# 06 Global SEO Strategy
s6=md('Global SEO Strategy','Technical, content and international SEO principles for a global English-first rigid box manufacturer site.','''## 1. Technical foundation

- WordPress + Bricks as specified by the project brief; responsive; fast first paint; WebP images; lazy loading below fold.
- XML sitemap generated for approved pages only; no orphan or thin placeholder URLs submitted.
- Canonical self-references on every page; no empty language versions exposed to indexing.
- HTTPS, proper viewport, readable fonts, sufficient tap targets, accessible forms.

## 2. URL and keyword architecture

- Homepage carries the primary manufacturer terms.
- Product pages carry structure terms.
- Industry pages carry application terms, only when they add value beyond structure.
- Resource guides carry material, finish and process terms.
- Purchase pages carry commercial terms.
- No duplicate or near-duplicate pages for keyword sake.

## 3. Content quality controls

- Every page needs one clear primary intent, unique H1, supporting H2/H3, internal links, alt text and a CTA.
- No keyword density targets, no repeated filler paragraphs, no unverified claims.
- Third-party facts require source and date.

## 4. E-E-A-T

- Identity: legal name, location, contact and responsible person to be verified and displayed.
- Experience: real production images, sample images and documented processes (not stock or AI passed off as real).
- Authority: technical guides with verifiable facts; no invented rankings or certifications.
- Trust: clear privacy, data handling, RFQ response expectations and correction mechanism.

## 5. Measurement

- GA4 and GSC installed; event tracking for quote-form starts and sample requests.
- Track keyword impressions and clicks only after the site is live and indexed; do not pre-report performance.

## 6. Markets and exclusions

Target global B2B buyers. Exclude mainland China, 中国香港 and Pakistan as sales markets. Use English as the default business language; localized language versions are a future decision (see Report 08).
''')
save('06-Global-SEO-Strategy','04-SEO-Strategy','Global SEO Strategy','SEO principles for architecture, content quality, E-E-A-T and measurement.',s6)

# 07 GEO Strategy
s7=md('GEO Strategy','Answer-engine and AI-discovery optimization for rigid box manufacturer entities and queries.','''## Strategy

GEO (Generative Engine Optimization) is not a guarantee of AI citation. The goal is to make the entity, products and processes unambiguous so that AI systems can accurately represent the site if they choose to.

## Entity signals

- Consistent organization name, URL, address and role across the site and external profiles.
- Schema.org Organization, WebSite, WebPage, Product, FAQPage and BreadcrumbList where appropriate.
- No invented founding dates, employee counts, certifications or customer lists.

## Answer-friendly content structure

- Each guide begins with a direct answer, then expands with conditions and exceptions.
- Use tables, numbered steps and comparison lists for complex decisions.
- Define technical terms inline; distinguish general industry knowledge from this supplier’s verified capabilities.
- Include sourcing and update dates for regulated facts.

## Query clusters to cover

'''+table_html([dict(Query=q,Intent=i,Module=m,Evidence_gate=g,Verification=v,Priority=p) for q,i,m,g,v,p in GEO_QUERIES],['Query','Intent','Module','Evidence_gate','Verification','Priority'])+'''

## Quality gate

GEO content must pass the same SEO and commercial review as any page. Do not publish unsupported answers to attract AI traffic.
''')
save('07-GEO-Strategy','05-GEO-Strategy','GEO Strategy','Answer-engine optimization with entity signals, answer structures and query clusters.',s7)

# 08 Multilingual SEO Expansion Plan
s8=md('Multilingual SEO Expansion Plan','Future language versions: German, French, Spanish, Italian, Japanese, Arabic and Portuguese. No versions are published yet.', """## Recommended sequence

1. **German (/de/)** - high-value, technically demanding buyers; test with a small core set.
2. **French (/fr/)** - strong design market; test one structure + one guide.
3. **Spanish (/es/)** - split Mexican and Spanish usage after traffic evidence; do not assume one version serves all.
4. **Japanese (/ja/)** - high potential but high service threshold; only after a real buyer or partner is identified.
5. **Italian (/it/), Arabic (/ar/), Portuguese (/pt/)** - deferred until one of the above shows return or a specific buyer need justifies the cost.

## Technical rules

- No hreflang until a language version is complete and reviewed by a native speaker.
- Each language version must have unique, useful content; no machine-translated thin pages.
- Use subdirectories, not parameters. Maintain canonical self-reference and x-default to English until multiple language versions exist.
- RTL layout for Arabic requires real design and testing, not just text direction.

## Cost and maintenance

Translation is only the start. Native review of technical terms, local units, local legal references and customer-response capacity are required before launch.

""" + table_html([dict(Language=l,Name=n,Path=p,Priority='1st test' if l in ('German','French','Spanish') else 'Deferred' if l in ('Italian','Arabic','Portuguese') else 'Conditional',Markets=m.split('优先')[0],Caveat=c,Investment=inv,Review=rev) for l,n,p,m,c,inv,rev in [x[:7] for x in LANG]],['Language','Name','Path','Priority','Markets','Caveat','Investment','Review']))
save('08-Multilingual-SEO-Expansion-Plan','04-SEO-Strategy','Multilingual SEO Expansion Plan','Phased language expansion plan with conditions and technical hreflang rules.',s8)

# 09 Website Sitemap Recommendation
# Export the architecture CSV
arch_rows=[dict(Slug=p['slug'],Family=p['fam'],Name=p['name'],Primary=p['primary'],Secondary=', '.join(p['secondary']),Intent=p['intent'],Title=p['title'],Meta=p['desc'],H1=p['h1'],Status=p['status'],Gate=p.get('gate',''),Links_out='; '.join(p['links']['context']),Links_in='; '.join(p['links']['links_to']),Breadcrumb=' > '.join(p['links']['breadcrumb'])) for p in PAGES]
write_csv(ROOT/'06-Website-Architecture/Page-Architecture.csv',arch_rows,['Slug','Family','Name','Primary','Secondary','Intent','Title','Meta','H1','Status','Gate','Links_out','Links_in','Breadcrumb'])
s9=md('Website Sitemap Recommendation','60 primary URL candidates grouped by product, industry, materials, factory, purchasing and guides.','''## Summary

The proposed sitemap contains 60 indexable primary paths, organized into:
- Homepage
- Product / structure catalogue
- Industry application pages
- Materials and finishes hub
- Factory and manufacturing pages
- Purchase-process pages
- Editorial guides

## Sitemap principles

- One URL per distinct intent.
- Product structures and industry applications are merged when SERP intent overlaps.
- Do not build thin city or country pages until local value is proven.
- Every page links back to a parent hub and forward to a relevant next step (sample, quote, guide).

## CSV export

[Page-Architecture.csv](Page-Architecture.csv) includes URL, title, meta, H1, status, evidence gate, internal links and breadcrumb for each candidate.

## Canonical and index policy

- All planned pages canonical self-reference.
- No index on placeholder or duplicate-in-review pages.
- hreflang is not added until a language version is complete.
''')
save('09-Website-Sitemap-Recommendation','06-Website-Architecture','Website Sitemap Recommendation','Recommended URL set and hierarchy with evidence gates and overlap rules.',s9)

# 10 90-Day Roadmap
s10=md('90-Day Global SEO and Website Development Roadmap','Phased execution plan for research validation, architecture, content and launch readiness.', '''## Phase 1: Validation (Days 1-30)

- Confirm factory identity, address, capabilities, certifications and sample workflow.
- Replace keyword placeholders with real tool data for top markets.
- Validate country scoring with direct buyer or trade evidence where possible.
- Decide product/industry page merges based on SERP checks.
- Produce the first approved product samples and real photography.

## Phase 2: Foundation (Days 31-60)

- Finalize information architecture and wireframes.
- Produce core English pages: homepage, top structures, materials, manufacturing, samples, quote and 3 to 5 priority guides.
- Implement technical SEO, schema, speed and tracking.
- Create visual assets for homepage and top product pages.

## Phase 3: Expansion and Review (Days 61-90)

- Publish industry pages only where evidence supports unique content.
- Complete GEO answer modules and FAQ schema.
- Run internal SEO/GEO/commercial review before any public launch.
- Set up GSC/GA4 and submit sitemap after final approval.

## Quality gates

- No automatic publishing or bulk machine translation.
''')
save('10-90-Day-Global-SEO-and-Website-Development-Roadmap','10-Reports/Supporting-Files','90-Day Global SEO and Website Development Roadmap','Three-phase roadmap with validation, foundation and expansion milestones.',s10)

# Stage 2 / 3 content standards page
s11=md("Global SEO + GEO Content Creation Standards","Editorial and quality standards for product pages, guides, images, schema and the three-stage review process.", """## Page brief (20 fields)

1. Page Title
2. URL Slug
3. SEO Title
4. Meta Description
5. Primary Keyword
6. Secondary Keywords
7. Search Intent
8. H1
9. H2 / H3 outline
10. Complete English content
11. GEO answer modules
12. FAQ
13. Internal links
14. External references
15. Image requirements
16. Image file names
17. Alt text
18. Schema recommendation
19. CTA placement
20. Content sources and verification notes

## Product-page standard sections

1. Product Introduction
2. Structure
3. Materials
4. Printing & Finishing
5. Custom Inserts
6. Applications
7. Customization
8. Manufacturing
9. MOQ / Samples / Production
10. Shipping
11. FAQ
12. CTA

## GEO content rules

- Lead with a direct answer.
- Define terms completely.
- Use tables, lists and steps.
- State real parameters and conditions.
- Separate general knowledge from verified supplier capability.
- Cite sources and dates.
- Include a clear limitation or unknown where data is missing.

## Image standards

- Minimum 5 unique, useful images per core product page.
- Descriptive file names and unique alt text.
- WebP preferred; responsive sizes; lazy loading.
- No AI-generated or stock image presented as real factory, certification or customer evidence.

## Schema

- Organization, WebSite, BreadcrumbList, WebPage on all pages.
- Product or Service schema only when the offering is verified.
- FAQPage schema where a real FAQ block exists and meets Google content policies.

## Three-stage review

1. SEO review: intent, keywords, links, metadata, technical.
2. GEO review: entity clarity, answer structure, factual accuracy, source citations.
3. Commercial review: RFQ fields, CTA, claims, legal/compliance risk.

No page is published until all three reviews are signed off.
""")
save("Content-Standards-and-QA","07-Content","Global SEO + GEO Content Creation Standards","Content brief, product page template, GEO rules, image and schema standards, and three-stage review.",s11)

# Architecture hub page
arch_html=table_html(arch_rows[:20],['Slug','Family','Name','Primary','Intent','Status','Gate'])+'<h2>Internal linking overview</h2><p>Every non-home page has at least one incoming link. See Page-Architecture.csv for full link lists.</p><h2>Pages held back or merged</h2>'+table_html([dict(Slug=p['slug'],Family=p['fam'],Reason=p['status']) for p in DEDUP],['Slug','Family','Reason'])
s12=md('Global Website Architecture & Sitemap Hub','URL structure, page families, keyword mapping, internal links and content status for the rigid box manufacturer site.',arch_html)
save('architecture-hub','06-Website-Architecture','Global Website Architecture & Sitemap Hub','Master architecture page with CSV export and merge notes.',s12)

print('Reports 3-10, standards and architecture hub saved.')
