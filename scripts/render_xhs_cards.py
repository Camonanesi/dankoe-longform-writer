"""
Render Dan Koe-style 3:4 (1080x1440) monochrome Xiaohongshu carousel PNG cards
using Playwright + local Chrome/Edge (or bundled Chromium).

Usage:
    python render_xhs_cards.py --images-dir ./images --out-dir ./xhs-cards
"""

import argparse
import base64
import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

COMMON_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px;
  height: 1440px;
  background: #000000;
  color: #ffffff;
  font-family: "PingFang SC", "Microsoft YaHei", "Noto Sans SC", -apple-system, sans-serif;
  overflow: hidden;
  -webkit-font-smoothing: antialiased;
}
.card {
  width: 1080px;
  height: 1440px;
  background: #000000;
  padding: 72px 84px 68px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
}
.topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 22px;
  letter-spacing: 4px;
  color: #6b6b6b;
  font-weight: 500;
  border-bottom: 1px solid #1f1f1f;
  padding-bottom: 24px;
}
.footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 22px;
  letter-spacing: 2px;
  color: #6b6b6b;
  border-top: 1px solid #1f1f1f;
  padding-top: 24px;
}
.tag {
  font-size: 24px;
  letter-spacing: 4px;
  color: #8c8c8c;
  margin-bottom: 22px;
  font-weight: 500;
}
.h1 {
  font-size: 62px;
  line-height: 1.28;
  font-weight: 700;
  color: #ffffff;
  letter-spacing: 1px;
}
.h2 {
  font-size: 50px;
  line-height: 1.32;
  font-weight: 700;
  color: #ffffff;
  letter-spacing: 0.5px;
}
.sub {
  font-size: 32px;
  line-height: 1.6;
  color: #b5b5b5;
  margin-top: 26px;
}
.body {
  font-size: 33px;
  line-height: 1.75;
  color: #d8d8d8;
}
.body strong { color: #ffffff; font-weight: 700; }
.quote {
  border-left: 5px solid #ffffff;
  padding: 24px 32px;
  background: #0e0e0e;
  font-size: 34px;
  line-height: 1.6;
  font-weight: 700;
  color: #ffffff;
}
.box {
  border: 1px solid #2b2b2b;
  background: #0a0a0a;
  border-radius: 10px;
  padding: 30px 34px;
}
.box-title {
  font-size: 28px;
  font-weight: 700;
  color: #ffffff;
  margin-bottom: 12px;
  letter-spacing: 1px;
}
.box-desc {
  font-size: 27px;
  line-height: 1.65;
  color: #bdbdbd;
}
.diagram-wrap {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
}
.diagram-wrap img { display: block; object-fit: contain; }
.accent-line {
  width: 72px;
  height: 4px;
  background: #ffffff;
  margin-bottom: 36px;
}
"""


def detect_browser_executable() -> str | None:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
    ]
    for path in candidates:
        if Path(path).exists():
            return path
    for cmd in ("google-chrome", "chromium", "msedge"):
        found = shutil.which(cmd)
        if found:
            return found
    return None


def img_data_uri(img_path: Path) -> str:
    if not img_path.exists():
        return ""
    ext = img_path.suffix.lower().lstrip(".")
    mime = "jpeg" if ext in ("jpg", "jpeg") else ext
    b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
    return f"data:image/{mime};base64,{b64}"


def wrap_slide(
    page_num: int,
    total_pages: int,
    inner_html: str,
    header_left: str = "THE ONE-PERSON SYSTEM",
    footer_left: str = "AI 时代 · 一人公司",
    footer_right: str = "向右滑动 →",
) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<style>{COMMON_CSS}</style>
</head>
<body>
  <div class="card">
    <div class="topbar">
      <span>{header_left}</span>
      <span>{page_num:02d} / {total_pages:02d}</span>
    </div>
    {inner_html}
    <div class="footer">
      <span>{footer_left}</span>
      <span>{footer_right}</span>
    </div>
  </div>
</body>
</html>"""


def build_example_slides(images_dir: Path) -> list[str]:
    """Customize this list for each new article."""
    cover_uri = img_data_uri(images_dir / "cover.jpg")
    contrast_uri = img_data_uri(images_dir / "inline_01_contrast.jpg")
    tree_uri = img_data_uri(images_dir / "inline_02_topic_tree.jpg")
    flywheel_uri = img_data_uri(images_dir / "inline_03_flywheel.jpg")

    cover_block = (
        f'<div class="diagram-wrap" style="margin-top: 20px;">'
        f'<img src="{cover_uri}" style="width: 100%; max-height: 620px; border-radius: 8px;" />'
        f"</div>"
        if cover_uri
        else ""
    )

    slides = [
        wrap_slide(
            1,
            7,
            f"""
            <div style="flex: 1; display: flex; flex-direction: column; justify-content: space-between; padding: 48px 0 18px;">
              <div>
                <div class="accent-line"></div>
                <div class="h1">AI 正在淘汰<br/>“专业人士”</div>
                <div class="sub">普通人如何靠「一人公司」建立不可替代性？</div>
              </div>
              {cover_block}
            </div>
            """,
        ),
        wrap_slide(
            2,
            7,
            """
            <div style="flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 44px;">
              <div>
                <div class="tag">01 / 认知陷阱</div>
                <div class="h2">你以为在筑高墙，<br/>其实在涨潮的海滩堆沙堡</div>
              </div>
              <div class="body" style="display: flex; flex-direction: column; gap: 30px;">
                <p>去年拼命背 500 个 Prompt、考三张 AI 证书的人，今年反而更焦虑了。</p>
                <p>因为每过三个月，新模型就会把你刚练熟的技巧，打包成一个免费按钮。</p>
                <p>当智力像自来水一样按度计费，你越证明自己<strong>“专业、标准、不出错”</strong>，就越像一个随时能被 API 替换的接口。</p>
              </div>
              <div class="quote">
                AI 淘汰的从来不是普通人。<br/>
                AI 淘汰的，是活得像机器一样的“专业人士”。
              </div>
            </div>
            """,
        ),
        wrap_slide(
            3,
            7,
            f"""
            <div style="flex: 1; display: flex; flex-direction: column; justify-content: space-between; padding: 34px 0 28px;">
              <div>
                <div class="tag">02 / 底层真相</div>
                <div class="h2">标准答案归零，个人视角暴涨</div>
              </div>
              <div class="diagram-wrap" style="margin: 12px 0;">
                {f'<img src="{contrast_uri}" style="width: 100%; max-height: 540px;" />' if contrast_uri else ''}
              </div>
              <div class="body" style="display: flex; flex-direction: column; gap: 22px;">
                <p>凡是能写成标准手册的技能都会跌向零。</p>
                <p>真正稀缺的，是你踩过坑后长出来的<strong>视角、品味与判断体系</strong>。</p>
              </div>
            </div>
            """,
        ),
        wrap_slide(
            4,
            7,
            """
            <div style="flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 38px;">
              <div>
                <div class="tag">03 / 身份跃迁</div>
                <div class="h2">一人公司 ≠ 一个人干十个人的活</div>
              </div>
              <div style="display: flex; flex-direction: column; gap: 24px;">
                <div class="box">
                  <div class="box-title" style="color: #8c8c8c;">✗ 自由职业者（旧剧本）</div>
                  <div class="box-desc">自己写稿、拍片、做客服、算账，用时间硬扛，本质是给自己当黑心老板。</div>
                </div>
                <div class="box" style="border-color: #ffffff;">
                  <div class="box-title">✓ 现代一人公司（新剧本）</div>
                  <div class="box-desc" style="color: #e5e5e5;">极小的个体核心 × 代码、媒体与 AI 杠杆。一台电脑、一套清晰思想，就能撬动中型企业的触达力。</div>
                </div>
              </div>
              <div class="quote">
                你不需要找一个垂直赛道。<br/>
                你自己，就是那个赛道。
              </div>
            </div>
            """,
        ),
        wrap_slide(
            5,
            7,
            f"""
            <div style="flex: 1; display: flex; flex-direction: column; justify-content: space-between; padding: 26px 0 20px;">
              <div>
                <div class="tag">04 / 执行系统 · 上</div>
                <div class="h2">用「主题树」代替盲目追热点</div>
              </div>
              <div class="diagram-wrap">
                {f'<img src="{tree_uri}" style="width: 640px; height: 640px;" />' if tree_uri else ''}
              </div>
              <div style="display: flex; flex-direction: column; gap: 18px;">
                <div class="box" style="padding: 22px 28px;">
                  <div class="box-desc" style="color: #e5e5e5; font-size: 26px;">
                    <strong style="color:#fff;">Step 1 找反共识视角：</strong>从你最看不惯的行业废话 + 最想拍醒三年前自己的事切入。
                  </div>
                </div>
                <div class="box" style="padding: 22px 28px;">
                  <div class="box-desc" style="color: #e5e5e5; font-size: 26px;">
                    <strong style="color:#fff;">Step 2 钉死 3 根主干：</strong>输出同一套世界观的 100 个侧面，远胜于追 100 个热点。
                  </div>
                </div>
              </div>
            </div>
            """,
        ),
        wrap_slide(
            6,
            7,
            f"""
            <div style="flex: 1; display: flex; flex-direction: column; justify-content: space-between; padding: 26px 0 20px;">
              <div>
                <div class="tag">05 / 执行系统 · 下</div>
                <div class="h2">每天 2 小时，让认知开始复利</div>
              </div>
              <div class="diagram-wrap">
                {f'<img src="{flywheel_uri}" style="width: 600px; height: 600px;" />' if flywheel_uri else ''}
              </div>
              <div style="display: flex; flex-direction: column; gap: 18px;">
                <div class="box" style="padding: 22px 28px;">
                  <div class="box-desc" style="color: #e5e5e5; font-size: 26px;">
                    <strong style="color:#fff;">Step 3 死守 2 小时写作：</strong>前 90 分钟纯人脑思考起草，最后 30 分钟让 AI 当编辑放大杠杆。
                  </div>
                </div>
                <div class="box" style="padding: 22px 28px;">
                  <div class="box-desc" style="color: #e5e5e5; font-size: 26px;">
                    <strong style="color:#fff;">Step 4 最小数字资产：</strong>把解法打包成模板 / 手册 / 陪伴营，让文字在睡梦中替你建立信任。
                  </div>
                </div>
              </div>
            </div>
            """,
        ),
        wrap_slide(
            7,
            7,
            """
            <div style="flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 56px;">
              <div>
                <div class="accent-line"></div>
                <div class="h1" style="font-size: 56px; line-height: 1.4;">
                  别再去问 AI<br/>会不会取代你了。
                </div>
                <div class="sub" style="font-size: 38px; color: #ffffff; font-weight: 600; margin-top: 34px; line-height: 1.55;">
                  去写下你真正相信的东西，<br/>
                  去把你自己，活成一个无法被复制的系统。
                </div>
              </div>
              <div class="box" style="border-color: #3a3a3a; padding: 30px 34px;">
                <div class="box-title" style="font-size: 26px; color: #ffffff;">💬 互动提问</div>
                <div class="box-desc" style="font-size: 26px; color: #cccccc;">
                  如果今天开始搭你的一人公司，你准备先种哪 3 根「主题树」主干？评论区写下你的关键词 👇
                </div>
              </div>
            </div>
            """,
            footer_right="收藏备用 · 从今天第一段文字开始",
        ),
    ]
    return slides


def main():
    parser = argparse.ArgumentParser(description="Render 1080x1440 monochrome Xiaohongshu PNG cards.")
    parser.add_argument("--images-dir", type=Path, default=Path("./images"), help="Directory containing cover.jpg and inline diagrams.")
    parser.add_argument("--out-dir", type=Path, default=Path("./xhs-cards"), help="Output directory for slide_01..NN.png.")
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    slides = build_example_slides(args.images_dir)
    executable = detect_browser_executable()

    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if executable:
            launch_kwargs["executable_path"] = executable
        browser = p.chromium.launch(**launch_kwargs)
        page = browser.new_page(viewport={"width": 1080, "height": 1440}, device_scale_factor=1)
        for idx, html in enumerate(slides, start=1):
            page.set_content(html, wait_until="load")
            out_path = args.out_dir / f"slide_{idx:02d}.png"
            page.screenshot(path=str(out_path), full_page=False)
            print(f"Saved {out_path}")
        browser.close()


if __name__ == "__main__":
    main()
