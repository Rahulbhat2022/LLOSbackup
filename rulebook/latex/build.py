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


def wide(lines):
    """Does this table need the full page width, or does one column do?"""
    rows = [cells(l) for i, l in enumerate(lines) if i != 1]
    longest = [max(max(map(len, re.sub(r'\*', '', r[c]).split()), default=0) for r in rows) for c in range(len(rows[0]))]
    text = sum(len(c) for r in rows for c in r) / len(rows)
    return sum(longest) + 2 * len(longest) > 46 or text > 85


def table(lines, inner=False):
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
    env = 'rulestable' if wide(lines) and not inner else 'smalltable'
    out = [r'\begin{%s}{%s}{%s}' % (env, spec, ' & '.join(r'\textbf{%s}' % tex(h) if h else '' for h in head))]
    out += [' & '.join(map(tex, r)) + r' \\' for r in body]
    return out + [r'\end{%s}' % env]


def dropcap(l, n):
    m = re.match(r'([A-Z])([a-z]*)(.*)', l)
    return r'\dropcap[%d]{%s}{%s}%s' % (n, m[1], m[2], tex(m[3])) if m else tex(l)


def columns(lines):
    """A chapter body in two columns; wide tables step out to full width."""
    first = next((i for i, l in enumerate(lines) if l.strip()), None)
    cap = first is not None and re.match('[A-Z]', lines[first]) and len(lines[first]) > 170
    out = blocks(lines[:first] if cap else lines)
    if cap: out += [dropcap(lines[first], 3), ''] + blocks(lines[first + 1:])
    chunks, now, i = [], [], 0
    while i < len(out):
        if out[i].startswith(r'\begin{rulestable}'):
            j = out.index(r'\end{rulestable}', i)
            # a heading and a line or two just above the table go with it
            k = next((k for k in range(len(now) - 1, -1, -1) if re.match(r'\\(sub)*section', now[k])), None)
            lead = []
            if k is not None and len(''.join(now[k:])) < 420 and not any(r'\begin' in x for x in now[k:]):
                above = [n for n in range(k) if now[n].strip()]
                while above and re.match(r'\\(sub)*section', now[above[-1]]): k = above.pop()
                now, lead = now[:k], now[k:]
            chunks += [(True, now), (False, [r'\needspace{9\baselineskip}'] + lead + out[i:j + 1])]; now = []; i = j + 1
        else:
            now.append(out[i]); i += 1
    chunks.append((True, now))
    res = []
    for cols, c in chunks:
        if not ''.join(c).strip(): continue
        if len(''.join(c)) < 350 and not any(re.match(r'\\(begin|(sub)*section|dropcap)', x) for x in c): cols = False
        res += [r'\begin{multicols}{2}', *c, r'\end{multicols}'] if cols else c
    return res


def opening(lines):
    """The text after a part title: a story if there is one, plus any notes."""
    story = [l for l in lines if l.strip() and l.strip() != '---' and not l.startswith('>')]
    notes = blocks([l if l.startswith('>') else '' for l in lines])
    if not story: return notes
    return [r'\begin{opening}', dropcap(story[0], 3), '', *sum(([tex(l), ''] for l in story[1:]), []), r'\end{opening}', *notes]


def blocks(lines, inner=False):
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
            out += table(lines[i:j], inner); i = j; continue
        if l.startswith('>'):
            close(); j = i
            while j < len(lines) and lines[j].startswith('>'): j += 1
            q = [re.sub(r'^> ?', '', x) for x in lines[i:j]]; i = j
            m = re.match(r'\[!(\w+)\]\s*(.*)', q[0])
            if m:
                if m[1] == 'info':
                    out += [r'\begin{rulenote}{%s}' % tex(m[2]), *blocks(q[1:], True), r'\end{rulenote}']; continue
                if m[1] == 'scene':
                    out += [r'\begin{scene}', *blocks(q[1:], True), r'\end{scene}']; continue
                if m[1] == 'sidebar':
                    out += [r'\begin{sidenote}{%s}' % tex(m[2]), *blocks(q[1:], True), r'\end{sidenote}']; continue
                kind = m[1] if m[1] in ('todo', 'question', 'warning') else 'question'
                out += [r'\begin{draftnote}{%s}{%s}' % (kind, tex(m[2])), *blocks(q[1:], True), r'\end{draftnote}']
            else:
                out += [r'\begin{example}', *blocks(q, True), r'\end{example}']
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
    out = [r'\spell{%s}{%s}{%s}{%s}{%s}{%s}' % (tex(lines[0]), *(tex(info.get(k, '').replace(' pts', '').replace(' pt', '')) for k in ('Cost', 'Range', 'Duration', 'Damage')), comp)]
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
        r'\begin{titlingpage}\centering\vspace*{\stretch{1.1}}',
        r'{\fontsize{60}{66}\titlefont\color{ember}\selectfont %s\par}\flourish\vspace{5mm}' % tex(title.split(': ')[0]),
        r'{\LARGE\headingfont\scshape %s\par}\vspace{8mm}' % tex(title.split(': ')[-1]), r'\parbox{95mm}{\centering\large\itshape %s}' % tex(tag.strip().strip('*')),
        r'\vspace*{\stretch{1}}\end{titlingpage}',
        r'\ifdefined\printversion\else', r'\chapter*{How to Read This Draft}',
        *blocks(front.split('\n')[1:]), r'\fi']), encoding='utf-8')
    names = []
    for p in parts[1:]:
        head, body = p.split('\n', 1)
        lines, m = body.split('\n'), re.match(r'Part (\w+): (.*)', head)
        if m:
            out = [r'\part{%s}' % tex(m[2]), *opening(lines)]
            light = r'\sourcelight' if m[2] == 'Magic' else r'\sunlight'
            out.insert(0, light)
        elif head.startswith('Appendix'):
            letter, name = re.match(r'Appendix (\w): (.*)', head).groups()
            out = ([r'\appendix'] if letter == 'A' else []) + [r'\sourcelight' if 'Spells' in name else r'\sunlight'] + [r'\chapter{%s}\color{ink}' % tex(name)]
            out += spells(lines) if 'Spells' in name else columns(lines)
        else:
            out = [r'\chapter{%s}\color{ink}' % tex(re.sub(r'^\d+\. ', '', head)), *columns(lines)]
        slug = '%02d-%s' % (len(names) + 1, re.sub(r'\W+', '-', head.lower()).strip('-'))
        (OUT / (slug + '.tex')).write_text('\n'.join(out) + '\n', encoding='utf-8')
        names.append(slug)
    (OUT / 'all.tex').write_text('\n'.join(r'\input{chapters/%s}' % n for n in names) + '\n')
    print(len(names), 'chapter files written')


def pdf(job, first, target):
    WORK.mkdir(exist_ok=True)
    cmd = ['xelatex', '-interaction=nonstopmode', '-output-directory=build', '-jobname=' + job, first + r'\input{codex.tex}']
    # repeat until page numbers and references settle
    refs = lambda: [f.read_bytes() for f in map((WORK / job).with_suffix, ('.aux', '.toc', '.ind')) if f.exists()]
    for n in range(4):
        before = refs()
        subprocess.run(cmd, cwd=HERE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
        if n == 0 and (WORK / (job + '.idx')).exists():
            subprocess.run(['makeindex', job + '.idx'], cwd=WORK, capture_output=True)
        if refs() == before: break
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
            for r in [pool.submit(pdf, 'draft', '', 'The Source draft.pdf'), pool.submit(pdf, 'print', r'\def\printversion{}', 'The Source print.pdf')]: r.result()
