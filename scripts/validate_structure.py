#!/usr/bin/env python3
"""
组件化静态源码结构校验脚本（零第三方依赖）
检查项：
1. HTML 标签闭合完整性（0 错配、0 未闭合）
2. 内联 <style> 行数检查（超过 50 行告警）
3. 语义分组锚点检查（data-region / data-module）
4. CSS 花括号配对检查（{ == }）
5. 本地相对资源存在性检查（HTML src/href 与 CSS url(...)）

用法：
  python3 validate_structure.py <项目根目录或单个HTML路径>
"""
import os
import re
import sys
from html.parser import HTMLParser

VOID_TAGS = {
    'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
    'meta', 'param', 'source', 'track', 'wbr',
    'path', 'circle', 'ellipse', 'rect', 'line', 'polygon', 'polyline', 'stop', 'use',
}


class HtmlValidator(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.errors = []
        self.regions = []
        self.modules = []
        self.subs = []
        self.refs = []
        self.in_style = False
        self.style_start = 0
        self.inline_style_blocks = []

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        if 'data-region' in attr_map:
            self.regions.append(attr_map['data-region'])
        if 'data-module' in attr_map:
            self.modules.append(attr_map['data-module'])
        if 'data-sub' in attr_map:
            self.subs.append(attr_map['data-sub'])
        for k in ('src', 'href'):
            v = attr_map.get(k)
            if v and not v.startswith(('http://', 'https://', 'data:', '#', 'mailto:', 'tel:', 'javascript:')):
                if tag in ('link', 'script', 'img', 'source', 'video', 'audio'):
                    self.refs.append((self.getpos()[0], v.split('?')[0].split('#')[0]))
        if tag == 'style':
            self.in_style = True
            self.style_start = self.getpos()[0]
        if tag not in VOID_TAGS:
            self.stack.append((tag, attr_map.get('class', ''), self.getpos()[0]))

    def handle_endtag(self, tag):
        if tag == 'style' and self.in_style:
            self.inline_style_blocks.append((self.style_start, self.getpos()[0] - self.style_start + 1))
            self.in_style = False
        if tag in VOID_TAGS:
            return
        if not self.stack:
            self.errors.append(f'L{self.getpos()[0]}: 多余闭合标签 </{tag}>')
        elif self.stack[-1][0] != tag:
            top_tag, top_cls, top_line = self.stack[-1]
            self.errors.append(
                f'L{self.getpos()[0]}: 闭合标签 </{tag}> 与 L{top_line} <{top_tag} class="{top_cls}"> 不匹配'
            )
        else:
            self.stack.pop()


def check_html(html_path):
    text = open(html_path, encoding='utf-8').read()
    v = HtmlValidator()
    v.feed(text)
    issues = list(v.errors)
    for tag, cls, line in v.stack:
        issues.append(f'L{line}: 未闭合标签 <{tag} class="{cls}">')

    warnings = []
    for start_line, line_count in v.inline_style_blocks:
        if line_count > 50:
            warnings.append(f'L{start_line}: 内联 <style> 共 {line_count} 行（规范要求 <= 50 行，请拆至独立 CSS 文件）')
    if not v.regions:
        warnings.append('未检测到 data-region 顶层分区锚点')
    if not v.modules:
        warnings.append('未检测到 data-module 业务模块锚点')

    base_dir = os.path.dirname(os.path.abspath(html_path))
    for line_no, ref in v.refs:
        if not ref:
            continue
        target = os.path.normpath(os.path.join(base_dir, ref))
        if not os.path.exists(target):
            issues.append(f'L{line_no}: 引用资源不存在 -> {ref}')

    return {
        'path': html_path,
        'regions': v.regions,
        'modules': v.modules,
        'subs': v.subs,
        'issues': issues,
        'warnings': warnings,
    }


def check_css(css_path):
    text = open(css_path, encoding='utf-8').read()
    clean = re.sub(r'/\*.*?\*/', '', text, flags=re.S)
    issues = []
    opens, closes = clean.count('{'), clean.count('}')
    if opens != closes:
        issues.append(f'花括号不配对: {{ = {opens}, }} = {closes}')

    base_dir = os.path.dirname(os.path.abspath(css_path))
    for m in re.finditer(r'url\(\s*[\'"]?([^\'")]+)[\'"]?\s*\)', clean):
        u = m.group(1).strip()
        if u.startswith(('data:', 'http://', 'https://', '#')):
            continue
        rel = u.split('?')[0].split('#')[0]
        target = os.path.normpath(os.path.join(base_dir, rel))
        if not os.path.exists(target):
            issues.append(f'CSS url() 资源不存在 -> {u}')

    return {'path': css_path, 'issues': issues}


def main():
    if len(sys.argv) < 2:
        print('用法: python3 validate_structure.py <项目目录或HTML文件>')
        sys.exit(2)

    target = os.path.abspath(sys.argv[1])
    html_files, css_files = [], []
    if os.path.isfile(target):
        html_files.append(target)
    else:
        for root, dirs, files in os.walk(target):
            dirs[:] = [d for d in dirs if d not in ('node_modules', '.git', '__MACOSX', 'vendor')]
            for fn in sorted(files):
                p = os.path.join(root, fn)
                if fn.endswith('.html'):
                    html_files.append(p)
                elif fn.endswith('.css'):
                    css_files.append(p)

    total_issues = 0
    total_warnings = 0

    print('=== HTML 结构与分组校验 ===')
    for hp in html_files:
        res = check_html(hp)
        rel = os.path.relpath(hp, target) if os.path.isdir(target) else os.path.basename(hp)
        status = 'PASS' if not res['issues'] else 'FAIL'
        print(f'[{status}] {rel} | regions={len(res["regions"])} modules={len(res["modules"])} subs={len(res["subs"])}')
        for w in res['warnings']:
            total_warnings += 1
            print(f'  [WARN] {w}')
        for e in res['issues']:
            total_issues += 1
            print(f'  [ERR ] {e}')

    if css_files:
        print('\n=== CSS 语法与资源引用校验 ===')
        for cp in css_files:
            res = check_css(cp)
            rel = os.path.relpath(cp, target)
            if res['issues']:
                print(f'[FAIL] {rel}')
                for e in res['issues']:
                    total_issues += 1
                    print(f'  [ERR ] {e}')
            else:
                print(f'[PASS] {rel}')

    print(f'\n汇总: 错误 {total_issues} 处, 告警 {total_warnings} 处')
    sys.exit(1 if total_issues else 0)


if __name__ == '__main__':
    main()
