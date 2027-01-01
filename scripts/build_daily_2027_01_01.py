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
    ("2027-01-01-fankaishuoai", "2027-01-01-fankaishuoai.md", "可学 · 把两个模型的分工、审核顺序和放行标准写清楚，比骂人或比订阅体验更容易被收藏", ("detail-a.jpg", "detail-b.jpg")),
    ("2027-01-01-bozhou_ai", "2027-01-01-bozhou_ai.md", "可学 · 交出能照着选、照着配的清单和踩坑规矩，比只报模型好用更容易被收藏；访问绕行攻略不学", ("detail-b.jpg", "detail-c.jpg")),
    ("2027-01-01-GeekCatX", "2027-01-01-GeekCatX.md", "慎学 · 奇观视频和「色粉」说法能拿到曝光或收藏，真正适合迁移的是带数量的插件清单和分步工作流", ("detail-c.jpg", "detail-d.jpg")),
    ("2027-01-01-sairahul1", "2027-01-01-sairahul1.md", "可学 · 同一份长文，旁边那条写出完整步骤和可复制提示词的引用，收藏率高于只丢文章链接的原帖", ("detail-d.jpg", "detail-e.jpg")),
    ("2027-01-01-polynoamial", "2027-01-01-polynoamial.md", "可学 · 用自己做过的长期课题，对照模型这次做成了什么、没被要求做什么，比一句推荐更容易被收藏", ("detail-e.jpg", "detail-a.jpg")),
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
