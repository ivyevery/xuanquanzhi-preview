#!/usr/bin/env python3
"""
单文件内联打包脚本
用法：python3 build_single_file.py index.html index.single.html
规则（按 00-交接总览.md §7.2）：
1. 收集源码中显式引用的 assets/ 资源，并补充 assets/icons/ 全量图标（供 A() 动态回查）。
2. 将引号包裹的资产引用替换为 data URI。
3. 在 </head> 前注入 window.INLINE_ASSETS。
"""
import os, re, base64, mimetypes, sys, json

EXTS = ('.png', '.jpg', '.jpeg', '.webp', '.mp3', '.wav', '.ogg', '.svg', '.ico')


def encode_asset(full_path, ref):
    mime, _ = mimetypes.guess_type(full_path)
    if mime is None:
        mime = 'application/octet-stream'
    with open(full_path, 'rb') as f:
        data = base64.b64encode(f.read()).decode('ascii')
    return f'data:{mime};base64,{data}'


def build(input_path, output_path):
    base = os.path.dirname(os.path.abspath(input_path))
    with open(input_path, 'r', encoding='utf-8') as f:
        html = f.read()

    ext_pattern = '|'.join(re.escape(e) for e in EXTS)

    # 收集显式引用的资源
    referenced = set()
    for m in re.finditer(r'url\(["\']?(assets/[^\s\)"\']+?(' + ext_pattern + r'))', html, re.IGNORECASE):
        referenced.add(m.group(1))
    for m in re.finditer(r'["\'](assets/[^\s"\']+?(' + ext_pattern + r'))["\']', html, re.IGNORECASE):
        referenced.add(m.group(1))

    # 补充 assets/icons/ 全部图标，供 A() 动态拼接路径时回查
    icons_dir = os.path.join(base, 'assets', 'icons')
    if os.path.isdir(icons_dir):
        for fname in os.listdir(icons_dir):
            if fname.lower().endswith(EXTS):
                referenced.add('assets/icons/' + fname)

    inline = {}
    for ref in referenced:
        full = os.path.join(base, ref)
        if os.path.exists(full):
            inline[ref] = encode_asset(full, ref)

    # 1) CSS url('assets/...') / url("assets/...") / url(assets/...)
    def url_repl(m):
        ref = m.group(2)
        return m.group(1) + inline.get(ref, ref) + ')'
    html = re.sub(
        r'(url\(["\']?)(assets/[^\s\)"\']+?(' + ext_pattern + r'))\)?',
        url_repl, html, flags=re.IGNORECASE)

    # 2) 引号包裹的 assets/... 引用（HTML src/href、JS 字符串等）。
    #    跳过 A('path') 中的字符串，避免与 INLINE_ASSETS 重复内联。
    def quote_repl(m):
        quote = m.group(1)
        ref = m.group(2)
        return quote + inline.get(ref, ref) + quote
    html = re.sub(
        r'(?<!A\()(["\'])(assets/[^\s"\']+?(' + ext_pattern + r'))\1',
        quote_repl, html, flags=re.IGNORECASE)

    # 注入 INLINE_ASSETS
    assets_js = '<script>window.INLINE_ASSETS=' + json.dumps(inline, ensure_ascii=False) + '</script>'
    if '</head>' in html:
        html = html.replace('</head>', assets_js + '\n</head>', 1)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)

    total_assets = len(inline)
    size_kb = os.path.getsize(output_path) / 1024
    print(f'[OK] {os.path.basename(output_path)}')
    print(f'     assets inlined: {total_assets}')
    print(f'     output size: {size_kb:.1f} KB')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Usage: python3 build_single_file.py <input.html> <output.html>')
        sys.exit(1)
    build(sys.argv[1], sys.argv[2])
