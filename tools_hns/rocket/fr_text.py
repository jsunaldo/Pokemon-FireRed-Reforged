"""Helpers for FireRed text: wrap(plain) -> .string lines (36-col box: lines <= 35 chars, 2 lines then \\l, \\p between paragraphs)."""
import re, textwrap
W = 35
def vis(s): return len(re.sub(r'\{[A-Z_0-9]+\}', 'XXXXXXXX', s).replace('\\n','').replace('\\l','').replace('\\p',''))
def wrap(text):
    paras = [p.strip() for p in text.strip().split('\n\n')]
    out = []
    for pi, p in enumerate(paras):
        words = p.replace('\n', ' ').split(' ')
        lines, cur = [], ''
        for w in words:
            t = (cur + ' ' + w).strip()
            if vis(t) <= W: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
        for li, l in enumerate(lines):
            last_in_para = li == len(lines) - 1
            if last_in_para: suffix = '\\p' if pi < len(paras) - 1 else '$'
            else: suffix = '\\n' if li % 2 == 0 else '\\l'
            out.append('\t.string "%s%s"' % (l, suffix))
    return '\n'.join(out)
def label(name, text): return '%s:\n%s\n' % (name, wrap(text))
def check(path):
    bad = 0
    for i, l in enumerate(open(path), 1):
        m = re.match(r'\s*\.string "(.*)"$', l.rstrip('\n'))
        if m and vis(m.group(1).rstrip('$')) > 36:
            print('%s:%d too long (%d): %s' % (path, i, vis(m.group(1)), m.group(1))); bad += 1
    return bad
if __name__ == '__main__':
    import sys
    print(sum(check(p) for p in sys.argv[1:]), 'long lines')
