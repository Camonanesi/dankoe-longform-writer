---
name: dankoe-longform-writer
description: >-
  Write high-impact long-form essays, newsletters, and deep-dive articles distilled
  from Dan Koe's writing style (The Koe Letters, The 2-Hour Writer, HUMAN 3.0),
  complete with matching minimalist philosophical cover art and inline conceptual
  diagrams generated via /pixrelay-img. Use when the user asks to write a Dan Koe
  style essay/newsletter/article, rewrite a draft in Dan Koe's voice, or generate
  Dan Koe style cover and inline illustrations.
---

# Dan Koe 风格深度长文与视觉配图技能（`/pixrelay-img` 驱动）

本技能基于对 Dan Koe 12 篇代表性长文（53,318 词真实语料）及 47 张官网封面/文内插图的定量与视觉蒸馏构建，用于在中文或英文语境下稳定产出具备**反共识穿透力、极简视觉美感与零 AI 腔**的深度长文。

## 核心参考文档（按需加载）

- **文字风格、句式指纹与叙事骨架**：[references/writing-dna.md](references/writing-dna.md)
- **封面图/文内插图视觉规范与 `/pixrelay-img` 提示词模板**：[references/visual-pixrelay-guide.md](references/visual-pixrelay-guide.md)

---

## 标准执行流程（5 步闭环）

### 第 1 步：锁定「敌人 → 新身份 → 新世界」核心立意
动笔前先向用户确认或自行提炼 4 个锚点（不直接写流水账大纲）：
1. **共同敌人（The Enemy）**：本篇要正面击碎的平庸共识或错误建议是什么？（例：“先选一个极细分赛道”“每天打卡式努力”）
2. **新身份（New Identity）**：读者读完后愿意代入的高阶身份是什么？（例：“一人公司建筑师”“高意识综合者”）
3. **核心框架（The System）**：把抽象洞见落成 3–5 步可执行系统或心智模型。
4. **目标语言与字数**：默认中文深度长文 2,500–4,500 字（或英文 2,000–3,500 words）。

### 第 2 步：按「4 幕式骨架」撰写正文
写作前先读取 [references/writing-dna.md](references/writing-dna.md)，严格遵守以下硬指标：
- **开篇 3 句破冰**：用「反常识断言 + 痛点场景共鸣 + 抛出悬念」开局，禁止“在当今社会/随着科技发展”式废话。
- **高频短段与呼吸感**：**60%–75% 段落控制在 1–2 句内**；长推演段后必须紧跟一句独立成段的暴击金句。
- **一对一第二人称对话**：通篇用“你/你的”与读者对话，每 150–250 字穿插 1 个苏格拉底式反问，逼迫读者自我对照。
- **严防 AI 味**：禁止高频滥用“不是 A 而是 B”、满篇破折号、空洞形容词和结尾强行拔高升华。

### 第 3 步：规划 1 张封面图 + 2–4 张文内插图位置
先读取 [references/visual-pixrelay-guide.md](references/visual-pixrelay-guide.md)，为文章规划配图槽位：
- **封面图（必选，1 张，16:9）**：按文章气质三选一：
  - *母版 A（最经典）*：纯黑底 `#000000` + 纯白细腻点刻/等高线超现实哲学隐喻（无文字）。
  - *母版 B（深度思辨）*：米白棉纸纹理底 + 黑色复古铜版画/木刻交叉排线概念隐喻（无文字）。
  - *母版 C（宏大体系）*：米白纸纹 + 极简同心圆/四象限几何架构图（仅含极简核心词）。
- **文内插图（2–4 张，严禁堆砌装饰废图）**：
  - *转折金句处* → **黑底白线哲学金句卡（`1:1`）**：上方极简白线隐喻 + 底部 1 句 ≤12 字核心金句。
  - *方法论系统处* → **黑底白线极简概念树/流程图（`1:1` 或 `16:9`）**：纯黑底、细白圆框与弧线箭头、极简无衬线层级词。
  - *反共识批判处* → **白底/米白认知反差图（`16:9`）**：钟形曲线或极简二分对比图。

### 第 4 步：统一调用 `/pixrelay-img` 生成全部配图
**所有封面图与文内插图必须通过 `/pixrelay-img` 实现**，不得随意换用风格割裂的彩色 3D 渲染或廉价卡通风：
1. 按 [references/visual-pixrelay-guide.md](references/visual-pixrelay-guide.md) 的模板为每张图生成精准提示词（显式锁定色板、画幅比例、构图负空间与无多余乱码文字约束）。
2. 调用 `/pixrelay-img` 逐张出图（若当前会话未自动触发 `/pixrelay-img` 工具，则明确输出可直接一键执行的 `/pixrelay-img` 指令块并引导或触发生成）。
3. 核验生成图片是否符合以下 3 条视觉红线：
   - 无五颜六色赛博朋克霓虹渐变（除非母版 C 刻意使用克制的三色分区）；
   - 画面负空间 ≥ 50%，视线焦点唯一；
   - 中文/英文标签无乱码、无多余水印；不达标则微调提示词用 `/pixrelay-img` 重出。
4. 将最终图片按相对路径回填进 Markdown 正文对应插槽。

### 第 5 步：终稿自检清单（交付前必核）
- [ ] 标题是否具备「反共识 / 身份跃迁 / 明确结果」三要素之一？
- [ ] 前 150 字内是否已点明“共同敌人”并让读者产生被说中的刺痛感？
- [ ] 短段落（1–2 句）占比是否达到 60% 以上？节奏是否像导师面对面交谈？
- [ ] 抽象哲学之后，是否给出了具体可抄作业的 3–5 步行动清单？
- [ ] 封面图与文内插图是否均已按 Dan Koe 视觉规范通过 `/pixrelay-img`（或内置生图工具）生成并正确嵌入？

### 第 6 步（可选延伸）：多平台「一鱼多吃」分发包
长文定稿后，按需一键拆解并输出至同级 `distribution/` 目录：
1. **微信公众号 HTML（`wechat-export.html`）**：全内联 CSS 样式、支持暗黑/白底双主题切换与一键复制粘贴，直接粘进微信公众平台后台。
2. **小红书 3:4 竖版图文卡片（`xiaohongshu-cards.md` + `xhs-cards/slide_01..07.png`）**：1080×1440 纯黑极简瑞士排版，将已生成的封面与文内结构图直接嵌入对应卡片页，输出可直接发布的成品 PNG。
3. **X（Twitter）长推 Thread（`x-thread.md`）**：8–10 条短平快节奏推文，明确标注封面与结构图的挂图槽位。
4. **即刻 / 朋友圈短帖（`jike-posts.md`）**：输出 3 个不同切口版本（反共识暴击版 / 第一人称踩坑版 / 实操清单版）用于错峰分发。
