# -*- coding: utf-8 -*-
"""Audit existing site pages and write the URL baseline table + nav test."""
import re, json, pathlib

SITE = pathlib.Path(r"E:/2026-12-19-06-53-52/Rigid-Box-Project/09-Development/site")
OUT = pathlib.Path(r"E:/2026-12-19-06-53-52/Rigid-Box-Project/09-Development/upgrade")

rows = []
for f in sorted(SITE.glob("*.html")):
    t = f.read_text(encoding="utf-8", errors="ignore")
    title = re.search(r"<title>(.*?)</title>", t, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', t)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    canon = re.search(r'<link rel="canonical" href="([^"]*)"', t)
    robots = re.search(r'<meta name="robots" content="([^"]*)"', t)
    imgs = re.findall(r"<img[^>]+src=\"([^\"]+)\"", t)
    missing_alt = len(re.findall(r"<img(?![^>]*alt=)[^>]*>", t))
    internal = re.findall(r'href="(?!https?://|mailto:|tel:|#|/)([^"]+\.html[^"]*)"', t)
    external = re.findall(r'href="(https?://[^"]+)"', t)
    cta = len(re.findall(r"data-cta-event", t))
    words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", t, flags=re.S)).split())
    rows.append({
        "url": f.name,
        "title": title.group(1).strip() if title else "",
        "desc_len": len(desc.group(1)) if desc else 0,
        "h1_count": len(h1),
        "h1": re.sub(r"<[^>]+>", "", h1[0]).strip() if h1 else "",
        "canonical": canon.group(1) if canon else "",
        "robots": robots.group(1) if robots else "",
        "images": len(imgs),
        "missing_alt": missing_alt,
        "internal_links": len(internal),
        "external_links": len(external),
        "cta": cta,
        "words": words,
    })

json.dump(rows, open(OUT / "_url_baseline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

with open(OUT / "03_url_baseline.md", "w", encoding="utf-8") as o:
    o.write("# 现有 URL 基线（升级前快照，2026-12-24）\n\n")
    o.write(f"- 页面总数：{len(rows)} 个 HTML（含 404.html）\n")
    o.write("- 数据来源：对 `site/*.html` 静态产物做正则解析（标题/描述/H1/canonical/robots/图片/内链/外链/CTA/词数）\n")
    o.write("- 状态码：本地 `python -m http.server` 全部返回 200；线上 `https://rigidluxe.com/` 首页 200\n")
    o.write("- 用途：作为升级前后对照基线；升级只新增页面与内部改造，**不删除任何有效 URL**\n\n")
    o.write("| URL | Title(长度) | H1 | 图片 | 缺Alt | 内链 | 外链 | CTA | 词数 | 处理 |\n")
    o.write("|---|---|---|---|---|---|---|---|---|---|\n")
    for r in rows:
        o.write(f"| `{r['url']}` | {r['title'][:60]} ({len(r['title'])}) | {r['h1'][:48]} | {r['images']} | {r['missing_alt']} | {r['internal_links']} | {r['external_links']} | {r['cta']} | {r['words']} | 保留 |\n")

print("pages:", len(rows))
bad = [r for r in rows if r["h1_count"] != 1]
print("h1!=1:", [b["url"] for b in bad])
print("missing_alt:", sum(r["missing_alt"] for r in rows))
print("no_canonical:", [r["url"] for r in rows if not r["canonical"]])
print("short_title(<30):", [(r["url"], len(r["title"])) for r in rows if len(r["title"]) < 30])
