# RigidLuxe.com 全面升级 — 备份与恢复记录

- 记录日期：2026-12-24
- 站点目录：`Rigid-Box-Project/09-Development/`
- 代码仓库：`E:/2026-12-19-06-53-52/`（git，远程 `100210ljp-droid/rigidluxe-website`，分支 main）
- 升级前提交版本：`8fd5624`（Add Top 10 Wine Box Manufacturers article …）
- 升级前线上形态：Cloudflare Pages，构建输出目录 `Rigid-Box-Project/09-Development/site`

## 1. 备份内容（已执行）

备份位置：`Rigid-Box-Project/09-Development/backup/2026-12-24_pre_upgrade/`

| 备份项 | 路径 | 说明 |
|---|---|---|
| 静态站点全量（含全部 HTML / CSS / JS / 图片 / sitemap / robots） | `backup/2026-12-24_pre_upgrade/site/` | 8.9 MB，64 个 HTML 页面 + 46 张图片 + 字体/CSS/JS |
| 站点生成脚本 | `backup/2026-12-24_pre_upgrade/build_site.py` | 186 KB |
| 结构化内容数据 | `backup/2026-12-24_pre_upgrade/content_data.py` | 72 KB（PRODUCTS / INDUSTRIES / MATERIALS / FACTORY / BUYING / GUIDES / BLOG_POSTS） |
| 构建后修补脚本 | `backup/2026-12-24_pre_upgrade/audit_fix_patch.py` | 20 KB |
| QA 脚本 | `backup/2026-12-24_pre_upgrade/qa-check.js` | Playwright 移动/桌面自检 |
| 询价后端函数 | `backup/2026-12-24_pre_upgrade/functions/` | Cloudflare Pages Function `/api/quote`（Brevo 发信） |
| Node 配置 | `backup/2026-12-24_pre_upgrade/package.json` | — |
| Git 版本 | `8fd5624` | 可 `git checkout 8fd5624 -- Rigid-Box-Project/09-Development` 恢复 |

> 媒体素材：站点图片全部位于 `site/assets/images/`，已随 `site/` 一并备份；品牌母版（VI、Logo 源文件）位于仓库 `08-Images/` 与 `10-Reports/`，不在本次改动范围内。

## 2. 隔离恢复验证（已执行）

在 `backup/_restore_test/` 中用备份副本独立重建：

```
cp -r backup/2026-12-24_pre_upgrade/site backup/_restore_test/site
cp backup/2026-12-24_pre_upgrade/{build_site.py,content_data.py,audit_fix_patch.py} backup/_restore_test/
cd backup/_restore_test && python build_site.py          # exit 0
ls site/*.html | wc -l                                   # 64
python audit_fix_patch.py                                # patched 64 pages + 404.html
```

结果：`exit=0`，生成 64 个 HTML 页面，修补脚本正常，备份可完整恢复。测试目录随后清理。

## 3. 恢复路径（回滚方式）

**方式 A — 只回滚静态产物（最快，约 30 秒）**

```bash
cd E:/2026-12-19-06-53-52/Rigid-Box-Project/09-Development
rm -rf site && cp -r backup/2026-12-24_pre_upgrade/site ./site
```

**方式 B — 连生成脚本一起回滚**

```bash
cd E:/2026-12-19-06-53-52/Rigid-Box-Project/09-Development
rm -rf site && cp -r backup/2026-12-24_pre_upgrade/site ./site
cp backup/2026-12-24_pre_upgrade/{build_site.py,content_data.py,audit_fix_patch.py,qa-check.js} ./
cp -r backup/2026-12-24_pre_upgrade/functions ../../
```

**方式 C — Git 回滚**

```bash
cd E:/2026-12-19-06-53-52
git checkout 8fd5624 -- Rigid-Box-Project/09-Development functions
```

## 4. 隔离测试环境

| 项目 | 设置 | 状态 |
|---|---|---|
| 测试构建输出 | `Rigid-Box-Project/09-Development/site/`（本机预览用） | 已运行 |
| 本地预览 | `python -m http.server 8765 --bind 127.0.0.1 --directory site` → http://127.0.0.1:8765/index.html | HTTP 200 |
| 索引状态 | `site/robots.txt` 为 `User-agent: * / Disallow: /` + `Sitemap: https://example.com/sitemap.xml`（占位域名）；页面 `meta robots` 为 `index,follow`（构建默认值） | 已确认，见下方风险说明 |
| 线上现状核查 | 2026-12-24 实测 `https://rigidluxe.com/` 返回 200；线上 `robots.txt` 仍为 `Disallow: /`，`meta robots` 为 `index,follow`，线上版本为 `8fd5624` | 已确认 |
| 线上隔离 | 升级期间不推送、不部署；Cloudflare Pages 保持 `8fd5624` 版本 | 已确认 |

> 风险提示（上线前必须处理）：线上 `robots.txt` 禁止抓取，但页面 meta 为 `index,follow` 且被搜索引擎读取过，存在“规则冲突”造成的收录状态不一致；且 `robots.txt` 中的 Sitemap 指向占位域名 `example.com`。正式上线时将一并改为允许抓取 + 正确 Sitemap 地址，并在 GSC 提交站点地图。

> 结论：改版在本地隔离环境完成，正式站未受影响；只有在用户确认上线后才恢复索引并部署。
