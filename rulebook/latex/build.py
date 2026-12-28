#!/usr/bin/env python3
"""Turn ../Rulebook.md into LaTeX chapters and PDFs.

    python3 build.py          both PDFs
    python3 build.py --tex    only the .tex chapters

Edit the text in Rulebook.md and the look in codex.sty.
The files in chapters/ are rewritten every time, so do not edit them by hand.
"""
import re, subprocess, sys, shutil
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT, WORK = HERE / 'chapters', HERE / 'build'
COMPONENT = {'Somatic', 'Verbal', 'Material'}


def tex(s):
    s = s.replace('\\|', '|').replace('\\', r'\textbackslash ')
    s = re.sub(r'([#$%&_{}])', r'\\\1', s).replace('~', r'\textasciitilde{}').replace('^', r'\textasciicircum{}')
    s = re.sub(r'(^|[\s(\[])"', r'\1“', s).replace('"', '”')
    s = re.sub(r"(^|[\s(\[:])'", r'\1‘', s).replace("'", '’')
    s = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', s)
    return re.sub(r'\*(.+?)\*', r'\\emph{\1}', s)


def cells(line):
    return [c.strip() for c in re.split(r'(?<!\\)\|', line.strip())[1:-1]]


def table(lines):
    rows = [cells(l) for l in lines]
    head, body = rows[0], rows[2:]
    plain = [[re.sub(r'\*', '', c) for c in r] for r in [head] + body]
    n, width = len(head), []
    for c in range(n):
        word = max(len(w) for r in plain for w in (r[c].split() or ['']))
        mean = sum(len(r[c]) for r in plain) / len(plain)
        width.append((max(word, 3) + 2, mean))
    # every column gets room for its longest word; the rest is shared by text length
    need, line = sum(w for w, _ in width), 100
    spare = max(0, line - need)
    share = sum(m for _, m in width) or 1
    size = [w + spare * m / share for w, m in width]
    spec = ''.join('L{%.3f}' % (s / sum(size)) for s in size)
    out = [r'\begin{rulestable}{%s}{%s}' % (spec, ' & '.join(r'\textbf{%s}' % tex(h) if h else '' for h in head))]
    out += [' & '.join(map(tex, r)) + r' \\' for r in body]
    return out + [r'\end{rulestable}']


def blocks(lines):
    """Convert ordinary Markdown lines (no chapters) to LaTeX."""
    out, i, lists = [], 0, []

    def close(depth=0):
        while len(lists) > depth:
            out.append(r'\end{%s}' % lists.pop())

    while i < len(lines):
        l = lines[i]
        if l.startswith('|'):
            close(); j = i
            while j < len(lines) and lines[j].startswith('|'): j += 1
            out += table(lines[i:j]); i = j; continue
        if l.startswith('>'):
            close(); j = i
            while j < len(lines) and lines[j].startswith('>'): j += 1
            q = [re.sub(r'^> ?', '', x) for x in lines[i:j]]; i = j
            m = re.match(r'\[!(\w+)\]\s*(.*)', q[0])
            if m:
                if m[1] == 'info':
                    out += [r'\begin{rulenote}{%s}' % tex(m[2]), *blocks(q[1:]), r'\end{rulenote}']; continue
                kind = m[1] if m[1] in ('todo', 'question', 'warning') else 'question'
                out += [r'\begin{draftnote}{%s}{%s}' % (kind, tex(m[2])), *blocks(q[1:]), r'\end{draftnote}']
            else:
                out += [r'\begin{example}', *blocks(q), r'\end{example}']
            continue
        h = re.match(r'(#{2,4}) (.*)', l)
        b = re.match(r'(\s*)(-|\d+\.) (.*)', l)
        if h:
            close(); out.append(r'\%s{%s}' % ({2: 'section', 3: 'subsection', 4: 'subsubsection'}[len(h[1])], tex(h[2])))
        elif b:
            depth = len(b[1]) // 2 + 1
            close(depth)
            if len(lists) < depth:
                lists.append('itemize' if b[2] == '-' else 'enumerate'); out.append(r'\begin{%s}' % lists[-1])
            out.append(r'\item ' + tex(b[3]))
        elif l.strip() == '---':
            close()
        elif l.strip():
            close(); out += [tex(l), '']
        else:
            out.append('')
        i += 1
    close()
    return out


def spells(lines):
    text = '\n'.join(lines)
    start = text.index('\n## ')
    out = blocks(text[:start].split('\n'))
    for n, school in enumerate(re.split(r'(?m)^## ', text[start:])[1:]):
        name, rest = school.split('\n', 1)
        parts = re.split(r'(?m)^### ', rest)
        out += [(r'\clearpage' if n else '') + r'\section{%s}' % tex(name), *blocks(parts[0].split('\n')), r'\begin{multicols}{2}']
        for level in parts[1:]:
            title, body = level.split('\n', 1)
            out.append(r'\spelllevel{%s}' % tex(title.split(', ')[-1].capitalize()))
            for s in re.split(r'(?m)^#### ', body)[1:]:
                out += spell(s)
        out.append(r'\end{multicols}')
    return out


def spell(s):
    lines = [l for l in s.split('\n') if l.strip() and l.strip() != '---']
    info = dict(re.findall(r'\*\*(\w+):\*\* (.*?)(?= · \*\*|$)', lines[1]))
    comps = [cells(l) for l in lines if l.startswith('|') and cells(l)[0] in COMPONENT]
    comp = ' \\textbullet\\ '.join(r'\textbf{%s} %s, %s' % (a, tex(t), tex(n)) for a, t, n in comps)
    out = [r'\spell{%s}{%s}{%s}{%s}{%s}{%s}' % (tex(lines[0]), *(tex(info.get(k, '')) for k in ('Cost', 'Range', 'Duration', 'Damage')), comp)]
    for l in lines[2:]:
        if l.startswith('|'): continue
        if l.startswith('**Upcast:**'): out.append(r'\upcast{%s}' % tex(l[11:].strip()))
        else: out += [tex(l), '']
    return out


def convert():
    text = (HERE.parent / 'Rulebook.md').read_text(encoding='utf-8')
    text = re.sub(r'\A---\n.*?\n---\n', '', text, flags=re.S)
    top, *parts = re.split(r'(?m)^# ', text)
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob('*.tex'): old.unlink()
    title, front = parts[0].split('\n', 1)
    front = front.split('\n## Contents')[0]
    tag, front = front.split('\n## ', 1)
    (OUT / '00-title.tex').write_text('\n'.join([
        r'\begin{titlingpage}\centering\vspace*{\stretch{1}}',
        r'{\HUGE\hstyle\centering %s\par}\vspace{8mm}' % tex(title.split(': ')[0]),
        r'{\Large %s\par}\vspace{8mm}' % tex(title.split(': ')[-1]), tex(tag.strip().strip('*')),
        r'\vspace*{\stretch{2}}\end{titlingpage}',
        r'\ifdefined\printversion\else', r'\chapter*{How to Read This Draft}',
        *blocks(front.split('\n')[1:]), r'\fi']), encoding='utf-8')
    names = []
    for p in parts[1:]:
        head, body = p.split('\n', 1)
        lines, m = body.split('\n'), re.match(r'Part (\w+): (.*)', head)
        if m:
            out = [r'\part{%s}' % tex(m[2]), *blocks(lines)]
        elif head.startswith('Appendix'):
            letter, name = re.match(r'Appendix (\w): (.*)', head).groups()
            out = ([r'\appendix'] if letter == 'A' else []) + [r'\chapter{%s}' % tex(name)]
            out += spells(lines) if 'Spells' in name else blocks(lines)
        else:
            out = [r'\chapter{%s}' % tex(re.sub(r'^\d+\. ', '', head)), *blocks(lines)]
        slug = '%02d-%s' % (len(names) + 1, re.sub(r'\W+', '-', head.lower()).strip('-'))
        (OUT / (slug + '.tex')).write_text('\n'.join(out) + '\n', encoding='utf-8')
        names.append(slug)
    (OUT / 'all.tex').write_text('\n'.join(r'\input{chapters/%s}' % n for n in names) + '\n')
    print(len(names), 'chapter files written')


def pdf(job, first, target):
    WORK.mkdir(exist_ok=True)
    cmd = ['xelatex', '-interaction=nonstopmode', '-output-directory=build', '-jobname=' + job, first + r'\input{codex.tex}']
    for n in range(3):
        subprocess.run(cmd, cwd=HERE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
        if n == 0 and (WORK / (job + '.idx')).exists():
            subprocess.run(['makeindex', job + '.idx'], cwd=WORK, capture_output=True)
    log = (WORK / (job + '.log')).read_text(errors='replace')
    errors = re.findall(r'(?m)^! .*', log)
    pages = re.search(r'\((\d+) pages', log)
    print(target + ':', pages[1] if pages else 'no', 'pages,', len(errors), 'errors,', log.count('Missing character'), 'missing characters')
    for e in errors[:5]: print('   ', e)
    if pages: shutil.copy(WORK / (job + '.pdf'), HERE / target)


if __name__ == '__main__':
    convert()
    if '--tex' not in sys.argv:
        with ThreadPoolExecutor() as pool:
            for r in [pool.submit(pdf, 'draft', '', 'Codex draft.pdf'), pool.submit(pdf, 'print', r'\def\printversion{}', 'Codex print.pdf')]: r.result()
