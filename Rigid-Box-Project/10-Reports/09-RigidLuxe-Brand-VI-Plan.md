# RigidLuxe Brand & Visual Identity Plan

**Brand:** RigidLuxe Packaging Co., Ltd.  
**Domain:** https://rigidluxe.com  
**Prepared for:** Rigid Box Manufacturing外贸独立站  
**Date:** 2026-12-20  
**Status:** VI规划完成；Logo/SVG已生成；待落地到站点CSS与构建脚本

---

## 1. 品牌定位（Brand Positioning）

### 1.1 一句话定位
> **Rigid boxes engineered like luxury goods — manufactured at factory-direct scale.**

### 1.2 目标受众
- 北美 / 西欧 / 澳新的 DTC 品牌、奢侈品、美妆、香水、珠宝、酒类、电子产品品牌方
- 贸易公司、亚马逊 / Shopify 卖家、礼品包装进口商
- 采购决策者：采购经理、品牌经理、创始人、产品设计师

### 1.3 品牌人格
- **Precision（精准）**：结构、公差、装配感
- **Quiet Luxury（静奢）**：不张扬、细节控、材质说话
- **Factory-Confident（工厂自信）**：有产线、有设备、有质检，不是纯贸易
- **Global-Ready（全球交付）**：出口文件、MOQ、交期、物流清晰

### 1.4 核心信息层级
1. **What we do:** Custom rigid box manufacturing for premium brands.
2. **How we differ:** Structure-led design + material-first engineering + export-grade QC.
3. **Proof points:** MOQ 5,000, OEM/ODM, factory-direct from Shenzhen, multi-industry cases.

---

## 2. 品牌命名与域名

- **品牌名：** RigidLuxe
- **完整公司名：** RigidLuxe Packaging Co., Ltd.
- **域名：** rigidluxe.com
- **可用性：** RDAP Verisign 404 + DNS NXDOMAIN + 无搜索重名（截至 2026-12-19）
- **注意：** 未进行 USPTO/EUIPO/UKIPO 正式商标检索，建议在注册域名后委托律师做 TM 清关。

---

## 3. 色彩系统（Color System）

色彩继承现有站点高端感，并做 RigidLuxe 专属校准。所有色值以 sRGB HEX 为准。

| Token | HEX | 名称 | 用途 |
|-------|-----|------|------|
| `--warm-ivory` | `#F9F6EF` | 暖象牙白 | 页面主背景、卡片底色 |
| `--soft-white` | `#FFFFFF` | 纯白 | 卡片、弹窗、高光区域 |
| `--charcoal` | `#1F2930` | 炭灰 | 正文主色、次级标题 |
| `--deep-grey` | `#5A6369` | 深灰 | 辅助文字、meta 信息 |
| `--champagne` | `#D4B87E` | 香槟金 | 品牌强调色、CTA 点缀、hover |
| `--neutral-beige` | `#D8D1C3` | 中性米 | 分隔线背景、微妙分区 |
| `--ink` | `#16233A` | 深海军蓝 | 主按钮、导航、信任条、标题 |
| `--line` | `#E3DED3` | 线条色 | 边框、分隔线 |
| `--muted` | `#6B747A` | 静音灰 | 说明文字、caption |

### 使用规则
- **主色比例：** 70% ivory/white → 20% charcoal/ink → 10% champagne
- **Champagne 仅用于：** hover 下划线、编号、数字强调、图标、gold 按钮、工艺细节高亮
- **Ink 用于：** 主 CTA 按钮、导航、信任条、footer、关键标题
- **避免：** 使用高饱和金、渐变背景、霓虹色、emoji

---

## 4. 字体系统（Typography）

### 4.1 字体栈
- **标题字体：** `Georgia, "Times New Roman", serif`
- **正文字体：** `Inter, "Helvetica Neue", Arial, "Noto Sans", sans-serif`

### 4.2 字体使用规范

| 元素 | 字体 | 大小 | 字重 | 行高 | 字距 |
|------|------|------|------|------|------|
| H1 | Georgia | clamp(38px, 5vw, 68px) | 500 | 1.08 | -0.02em |
| H2 | Georgia | clamp(30px, 3.4vw, 48px) | 500 | 1.12 | -0.02em |
| H3 | Georgia | 24px | 500 | 1.18 | -0.01em |
| H4 | Georgia | 20px | 500 | 1.25 | normal |
| Body | Inter | 16px | 400 | 1.65 | normal |
| Caption | Inter | 11-12px | 400-700 | 1.45 | 0.08-0.18em |
| Button | Inter | 13px | 700 | 1.2 | 0.01em |
| Nav | Inter | 13px | 400 | 1.2 | normal |

### 4.3 排版原则
- 标题避免全大写，保持编辑感（editorial feel）
- 英文正文最大宽度 660px，保证可读性
- 使用 `letter-spacing` 增加小字号 caps 的呼吸感

---

## 5. Logo 系统（Logo System）

### 5.1 Logo 构成
RigidLuxe Logo 由 **品牌标识（Monogram）+ 字标（Wordmark）** 组成。

#### Monogram: RL
- 将字母 **R** 与 **L** 融合为一个稳定的方形结构
- 外框为 1.5px 线条，内部保留几何留白
- 整体比例 1:1，最小使用尺寸 24px

#### Wordmark: RigidLuxe
- 字体：Inter / Helvetica Neue，Bold，14-15px
- 字距：自然字距，不压缩
- 完整版：RL monogram + "RigidLuxe" + "Packaging Co., Ltd." tagline

### 5.2 Logo 版本
1. **主 Logo（Primary）**：Monogram + Wordmark，深色（ink）用于浅色背景
2. **反白 Logo（Reversed）**：白色版本，用于 dark section / footer / ink 背景
3. **单色 Logo（Monochrome）**：纯 ink 或纯 champagne，用于水印、雕刻、印刷
4. **Favicon**：RL monogram 16×16 / 32×32 / 180×180

### 5.3 安全空间与最小尺寸
- Logo 周围最小留白 = monogram 高度的 0.5 倍
- 数字端最小高度：header 中 34px；footer 中 28px
- 不允许：拉伸、旋转、改变颜色比例、添加阴影、与背景图融合导致不可读

### 5.4 文件清单（将生成）
- `logo-rigidluxe.svg` — 主矢量 Logo
- `logo-rigidluxe-reversed.svg` — 反白版本
- `favicon-rigidluxe.svg` — 浏览器 tab 图标
- `apple-touch-icon-rigidluxe.png` — 180×180
- `og-rigidluxe.jpg` — 1200×630 社交分享图

---

## 6. 摄影与视觉风格（Photography Style）

### 6.1 风格关键词
- **Soft editorial light** — 柔和编辑光，避免硬影棚光
- **Warm ivory & charcoal** — 暖象牙白与炭灰为主
- **Champagne gold accents** — 香槟金作为细节点缀
- **Material honesty** — 真实材质：纸纹、烫金、磁吸、 ribbon pull
- **Negative space** — 大量留白，产品为中心
- **Lifestyle hints** — 轻微生活场景（阴影、植物、桌面），不抢主体

### 6.2 构图原则
- 产品占画面 40-60%
- 使用 45° 或平视角度展示开合结构
- 同一张图中不超过 3 个盒子，避免杂乱
- 背景统一为 `#F9F6EF` 或轻微阴影墙面

### 6.3 禁止事项
- 渐变背景
- 过度饱和
- 廉价塑料感
- 与产品无关的道具
- 水印/品牌Logo覆盖产品

---

## 7. UI 组件规范（UI Components）

### 7.1 按钮
| 类型 | 背景 | 文字 | 边框 | Hover |
|------|------|------|------|-------|
| Primary | #16233A | #FFFFFF | transparent | #0F1A2B |
| Secondary | transparent | #1F2930 | #1F2930 | #FFFFFF bg |
| Gold | #D4B87E | #1F2930 | transparent | #C9A966 |
| Ghost | rgba(255,255,255,.12) | #FFFFFF | rgba(255,255,255,.45) | rgba(255,255,255,.2) |

### 7.2 卡片
- 背景：#FFFFFF
- 边框：1px solid #E3DED3
- 圆角：4px
- 阴影：0 18px 50px rgba(31,41,48,.10)
- 图片区域：aspect-ratio 3/2，object-fit cover

### 7.3 表单与输入
- 边框：1px solid #E3DED3
- 聚焦：border-color #D4B87E，outline 2px rgba(212,184,126,.25)
- 错误：border-color #C45B4A（保留现有红色）

### 7.4 图标
- 线性图标，1.5-2px stroke
- 主色：ink 或 champagne
- 不使用填充感过强的图标

---

## 8. 辅助图形与纹理（Secondary Graphics）

### 8.1 网格纹理（Grid Texture）
- 1px 线条，champagne 5% 透明度
- 用于 hero 背景、section 分隔，增加结构感

### 8.2 角标元素（Corner Marks）
- 用 L 形角标表示 "precision / engineering"
- 用于产品图角落、工艺图标注

### 8.3 编号系统
- 产品卡片使用 "Structure 01 / 02 / 03..."
- 工艺步骤使用大号 Georgia 数字 + champagne 色

---

## 9. 应用示例（Application Examples）

### 9.1 网站 Header
- 左侧：RL monogram + "RigidLuxe" wordmark
- 右侧：导航 + Request a Quote（ink primary）+ WhatsApp（gold）

### 9.2 名片（预留）
- 正面：Logo + 人名 + 职位
- 背面：联系方式 + 工厂地址
- 材质建议：350g 特种纸 + 局部 UV / 烫香槟金

### 9.3 画册（预留）
- 封面：大字 "Rigid boxes engineered like luxury goods"
- 内页：留白 40% 以上，产品大图 + 工艺参数表

### 9.4 包装箱唛头（Shipping Mark）
- 使用 monochrome Logo
- 标注：Made in China / RigidLuxe Packaging Co., Ltd. / 净重/毛重

---

## 10. 执行清单（Action Items）

| # | 任务 | 状态 | 负责人 |
|---|------|------|--------|
| 1 | 输出 VI 规划文档 | 已完成 | 助手 |
| 2 | 生成 Logo SVG / Favicon / OG 图 | 待执行 | 助手 |
| 3 | 更新 CSS 变量与组件样式 | 待执行 | 助手 |
| 4 | 替换 build_site.py 中 COMPANY 常量 | 待执行 | 助手 |
| 5 | 更新所有页面 header brand 文案 | 待执行 | 助手 |
| 6 | 生成品牌视觉 mood board | 待执行 | 助手 |
| 7 | QA 验证所有页面 Logo/品牌一致性 | 待执行 | 助手 |
| 8 | 用户确认后注册 rigidluxe.com 域名 | 待用户操作 | 用户 |
| 9 | 委托律师进行 USPTO/EUIPO/UKIPO 商标检索 | 待用户操作 | 用户 |

---

## 11. 注意事项

1. **域名可用性仅通过 RDAP/DNS/网络搜索初步验证**，不代表商标可注册。
2. 建议注册域名后立即配置 DNS / SSL，并替换站点 `DOMAIN` 常量。
3. 本 VI 规划基于现有站点视觉资产延伸，未推翻既有设计，避免重复工作。
4. 品牌名 RigidLuxe 在网站上线前可继续微调；一旦域名注册即锁定。
