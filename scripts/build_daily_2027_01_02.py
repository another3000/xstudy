#!/usr/bin/env python3
from __future__ import annotations
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build_account_pages import (
    AI_BADGE_HTML,
    SHELL_CSS,
    first_h1_plain,
    md_to_html_body,
    paper_class,
    tag_class,
)

ASSETS = ROOT / "docs" / "assets"

BATCH = [
    ("2027-01-02-yaojingang", "2027-01-02-yaojingang.md", "可学 · 先放出能试用的半成品，再把正式开源写成编号能力清单；招聘帖曝光最高，收藏率不如清单", ("detail-a.jpg", "detail-b.jpg")),
    ("2027-01-02-starzq", "2027-01-02-starzq.md", "可学 · 把一个新功能写成开通步骤和几种用法，比转述名人谈比特币更容易被收藏", ("detail-b.jpg", "detail-c.jpg")),
    ("2027-01-02-pengchujin", "2027-01-02-pengchujin.md", "可学 · 试用帖写出和旧工具差在哪、改了哪一处，比夸张倍数或只报一个入口更容易被收藏", ("detail-c.jpg", "detail-d.jpg")),
    ("2027-01-02-bindureddy", "2027-01-02-bindureddy.md", "可学 · 按任务列出该用哪个模型，比发布当天的欢呼更容易被收藏；欢呼能拿到极大曝光", ("detail-d.jpg", "detail-e.jpg")),
    ("2027-01-02-realmadhuguru", "2027-01-02-realmadhuguru.md", "可学 · 用反话拆穿「一堆 Agent 写完文档」的表演；医疗观察收藏率不低，但窗口只有 8 条主帖", ("detail-e.jpg", "detail-a.jpg")),
]

def pick_banner(primary: str, fallback: str) -> str:
    if (ASSETS / primary).is_file():
        return primary
    if (ASSETS / fallback).is_file():
        return fallback
    return primary

def build_page_with_banner(*, title_text: str, body_html: str, tag_label: str, banner_file: str) -> str:
    page_title = f"{title_text} · 山中学堂"
    pclass = paper_class(tag_label)
    tclass = tag_class(tag_label)
    banner_html = (
        f'<img class="detail-banner" src="../assets/{banner_file}" '
        f'alt="水墨山水案卷头图" width="820" height="200" loading="lazy" />'
    )
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{page_title}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;600;700&family=Ma+Shan+Zheng&display=swap" rel="stylesheet" />
  <style>
{SHELL_CSS}
  </style>
</head>
<body>
<div class="wrap">
  <header class="site-hd">
    <a class="back" href="../index.html">返回学堂</a>
    <span class="site-brand">山中学堂</span>
  </header>
  {AI_BADGE_HTML}
  {banner_html}
  <div class="{pclass}">
    <span class="{tclass}">{tag_label}</span>
    {body_html}
  </div>
</div>
</body>
</html>
"""

def main() -> None:
    out = ROOT / "docs" / "accounts"
    out.mkdir(parents=True, exist_ok=True)
    for slug, md_name, tag_label, (primary, fallback) in BATCH:
        md_path = ROOT / "accounts" / md_name
        md_text = md_path.read_text(encoding="utf-8")
        banner = pick_banner(primary, fallback)
        html = build_page_with_banner(
            title_text=first_h1_plain(md_text),
            body_html=md_to_html_body(md_text),
            tag_label=tag_label,
            banner_file=banner,
        )
        out_path = out / f"{slug}.html"
        out_path.write_text(html, encoding="utf-8")
        print(f"wrote {out_path.relative_to(ROOT)} ({banner})")

if __name__ == "__main__":
    main()
