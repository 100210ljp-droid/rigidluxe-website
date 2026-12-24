# SEO / GEO 与技术验收检查表（表 10）

| 检查项 | 工具 / 方法 | 结果 | 备注 |
|---|---|---|---|
| 页面总数 | `upgrade/_audit_urls.py` | 97 个 HTML + 404.html | 原 64 → 现 97 |
| 单一 H1 | 正则检查 | 100 % 通过 | h1!=1 为空 |
| 缺 Alt 图片 | 正则检查 | 0 | 100 % 覆盖 |
| Canonical 链接 | 正则检查 | 100 % 存在 | no_canonical 为空 |
| Title < 30 字符 | 正则检查 | 0 | 已修复 |
| Title > 70 字符 | 正则检查 | 0 | 已检查 |
| 响应式图片 | 自定义后处理 + manifest | 86 组变体 | 全站 width/height + srcset |
| 首屏优先加载 | LCP 候选 eager + fetchpriority="high" | 每页首张内容图 eager | 其余 lazy |
| 本地加载性能 | Playwright navigation timing | 桌面 ~200 ms DCL，移动 ~150 ms DCL | 无阻塞资源 |
| 移动端导航 | Playwright 390×844 | 手风琴、搜索面板、Escape 关闭正常 | 已修复 |
| CBM 计算器 | Playwright 验收用例 | 1001/20/60×40×30 → 51 箱、3.672 m³；mm 结果一致 | 通过 |
| 询价表单 | Playwright 自动带入测试 | swatch / CBM / 数量均可带入 | 通过 |
| 附件大小限制 | Playwright + JS 校验 | 16 MB 提示，不提交 | 通过 |
| UTM 归因 | Playwright sessionStorage + 表单提交 | attr_* 字段正常附加 | 通过 |
| AI 来源识别 | sessionStorage 规则 | 识别 chatgpt.com、perplexity.ai 等 | 已配置 |
| 搜索页 | 前端静态 JSON 过滤 | 空结果提示、有结果命中 6 条 | 通过 |
| 内链完整性 | 正则检查 | MISSING: {}（所有相对 html 链接有效） | 通过 |
| robots.txt | 文本检查 | `Disallow: /` | **待上线前修复** |
| Sitemap 域名 | 文本检查 | 占位 `example.com` | **待上线前修复** |
| 结构化数据 | JSON-LD | 首页 Organization + WebSite，FAQPage 自动注入 | 已覆盖 |
| 表单防垃圾 | honeypot | 隐藏字段 website | 已加入 |
| 隐私同意 | 表单 checkbox | required 勾选 | 已加入 |
| 404 页面 | 静态 | 存在并含导航链接 | 已覆盖 |
| QA 自动化 | `node qa-check.js` | Passed: true | 通过 |

## 待上线前必须处理

1. `site/robots.txt`：改为允许抓取并指向 `https://rigidluxe.com/sitemap.xml`。
2. `site/sitemap.xml`：生成正确域名版本。
3. 线上 meta robots 与 robots.txt 冲突需统一为 `index,follow`。
4. Cloudflare Pages Functions：确认 `BREVO_API_KEY`、`BREVO_SENDER_EMAIL` 环境变量已设置。
