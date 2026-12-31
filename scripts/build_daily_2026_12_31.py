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
    ("2026-12-31-jinchenma_ai", "2026-12-31-jinchenma_ai.md", "可学 · 交出可复用的分发工具和教程，比单纯后悔买了什么设备更容易被收藏", ("detail-b.jpg", "detail-c.jpg")),
    ("2026-12-31-kasong2048", "2026-12-31-kasong2048.md", "可学 · 争论能拿到曝光，把可观测性拆成日志、追踪和指标更容易被收藏", ("detail-c.jpg", "detail-d.jpg")),
    ("2026-12-31-weijunext", "2026-12-31-weijunext.md", "可学 · 点名已经跑通的收款、合同和免税，比日常模型比较更容易被收藏", ("detail-d.jpg", "detail-e.jpg")),
    ("2026-12-31-goodside", "2026-12-31-goodside.md", "可学 · 写明体积和实现条件的演示，比吐槽式玩笑更容易被收藏", ("detail-e.jpg", "detail-a.jpg")),
    ("2026-12-31-poteto", "2026-12-31-poteto.md", "可学 · 一句赞叹能拿到曝光，写成可调用技能的决策原则更容易被收藏", ("detail-a.jpg", "detail-b.jpg")),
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
