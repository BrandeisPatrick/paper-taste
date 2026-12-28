"""Turns plan/ and checkpoints/ into the page Pat reads. First the path of ten checkpoints, then the eight headings,
then the goal and every checkpoint word for word, then all details."""
import re, sys, markdown, html, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
md = re.sub(r'<!--.*?-->', '', (root / 'plan/DESIGN.md').read_text(), flags=re.S)
sections = re.split(r'(?m)^## ', md)
sec = {s.split('\n', 1)[0].strip(): s.split('\n', 1)[1].strip() for s in sections[1:]}
one = re.findall(r'(?m)^\*\*(\d)\. (.+?)\*\* (.+)$', sec['One page'])
assert len(one) == 8, len(one)
gap = lambda t: re.sub(r'(?m)^((?!\s*(?:[-*]|\d+\.) ).+)\n(?=(?:- |1\. ))', r'\1\n\n', t)  # lists need an empty line before them
rel = lambda t: re.sub(r'\[([^\]]+)\]\((?!http)[^)]+\)', r'\1', t)  # links to repository files lead nowhere on the page
conv = lambda t: markdown.markdown(gap(rel(t)), extensions=['tables', 'sane_lists'])
inline = lambda t: re.sub(r'^<p>|</p>$', '', conv(t))
rows = ''.join(f'<div class="r{" call" if n=="8" else ""}"><h3>{html.escape(h.rstrip("."))}</h3><p>{inline(b)}</p></div>' for n, h, b in one)
path = (root / 'work/page/path.txt').read_text().strip().split('\n')
stops = ['', '']
for l in path:
    n, q, mark_, kind = [x.strip() for x in l.split('|')]
    gate = {'5': 'Gate 1', '9': 'Gate 2'}.get(n, '')
    stops[int(n) > 5] += f'<li class="{kind}"><b>{n}</b>{f"<i>{gate}</i>" if gate else ""}<strong>{q}</strong><em>{mark_}</em></li>'
table = lambda h: h.replace('<table>', '<div class="scroll"><table class="stack">').replace('</table>', '</table></div>')
locked = lambda f: f.read_text().split('<!-- LOCK ENDS HERE')[0]
fold = ''
g = locked(root / 'plan/GOAL.md').split('\n', 1)[1]
fold += f'<details><summary>The goal</summary><div class="t">{table(conv(re.sub(r"(?m)^## ", "### ", g)))}</div></details>'
for f in sorted((root / 'checkpoints').glob('[0-9]*.md')):
    head, rest = locked(f).split('\n', 1)
    n, title = re.match(r'# Checkpoint (\d+)\. (.+)', head).groups()
    rest = re.sub(r'(?m)^Proposed on .+\n', '', rest)
    fold += f'<details><summary><b>{n}</b> {html.escape(title)}</summary><div class="t">{table(conv(rest))}</div></details>'
skip = {'One page'}
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:40]
body, nav = '', ''
for k, v in sec.items():
    if k in skip: continue
    h = conv(v)
    h = table(h)
    body += f'<section id="{slug(k)}"><h2>{inline(k)}</h2><div class="t">{h}</div></section>'
    nav += f'<a href="#{slug(k)}">{html.escape(k.split(":")[0].split(",")[0])}</a>'
J = [('Prompted',1,0,0),('Prompted with examples',1,0,1),('Checklist',1,0,0),('Trained on the crowd',0,1,0),('Trained on Pat',0,0,1),('The mix (ours)',1,0,1)]
mark = lambda x: f'<span role="cell"><i class="{"on" if x else ""}" role="img" aria-label="{"yes" if x else "no"}"></i></span>'
judges = ''.join(f'<div role="row" class="{"ours" if "ours" in n else ""}"><b role="cell">{n}</b>{mark(w)}{mark(c)}{mark(p)}</div>' for n,w,c,p in J)
tpl = (root / 'work/page/template.html').read_text()
out = tpl.replace('{{JUDGES}}', judges).replace('{{PART1}}', stops[0]).replace('{{PART2}}', stops[1]).replace('{{FOLD}}', fold).replace('{{ROWS}}', rows).replace('{{BODY}}', body).replace('{{NAV}}', nav)
(root / 'work/page/index.html').write_text(out)
print(len(out), 'bytes')
