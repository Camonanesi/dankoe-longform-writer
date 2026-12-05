# Dan Koe 视觉美学规范与 `/pixrelay-img` 提示词模板库

本规范直接逆向自 Dan Koe 官网（`thedankoe.com`）真实抓取的 9 张封面图与 38 张文内插图，全部面向 **`/pixrelay-img`** 生图工作流设计。

---

## 一、视觉总纲（核心辨识度）

Dan Koe 的视觉体系之所以在信息流里一眼就能认出来，靠的不是炫技，而是极度克制的**“极简哲学感 + 高反差留白”**：
- **主色板**：
  - 暗黑系：纯黑底 `#000000` + 纯白 `#FFFFFF` 线稿/点刻（占 70% 作品）
  - 纸纹系：暖米白棉纸纹理 `#F2EFE7` + 炭黑墨水 `#1A1A1A` 铜版画排线（占 20% 作品）
  - 体系图：浅灰米白纸纹 `#ECECE8` + 极简黑线 + 克制的红/蓝/绿功能分区色（占 10% 宏大框架文）
- **绝对禁止（Negative Constraints）**：
  - 禁止 3D 渲染塑料质感、霓虹赛博朋克炫光、高饱和多色渐变背景、廉价扁平商业插画小人、复杂噪点光效；
  - 封面图禁止堆满密密麻麻的小字或花哨排版。

---

## 二、封面图 3 套 `/pixrelay-img` 提示词模板（统一 `16:9` 横版）

### 母版 A：纯黑底白线点刻哲学隐喻（最经典，适配 80% 个人成长/创作者/反共识长文）
*参考真图：`02-the-anti-niche/images/cover.png`、`04-most-profitable-niche/images/cover.png`*

```text
/pixrelay-img 16:9 widescreen editorial cover illustration in Dan Koe's signature minimalist philosophical style. Pitch-black pure #000000 background with vast negative space (at least 60% empty black). Pure white #FFFFFF fine stipple shading and crisp delicate contour line art only, strictly monochrome black and white. Subject: [在此替换为具体哲学隐喻，例如：a minimalist human profile silhouette gazing into a circular floating mirror held by a single graceful white-outlined hand, with tiny symbolic icons of books, compass, pen nib, and leaves orbiting the outer rim of the mirror / OR a glowing topographic contour-line human figure floating weightlessly in a quiet starry void framed by subtle flowing white contour waves]. No text, no letters, no watermarks, no color, no 3D shading, ultra-clean gallery print aesthetic.
```

### 母版 B：米白纸纹复古铜版画隐喻（适配深度思维、认知升级、哲学/心理学长文）
*参考真图：`06-think-like-a-genius/images/cover.jpg`*

```text
/pixrelay-img 16:9 widescreen minimalist editorial illustration on warm off-white textured fine cotton paper (#F2EFE7). Centered vintage black ink woodcut engraving and fine cross-hatching pen illustration with generous empty paper margins around the subject. Subject: [在此替换为具体视觉双关隐喻，例如：an anatomical human brain split cleanly down the middle, with the right hemisphere carved into ascending stone stairs and a tiny lone ink-drawn figure climbing between the two halves / OR an open vintage hardcover book whose pages fold upward into a soaring mountain ridge with a tiny solitary climber]. Strictly monochrome black ink on cream paper, crisp engraved linework, zero text, no modern gradients, museum archival print aesthetic.
```

### 母版 C：米白纸纹极简体系框架封面（适配万字知识库、多维成长模型长文）
*参考真图：`01-human-3-0-knowledge-base/images/cover.jpg`*

```text
/pixrelay-img 16:9 widescreen clean editorial infographic cover on subtle off-white fine paper texture (#ECECE8). Centered minimalist geometric diagram: [在此替换为模型几何结构，例如：three clean concentric rings colored in muted coral red, clear azure blue, and vibrant emerald green, intersected by thin black orthogonal X and Y axis arrows with a small white center circle]. Crisp modern Swiss sans-serif typography placing a bold short title "[极简主标题，如 HUMAN 3.0]" at top center, and four concise corner labels ("[象限1]", "[象限2]", "[象限3]", "[象限4]") with ultra-clean whitespace. Flat graphic design, razor-sharp lines, zero clutter, no drop shadows, no decorative icons.
```

---

## 三、文内插图 3 类 `/pixrelay-img` 提示词模板（每篇配 2–4 张）

### 插图类型 1：黑底白线哲学金句卡（`1:1` 方形，放在核心认知反转段落后）
*参考真图：`02-the-anti-niche/images/inline_01.png`*

```text
/pixrelay-img 1:1 square minimalist quote card in Dan Koe's signature black-and-white aesthetic. Pure #000000 solid black background. Upper 70% features a clean, delicate white stipple-and-line philosophical illustration of [具体极简符号/剪影隐喻，如 a lone silhouette stepping out of a rigid geometric cage into an open constellation]. Lower 20% features a single crisp white minimalist sans-serif sentence centered with wide breathing room: "[放入不超过12字的核心暴击金句]" and tiny subtle muted grey attribution underneath. Strictly black and white, zero color, zero clutter, high-contrast social-shareable design.
```

### 插图类型 2：黑底白线极简概念树 / 系统流程图（`1:1` 或 `16:9`，放在“方法论步骤”段落）
*参考真图：`05-write-authentic-content-ai-era/images/inline_01.png`*

```text
/pixrelay-img 1:1 square minimalist conceptual flowchart diagram on a pure solid #000000 black background. Crisp thin white vector lines (#FFFFFF), clean circular nodes with thin white stroke, smooth curved connector branches ending in tiny solid white dots, modern geometric sans-serif white typography. Top node circle: "[起点核心词，如 你 / YOU]". Three parallel vertical columns branching cleanly below: Column 1 "[支柱1]" -> "[子项列表]"; Column 2 "[支柱2]" -> "[子项列表]"; Column 3 "[支柱3]" -> "[子项列表]". Bottom converging curved lines into a single circle node: "[终点产出词，如 影响力 / CONTENT]". Strictly monochrome black and white, flat Swiss editorial typography, zero icons, zero gradients, generous black margins.
```

### 插图类型 3：白底极简认知反差对比图（`16:9`，放在“批判主流误区”段落）
*参考真图：`06-think-like-a-genius/images/inline_03.jpg`*

```text
/pixrelay-img 16:9 minimalist clean editorial comparison diagram on pure white #FFFFFF background. Simple thin black ink hand-drawn vector lines showing a crisp two-side mental model contrast: left side labeled "[平庸大众路径]" showing tangled looping arrows going in circles inside a tight box; right side labeled "[清醒创造者路径]" showing a single focused upward compounding curve breaking out into open space. Clean modern sans-serif black typography, at most one muted accent color (soft slate blue), generous white margins, crisp publication infographic quality, no clutter.
```

---

## 四、`/pixrelay-img` 实战调用与质量把关规则

1. **一文一视觉主线**：同一篇文章内，封面图与文内插图优先保持同色系呼应（例如封面选**母版 A 纯黑底**，文内就搭配**类型 1 黑底金句卡 + 类型 2 黑底概念树**；封面选**母版 B 米白铜版画**，文内搭配**米白纸纹概念图 + 类型 3 白底对比图**）。
2. **严格控字与中文标签高清晰度规范**：
   - 中文长文优先默认输出**纯中文标签**结构图（封面图仍保持零文字）；
   - 提示词中显式指定无衬线中文字体风格：`clean modern Simplified Chinese sans-serif (PingFang / Noto Sans SC / Source Han Sans style)` + `zero English text` + `verify every Chinese character has exact strokes`；
   - 单节点优先使用 **2–4 个常用简体汉字**（如 `心智 / 系统 / 资产`、`思考 / 写作 / 系统 / 杠杆`），单张图总字数尽量 ≤ 20 字且避开生僻字；
   - 若出现笔画黏连或错字，立刻简化文案重出或改用程序化 1080×1440 HTML/PNG 渲染。
3. **图文节奏感**：全文每 700–1,000 字插入 1 张高信息密度插图，确保每张图都在帮读者“一秒看懂刚读完的抽象模型”，绝不插无意义的装饰图。
