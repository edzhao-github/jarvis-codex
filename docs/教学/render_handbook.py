#!/usr/bin/env python3
"""将同目录教材生成无外部资源依赖的 HTML。依赖：pip install Markdown。"""
from pathlib import Path
import markdown

root = Path(__file__).resolve().parent
source = root / '喵维斯技术构成与分阶段教学方案.md'
md = markdown.Markdown(extensions=['tables', 'fenced_code', 'toc'], extension_configs={'toc': {'toc_depth': '2-3'}})
body = md.convert(source.read_text(encoding='utf-8'))
css = '''
:root{color-scheme:light;--ink:#203040;--blue:#126b83;--line:#dce4e8}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:28px}
body{margin:0;background:#f1f5f6;color:var(--ink);font:16px/1.85 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif}
aside{position:fixed;inset:0 auto 0 0;width:280px;overflow:auto;padding:32px 22px;background:#102b39;color:#c9dde6;font-size:13px}
aside strong{font-size:24px;color:#fff}aside p{margin:5px 0 24px}aside a{color:inherit;text-decoration:none}aside a:hover{color:#67d8ed}aside ul{list-style:none;padding:0}aside li{margin:10px 0}aside ul ul{padding-left:14px;font-size:12px;color:#a7bdc8}
main{max-width:1160px;margin:0 35px 0 315px;padding:55px 55px 85px;background:white;min-height:100vh}
.eyebrow{font-size:12px;letter-spacing:2px;color:var(--blue);font-weight:700}.actions{display:flex;gap:16px;flex-wrap:wrap;font-size:13px;margin-bottom:28px}a{color:var(--blue);text-underline-offset:4px}h1{font-size:36px;line-height:1.35;margin:16px 0 28px;letter-spacing:-1px}h2{font-size:26px;border-top:2px solid var(--line);padding-top:30px;margin:58px 0 20px}h3{font-size:20px;margin:32px 0 12px}p{margin:14px 0}li{margin:6px 0}strong{color:#153c50}table{width:100%;border-collapse:collapse;font-size:14px;margin:24px 0;display:block;overflow-x:auto}th{background:#eaf2f5;text-align:left}th,td{padding:12px 14px;border:1px solid var(--line);min-width:100px;vertical-align:top}tr:nth-child(even){background:#f8fafb}pre{background:#102b39;color:#e0f1f5;padding:22px;border-radius:10px;overflow:auto;font-size:13px;line-height:1.75}code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;overflow-wrap:anywhere}p code,li code,td code{background:#edf2f5;border-radius:4px;padding:2px 5px;font-size:.88em}blockquote{border-left:4px solid var(--blue);padding:8px 20px;background:#f1f7f9;margin:24px 0}footer{border-top:1px solid var(--line);margin-top:60px;padding-top:20px;color:#687d87;font-size:13px}
@media(max-width:1050px){aside{width:225px}main{margin-left:245px;margin-right:20px;padding:35px 30px}h1{font-size:30px}}
@media(max-width:760px){aside{position:relative;width:auto;max-height:280px}main{margin:0;padding:28px 20px}h1{font-size:28px}h2{font-size:23px}table{font-size:13px}}
@media print{@page{size:A4;margin:18mm}body{background:white;font-size:10pt;line-height:1.65}aside,.actions,.eyebrow{display:none}main{margin:0;padding:0;max-width:none}h1{font-size:25pt}h2{font-size:18pt;break-before:page;margin-top:0}h3{font-size:13pt;break-after:avoid}table{display:table;font-size:9pt}th,td{min-width:0;padding:6px}tr,pre{break-inside:avoid}pre{white-space:pre-wrap;color:#203040;background:#f3f5f6;font-size:8pt}a{color:inherit}footer{font-size:9pt}}
'''
html=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>喵维斯 · 技术构成与分阶段教学方案</title><style>{css}</style></head><body><aside><strong>喵维斯 · 实践课</strong><p>技术架构 / 12 节课程 / 实验验收</p><nav aria-label="教材目录">{md.toc}</nav></aside><main><div class="eyebrow">MEOWVIS · BUILD YOUR OWN ASSISTANT</div><div class="actions"><a href="喵维斯技术构成与分阶段教学方案.md">Markdown 原稿</a><a href="create_demo_workspace.py">教学资料初始化脚本</a><span>可使用浏览器“打印”导出 PDF</span></div>{body}<footer>教学基线：8ba2ffe · 先理解一个模块，再实现、运行和验证。<br>配套资料为合成示例；树莓派部分为待实施方案。</footer></main></body></html>'''
output=source.with_suffix('.html')
output.write_text(html,encoding='utf-8')
print(output)
