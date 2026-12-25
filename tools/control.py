"""Failing control for leanquotes.py check.

Usage: python3 -I control.py [DIR]      (DIR defaults to ../article; RH_SRC and RE_SRC as for leanquotes.py)

Copies DIR to a temporary directory, plants one fault of each kind for each Lean source and one
undefined citation key, runs `leanquotes.py check` on the copy and compares the failures it reports
with the planted ones. Exit 0 only if the check reports exactly the planted failures, by name.

Planted faults (each on the first suitable occurrence in the sections):
  November tree:     an altered quotation (QUOTE-DRIFT), a wrong line number (LOC),
                     a misspelled declaration name (NAME)
  readable edition:  an altered quotation (RQUOTE-DRIFT), a wrong line number (RLOC),
                     a misspelled declaration name (RNAME)
  abc-lean:          the same three (AQUOTE-DRIFT, ALOC, ANAME), and a wrong expected commit
                     (ABC-COMMIT, through LQ_EXPECT_ABC)
  grh-lean:          the same three (GQUOTE-DRIFT, GLOC, GNAME), and a wrong expected commit
                     (GRH-COMMIT, through LQ_EXPECT_GRH)
  bibliography:      an undefined key (CITE)
The article itself must check clean first.
"""
import os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import leanquotes as lq  # noqa: E402  (our own module, next to this script)

ROOT_DEFAULT = os.path.normpath(os.path.join(HERE, '../article'))
CHECK = [sys.executable, '-I', os.path.join(HERE, 'leanquotes.py'), 'check']


def run(root, extra_env=None):
    env = os.environ.copy()
    env.update(extra_env or {})
    p = subprocess.run(CHECK + [root], capture_output=True, text=True, env=env)
    fails = sorted(l[5:] for l in p.stdout.splitlines() if l.startswith('FAIL '))
    return p.returncode, fails, p.stdout


def first(pattern, files):
    rx = re.compile(pattern)
    for f in files:
        m = rx.search(open(f, encoding='utf-8').read())
        if m:
            return f, m
    raise SystemExit(f'control: no occurrence of {pattern!r} to plant a fault on')


def replace_everywhere(files, old, new):
    n = 0
    for f in files:
        t = open(f, encoding='utf-8').read()
        if old in t:
            n += t.count(old)
            open(f, 'w', encoding='utf-8').write(t.replace(old, new))
    return n


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else ROOT_DEFAULT
    rc, fails, out = run(root)
    if rc != 0 or fails:
        print(out)
        raise SystemExit('control: the article does not check clean; fix it first')
    tmp = tempfile.mkdtemp(prefix='rh-control-')
    try:
        dst = os.path.join(tmp, 'article')
        shutil.copytree(root, dst, ignore=shutil.ignore_patterns('*.pdf', '*.aux', '*.log', '*.toc', '*.out',
                                                                  '*.fls', '*.fdb_latexmk', '*.bbl', '*.blg'))
        sd = os.path.join(dst, 'sections')
        secs = sorted(os.path.join(sd, f) for f in os.listdir(sd) if f.endswith('.tex'))
        expected = []
        # altered quotations: double the first space of the quote file
        rw = [(s['letter'], s['code'], s['qprefix'], os.path.join(s['root'], s['srcsub']), s['prefix'], s['root'])
              for s in lq.REWRITINGS]
        for macro, pre, code in (('leanquote', '', 'QUOTE-DRIFT'), ('rquote', 're-', 'RQUOTE-DRIFT')) + tuple(
                (a + 'quote', qp, c + 'QUOTE-DRIFT') for a, c, qp, _, _, _ in rw):
            _, m = first(r'\\' + macro + r'\{([^}]*)\}', secs)
            q = m.group(1)
            qf = lq.qfile(dst, q, pre) + '.lean'
            t = open(qf, encoding='utf-8').read()
            open(qf, 'w', encoding='utf-8').write(t.replace(' ', '  ', 1))
            expected.append(f'{code} {q}')
        # wrong line numbers: move a declaration-start location to the next line that starts none
        # (version 1.4: the status-label macros \stl, \strl, ... are gone; the faults go on \leanloc, \rloc,
        # \aloc and \gloc, which must start a declaration)
        for macro, code, src, shown in (('leanloc', 'LOC', lq.SRC, 'src/'),
                                        ('rloc', 'RLOC', os.path.join(lq.RE_SRC, 'src'), lq.RE_PREFIX + 'src/')) + tuple(
                (a + 'loc', c + 'LOC', root_, prefix) for a, c, _, _, prefix, root_ in rw):
            _, m = first(r'\\' + macro + r'\{([^}]*)\}\{(\d+)\}', secs)
            path, ln = m.group(1), int(m.group(2))
            plain = path.replace('\\_', '_')
            L = open(os.path.join(src, plain[len(shown):]), encoding='utf-8').read().split('\n')
            k = ln + 1
            while lq.DECLKW.match(L[k - 1]):
                k += 1
            old = m.group(0)
            new = old[:old.rindex('{')] + '{' + str(k) + '}'
            n = replace_everywhere(secs, old, new)
            expected += [f'{code} {plain}:{k} (line does not start a declaration: {L[k-1][:60]!r})'] * n
        # misspelled names
        for macro, code in (('lean', 'NAME'), ('rlean', 'RNAME')) + tuple((a + 'lean', c + 'NAME') for a, c, *_ in rw):
            f, m = first(r'\\' + macro + r'\{([^}]*)\}', secs)
            name = m.group(1)
            t = open(f, encoding='utf-8').read()
            open(f, 'w', encoding='utf-8').write(t.replace(m.group(0), '\\' + macro + '{' + name + 'Typo}', 1))
            expected.append(f'{code} {name.replace(chr(92) + "_", "_")}Typo')
        # undefined citation key
        f, m = first(r'\\cite\{([^},]*)\}', secs)
        t = open(f, encoding='utf-8').read()
        open(f, 'w', encoding='utf-8').write(t.replace(m.group(0), '\\cite{noSuchKeyControl}', 1))
        expected.append('CITE noSuchKeyControl')
        # wrong expected commits for the two rewritings
        fake = {}
        for s in lq.REWRITINGS:
            head, _ = lq.checkout_state(s['root'])
            wrong = '0' * 40
            fake['LQ_EXPECT_' + s['commitcode'].split('-')[0]] = wrong
            expected.append(f"{s['commitcode']} {head} (expected {wrong})")
        rc, got, out = run(dst, fake)
        expected = sorted(expected)
        if got == expected and rc != 0:
            print(f'control: the check reports exactly the {len(expected)} planted failures:')
            for e in expected:
                print('  ', e)
            return 0
        print('control: MISMATCH')
        print('expected:', *expected, sep='\n  ')
        print('reported:', *got, sep='\n  ')
        return 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    sys.exit(main())
