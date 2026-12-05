# dankoe-longform-writer

An Agent Skill distilled from **12 flagship Dan Koe essays (53,318 words)** and **47 real editorial covers & inline diagrams** — designed to generate high-impact, contrarian long-form essays (Chinese & English) paired with Dan Koe's signature minimalist monochrome illustrations (`/pixrelay-img` or built-in image generators) and multi-platform distribution kits.

---

## 核心特性

- **量化语感指纹（`references/writing-dna.md`）**：
  - 60%–75% 短段（1–2 句）高呼吸感排版 + 金句独立成段；
  - 高密度第二人称对话与苏格拉底式反问；
  - 4 幕式经典叙事骨架：`痛点与反共识破题 → 共同敌人与跨学科升维 → 3–5 步命名可执行系统 → 身份跃迁冷静收尾`；
  - 中文去 AI 味红线（严禁翻译腔、“赋能/抓手/综上所述”、连续排比与破折号泛滥）。
- **极简哲学视觉体系（`references/visual-pixrelay-guide.md`）**：
  - **3 套 16:9 封面母版**：纯黑底白线点画哲学隐喻（母版 A）/ 米白棉纸复古铜版画（母版 B）/ 瑞士网格体系框架图（母版 C）；
  - **3 类文内结构配图**：黑底白线金句卡、极简概念树/流程图、认知反差对比图；
  - 内置**中文标签高清晰度出图规范**，全流程兼容 `/pixrelay-img` 指令与主流生图 Agent。
- **多平台「一鱼多吃」工作流 + 可复用渲染脚本（`scripts/render_xhs_cards.py`）**：
  - 微信公众号双主题内联 CSS HTML；
  - 小红书 3:4 竖版 `1080×1440` 极简黑金成品 PNG 卡片自动渲染；
  - X（Twitter）长推 Thread / X Articles 5:2 封面与引用推荐语 / 即刻短帖。

---

## 目录结构

```text
dankoe-longform-writer/
├── SKILL.md                            # Skill 主工作流（6 步闭环与终稿自检清单）
├── references/
│   ├── writing-dna.md                  # 量化语感指纹、4 幕骨架、标题公式与去 AI 味规则
│   └── visual-pixrelay-guide.md        # 封面/文内插图美学规范、/pixrelay-img 模板与中文标签规则
├── scripts/
│   └── render_xhs_cards.py             # 小红书 1080×1440 竖版极简黑金卡片 PNG 渲染脚本
├── LICENSE
└── README.md
```

---

## 安装方式

将本仓库克隆到你的全局 Skills 目录即可生效：

### Antigravity / Universal `.agents` Skills
```bash
git clone https://github.com/Camonanesi/dankoe-longform-writer.git ~/.agents/skills/dankoe-longform-writer
```

### Claude Code
```bash
git clone https://github.com/Camonanesi/dankoe-longform-writer.git ~/.claude/skills/dankoe-longform-writer
```

---

## 使用示例

在对话中直接输入选题即可触发本 Skill：

> 「用 `dankoe-longform-writer` 帮我写一篇关于 **AI 时代普通人如何靠一人公司建立不可替代性** 的深度长文，并用 `/pixrelay-img` 生成 1 张经典纯黑点画封面和 3 张纯中文标签结构配图，再拆成公众号 HTML、小红书 7 页卡片和 X 长推。」

### 单独运行小红书卡片渲染脚本

```bash
pip install playwright
python scripts/render_xhs_cards.py --images-dir ./images --out-dir ./xhs-cards
```

脚本会自动检测本地 Chrome / Edge（或 Playwright 内置 Chromium），将配置好的卡片文案与本地封面/结构图合成 `1080×1440` 纯黑极简 PNG 成品图。

---

## License

MIT License
