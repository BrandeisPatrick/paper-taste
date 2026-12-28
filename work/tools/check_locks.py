"""Flags edits to locked pages and to old log lines.

python3 work/tools/check_locks.py                 locked pages against plan/locks.json, logs against the last commit
python3 work/tools/check_locks.py --since COMMIT  the same, and every commit after COMMIT
python3 work/tools/check_locks.py --lock          writes the fingerprints. Once, after Pat's yes to the goal

The part of a page above the marker line is locked. A page without the marker is locked whole."""
import hashlib, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
LOCKS = 'plan/locks.json'
DECISIONS = 'log/decisions.md'
MARK = '<!-- LOCK ENDS HERE'

def git(*a):
    return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True)

def show(rev, path):
    r = git('show', f'{rev}:{path}')
    return r.stdout if r.returncode == 0 else None

def fingerprint(text):
    return hashlib.sha256(text.split(MARK)[0].encode()).hexdigest()

def pages():
    return ['plan/GOAL.md', 'plan/DESIGN.md'] + sorted(f'checkpoints/{p.name}' for p in (ROOT / 'checkpoints').glob('[0-9]*.md'))

def only_added(old, new):
    """True if every old line is still there, in the same order, with new lines only after the old ones around them."""
    it = iter(new.splitlines())
    return all(line in it for line in old.splitlines())

def problems(read, old_read, log_files):
    out = []
    locks = json.loads(read(LOCKS) or '{}')
    for page, want in locks.items():
        text = read(page)
        if text is None:
            out.append(f'{page}: locked page is gone')
        elif fingerprint(text) != want:
            out.append(f'{page}: locked part was changed')
    if old_read is None:
        return out
    old_locks = json.loads(old_read(LOCKS) or '{}')
    touched = [p for p in old_locks if locks.get(p) != old_locks[p]]
    if touched and (read(DECISIONS) or '') == (old_read(DECISIONS) or ''):
        out.append(f'{LOCKS}: fingerprints changed without a new line in {DECISIONS}: {", ".join(touched)}')
    for f in log_files:
        old, new = old_read(f), read(f)
        if old is not None and (new is None or not only_added(old, new)):
            out.append(f'{f}: an old line was changed or removed')
    return out

def disk(path):
    p = ROOT / path
    return p.read_text() if p.exists() else None

def logs_at(rev):
    return [f for f in git('ls-tree', '-r', '--name-only', rev, 'log/').stdout.split('\n') if f]

def main(args):
    if '--lock' in args:
        if json.loads(disk(LOCKS) or '{}'):
            sys.exit(f'{LOCKS} already holds fingerprints. A new goal needs Pat, a line in {DECISIONS} and a new version.')
        if '(empty)' in disk('plan/GOAL.md'):
            sys.exit("plan/GOAL.md still has empty fields for Pat's words, the question or the date.")
        (ROOT / LOCKS).write_text(json.dumps({p: fingerprint(disk(p)) for p in pages()}, indent=1) + '\n')
        print('locked', len(pages()), 'pages')
        return
    found = problems(disk, lambda f: show('HEAD', f), logs_at('HEAD'))
    if '--since' in args:
        start = args[args.index('--since') + 1]
        if git('cat-file', '-e', f'{start}^{{commit}}').returncode == 0:
            for c in git('rev-list', '--reverse', '--first-parent', f'{start}..HEAD').stdout.split():
                if git('rev-parse', '-q', '--verify', f'{c}^').returncode == 0:
                    found += [f'{c[:7]} {x}' for x in problems(lambda f: show(c, f), lambda f: show(f'{c}^', f), logs_at(f'{c}^'))]
        else:
            print('start commit not known, checked only the state now')
    n = len(json.loads(disk(LOCKS) or '{}'))
    for x in dict.fromkeys(found):
        print('DRIFT', x)
    print(f'{n} locked pages' if n else 'nothing is locked yet', '-', 'problems found' if found else 'all fine')
    sys.exit(1 if found else 0)

if __name__ == '__main__':
    main(sys.argv[1:])
