"""Quote extractor and citation check for the exposition (text only; nothing from any tree runs).

Four Lean sources are cited:
  the November tree   (alpo.ge archive)                 macros \\lean \\leanloc \\leanlocx \\leanquote \\stl \\stlx
  the readable edition (project 14-l-function-zeros of
  AndrewVSutherland/alpoge-anon-claude, commit d4095ece) macros \\rlean \\rloc \\rlocx \\rquote \\strl \\strlx,
                                                         and \\rlocs (a path relative to 14-l-function-zeros/src/)
  lsernau/abc-lean, commit 6b1a33c1                      macros \\alean \\aloc \\alocx \\aquote \\stal \\stalx \\staa
  lsernau/grh-lean, commit 72fead10 (folder grh/)        macros \\glean \\gloc \\glocx \\gquote \\stgl \\stglx \\stga
(The status-label macros \\stl, \\stlx, \\strl, ... of version 1.3 are also read, so that old texts can be
checked; from version 1.4 the article uses only the location macros, and style.py reports any label left.)
For the two rewritings, paths are relative to the repository and start with `abc-lean/` or `grh-lean/`
(so `abc-lean/README.md:8` is a valid location); \\staa and \\stga cite a line that must exist (an
author's comment or README line), like the ...x variants. \\alocs, \\glocs (a line inside a file) and
\\staas, \\stgas (an author's comment) take a path relative to the Lean source folder (abc-lean/src/,
grh-lean/grh/src/); \\alocd, \\glocd and \\stald, \\stgld do the same for a line that must start a
declaration.

Usage:
  python3 -I leanquotes.py extract [DIR]   write DIR/quotes/<name>.lean and .loc.tex for every \\leanquote{Name},
                                           DIR/quotes/re-<name>.* for every \\rquote{Name}, DIR/quotes/abc-<name>.*
                                           for every \\aquote{Name} and DIR/quotes/grh-<name>.* for every
                                           \\gquote{Name}, in DIR/main.tex and DIR/sections/*.tex
  python3 -I leanquotes.py check [DIR]     re-extract in memory and fail by name on:
      QUOTE-DRIFT   a quotes/ file differs from the source text   (RQUOTE-, AQUOTE-, GQUOTE-DRIFT for the others)
      QUOTE-MISSING a quotation has no quotes/ file                (RQUOTE-, AQUOTE-, GQUOTE-MISSING)
      NAME          a cited name is not a declaration of the tree  (RNAME, ANAME, GNAME)
      LOC           a cited path is not a file of the tree, or its line does not start a declaration
                    (the ...x variants only require the line to exist)      (RLOC, ALOC, GLOC)
      CITE          \\cite key missing from refs.bib
      FORBIDDEN     a local path in the article text
      EDITION-TREE  the edition checkout is not the cited git tree
      ABC-COMMIT    the abc-lean checkout is not at the cited commit, or has modified tracked files
      GRH-COMMIT    the same for grh-lean
DIR defaults to ../article.
November tree: ../lean/src (or $RH_SRC); index out/decls.tsv, written by `python3 -I index.py $RH_SRC out`.
Edition: ../edition/projects/14-l-function-zeros (or $RE_SRC); index out-re/decls.tsv, written by
`python3 -I index.py $RE_SRC/src out-re`. Edition paths in the article start with `14-l-function-zeros/`.
abc-lean: ../abc-lean (or $ABC_SRC), a git clone; index out-abc/decls.tsv, written by
`python3 -I index.py $ABC_SRC/src out-abc`.
grh-lean: ../grh-lean (or $GRH_SRC), a git clone; index out-grh/decls.tsv, written by
`python3 -I index.py $GRH_SRC/grh/src out-grh`.
The expected commits can be overridden (LQ_EXPECT_ABC, LQ_EXPECT_GRH, LQ_EXPECT_RE); control.py uses
this to plant a commit mismatch.
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT_DEFAULT = os.path.normpath(os.path.join(HERE, '../article'))
SRC = os.environ.get('RH_SRC', os.path.normpath(os.path.join(HERE, '../lean/src')))
INDEX = os.path.join(HERE, 'out/decls.tsv')
RE_SRC = os.environ.get('RE_SRC', os.path.normpath(os.path.join(HERE, '../edition/projects/14-l-function-zeros')))
RE_INDEX = os.path.join(HERE, 'out-re/decls.tsv')
RE_PREFIX = '14-l-function-zeros/'
RE_TREE = os.environ.get('LQ_EXPECT_RE', '4f24903fd2e77f2bff4f25b3962ad7f12ed91552')   # git rev-parse d4095ece:projects/14-l-function-zeros

# The two rewritings: one entry each. 'root' is the repository; Lean modules lie under root/srcsub.
REWRITINGS = [
    dict(tag='abc-lean', letter='a', code='A', commitcode='ABC-COMMIT', qprefix='abc-',
         root=os.environ.get('ABC_SRC', os.path.normpath(os.path.join(HERE, '../abc-lean'))),
         srcsub='src', index=os.path.join(HERE, 'out-abc/decls.tsv'), prefix='abc-lean/',
         commit=os.environ.get('LQ_EXPECT_ABC', '6b1a33c1a32933e35fb9584b09ac00f74f4eea16')),
    dict(tag='grh-lean', letter='g', code='G', commitcode='GRH-COMMIT', qprefix='grh-',
         root=os.environ.get('GRH_SRC', os.path.normpath(os.path.join(HERE, '../grh-lean'))),
         srcsub='grh/src', index=os.path.join(HERE, 'out-grh/decls.tsv'), prefix='grh-lean/',
         commit=os.environ.get('LQ_EXPECT_GRH', '72fead102f663d5c7a407964a13dc0cf9d977207')),
]

TOP = re.compile(r'^(?:@\[|private |protected |noncomputable |theorem |lemma |def |abbrev |structure |'
                 r'class |inductive |instance |opaque |end\b|namespace |section\b|open |variable |#|attribute |set_option |public )')
# The rewritings put a doc comment before most declarations; a block comment at column 0 also ends a quotation.
TOP_REWRITING = re.compile(TOP.pattern + r'|^/-')
DECLKW = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)*(?:private |protected |noncomputable )*'
                    r'(theorem|lemma|def|abbrev|structure|class|instance|inductive)\b')
FORBIDDEN = re.compile(r'/Users/|/home/|/private/tmp|/Volumes/')
MAXLINES = 30


def load_index(path):
    d = {}
    if not os.path.exists(path):
        return d
    for l in open(path, encoding='utf-8'):
        full, kind, mod, ln = l.rstrip('\n').split('\t')
        d.setdefault(full, (kind, mod, int(ln)))
    return d


def tex_files(root):
    fs = [os.path.join(root, 'main.tex')]
    sd = os.path.join(root, 'sections')
    if os.path.isdir(sd):
        fs += sorted(os.path.join(sd, f) for f in os.listdir(sd) if f.endswith('.tex'))
    return [f for f in fs if os.path.exists(f)]


def strip_comments(t):
    return re.sub(r'(?<!\\)%[^\n]*', '', t)


def extract(name, idx, src, shown_prefix, top=TOP):
    """Statement text as written: theorems/lemmas up to the first ':=', definitions and
    structures up to the next top-level command (at most MAXLINES lines)."""
    kind, mod, ln = idx[name]
    rel = mod.replace('.', '/') + '.lean'
    L = open(os.path.join(src, rel), encoding='utf-8').read().split('\n')
    out = [L[ln - 1]]
    for l in L[ln:ln - 1 + MAXLINES]:
        if l and top.match(l):
            break
        out.append(l)
    while out and not out[-1].strip():
        out.pop()
    if kind in ('theorem', 'lemma', 'instance'):
        text = '\n'.join(out)
        i = text.find(':=')
        if i >= 0:
            text = text[:i].rstrip() + ' := …'
        out = text.split('\n')
    return shown_prefix + rel, ln, '\n'.join(out) + '\n'


def qfile(root, name, prefix=''):
    base = name.replace('.', '-')
    if prefix:  # edition and rewriting quotes: mark capitals with '+', so that names differing in case get
        base = re.sub(r'([A-Z])', r'+\1', base)   # distinct files on case-insensitive file systems
    return os.path.join(root, 'quotes', prefix + base)


def scan(root):
    text = '\n'.join(strip_comments(open(f, encoding='utf-8').read()) for f in tex_files(root))
    r = {
        'quotes': re.findall(r'\\leanquote\{([^}]*)\}', text),
        'names': re.findall(r'\\lean\{([^}]*)\}', text),
        'locs': re.findall(r'\\(?:leanloc|stl)\{([^}]*)\}\{(\d+)\}', text),
        'locxs': re.findall(r'\\(?:leanlocx|stlx)\{([^}]*)\}\{(\d+)\}', text),
        'rquotes': re.findall(r'\\rquote\{([^}]*)\}', text),
        'rnames': re.findall(r'\\rlean\{([^}]*)\}', text),
        'rlocs': re.findall(r'\\(?:rloc|strl)\{([^}]*)\}\{(\d+)\}', text)
                 + [(RE_PREFIX + 'src/' + a, b) for a, b in re.findall(r'\\rlocs\{([^}]*)\}\{(\d+)\}', text)],
        'rlocxs': re.findall(r'\\(?:rlocx|strlx)\{([^}]*)\}\{(\d+)\}', text),
        'cites': [k.strip() for g in re.findall(r'\\cite[pt]?(?:\[[^\]]*\])?\{([^}]*)\}', text) for k in g.split(',')],
    }
    for s in REWRITINGS:
        a = s['letter']
        r[a + 'quotes'] = re.findall(r'\\' + a + r'quote\{([^}]*)\}', text)
        r[a + 'names'] = re.findall(r'\\' + a + r'lean\{([^}]*)\}', text)
        r[a + 'locs'] = (re.findall(r'\\(?:' + a + r'loc|st' + a + r'l)\{([^}]*)\}\{(\d+)\}', text)
                         + [(s['prefix'] + s['srcsub'] + '/' + p, n) for p, n in
                            re.findall(r'\\(?:' + a + r'locd|st' + a + r'ld)\{([^}]*)\}\{(\d+)\}', text)])
        r[a + 'locxs'] = (re.findall(r'\\(?:' + a + r'locx|st' + a + r'lx|st' + a + r'a)\{([^}]*)\}\{(\d+)\}', text)
                          + [(s['prefix'] + s['srcsub'] + '/' + p, n) for p, n in
                             re.findall(r'\\(?:' + a + r'locs|st' + a + r'as)\{([^}]*)\}\{(\d+)\}', text)])
    return text, r


def unlatex(s):
    return s.replace('\\_', '_')


def sources():
    """(label, scan key prefix, index, module root, shown prefix, quote prefix, codes, loc root, loc prefix, top)."""
    out = [('', '', INDEX, SRC, 'src/', '', ('QUOTE', 'NAME', 'LOC'), SRC, 'src/', TOP),
           ('edition ', 'r', RE_INDEX, os.path.join(RE_SRC, 'src'), RE_PREFIX + 'src/', 're-',
            ('RQUOTE', 'RNAME', 'RLOC'), os.path.join(RE_SRC, 'src'), RE_PREFIX + 'src/', TOP)]
    for s in REWRITINGS:
        c = s['code']
        out.append((s['tag'] + ' ', s['letter'], s['index'], os.path.join(s['root'], s['srcsub']),
                    s['prefix'] + s['srcsub'] + '/', s['qprefix'], (c + 'QUOTE', c + 'NAME', c + 'LOC'),
                    s['root'], s['prefix'], TOP_REWRITING))
    return out


def keys(k):
    return (k + 'quotes', k + 'names', k + 'locs', k + 'locxs') if k else ('quotes', 'names', 'locs', 'locxs')


def cmd_extract(root):
    _, r = scan(root)
    os.makedirs(os.path.join(root, 'quotes'), exist_ok=True)
    for tag, k, idxp, src, shown, pre, _, _, _, top in sources():
        qk = keys(k)[0]
        if not r[qk]:
            continue
        idx = load_index(idxp)
        for q in sorted(set(r[qk])):
            path, ln, body = extract(q, idx, src, shown, top)
            open(qfile(root, q, pre) + '.lean', 'w', encoding='utf-8').write(body)
            open(qfile(root, q, pre) + '.loc.tex', 'w', encoding='utf-8').write(
                '\\nolinkurl{' + path + ':' + str(ln) + '}%\n')
        print(len(set(r[qk])), tag + 'quotes extracted')


def check_tree(root, r, fails, idx, src, shown, pre, keyset, codes, locroot, strip_prefix, top=TOP):
    qk, nk, lk, lxk = keyset
    cq, cn, cl = codes
    for q in sorted(set(r[qk])):
        if q not in idx:
            fails.append(f'{cn} {q} (in quotation)'); continue
        path, ln, body = extract(q, idx, src, shown, top)
        f = qfile(root, q, pre) + '.lean'
        if not os.path.exists(f):
            fails.append(f'{cq}-MISSING {q}')
        elif open(f, encoding='utf-8').read() != body:
            fails.append(f'{cq}-DRIFT {q}')
    for n in sorted(set(unlatex(x) for x in r[nk])):
        if n not in idx:
            fails.append(f'{cn} {n}')
    for p, ln in r[lk] + r[lxk]:
        p = unlatex(p)
        if not p.startswith(strip_prefix):
            fails.append(f'{cl} {p}:{ln} (path does not start with {strip_prefix})'); continue
        fp = os.path.join(locroot, p[len(strip_prefix):])
        if not os.path.exists(fp):
            fails.append(f'{cl} {p}:{ln} (no such file)'); continue
        L = open(fp, encoding='utf-8').read().split('\n')
        n = int(ln)
        if n > len(L):
            fails.append(f'{cl} {p}:{ln} (past end of file)')
        elif (p, ln) in [(unlatex(a), b) for a, b in r[lk]] and not DECLKW.match(L[n - 1]):
            fails.append(f'{cl} {p}:{ln} (line does not start a declaration: {L[n-1][:60]!r})')


def edition_tree():
    try:
        top = subprocess.run(['git', '-C', RE_SRC, 'rev-parse', '--show-toplevel'], capture_output=True,
                             text=True, check=True).stdout.strip()
        rel = os.path.relpath(RE_SRC, top)
        return subprocess.run(['git', '-C', top, 'rev-parse', 'HEAD:' + rel], capture_output=True,
                              text=True, check=True).stdout.strip()
    except Exception:
        return None


def checkout_state(root):
    """(HEAD commit, list of modified tracked files) of a git clone, or None if it is not one."""
    try:
        head = subprocess.run(['git', '-C', root, 'rev-parse', 'HEAD'], capture_output=True, text=True,
                              check=True).stdout.strip()
        dirty = subprocess.run(['git', '-C', root, 'status', '--porcelain', '--untracked-files=no'],
                               capture_output=True, text=True, check=True).stdout.split('\n')
        return head, [d for d in dirty if d.strip()]
    except Exception:
        return None


def cmd_check(root):
    text, r = scan(root)
    fails = []
    counts = []
    for tag, k, idxp, src, shown, pre, codes, locroot, strip, top in sources():
        ks = keys(k)
        if k and not any(r[x] for x in ks):
            counts.append((tag, 0, 0, 0)); continue
        check_tree(root, r, fails, load_index(idxp), src, shown, pre, ks, codes, locroot, strip, top)
        counts.append((tag, len(set(r[ks[0]])), len(set(r[ks[1]])), len(r[ks[2]]) + len(r[ks[3]])))
        if k == 'r':
            t = edition_tree()
            if t is None:
                print('note: edition checkout is not a git work tree; its git tree was not compared')
            elif t != RE_TREE:
                fails.append(f'EDITION-TREE {t} (expected {RE_TREE})')
        for s in REWRITINGS:
            if s['letter'] == k:
                st = checkout_state(s['root'])
                if st is None:
                    fails.append(f"{s['commitcode']} {s['root']} is not a git clone")
                else:
                    head, dirty = st
                    if head != s['commit']:
                        fails.append(f"{s['commitcode']} {head} (expected {s['commit']})")
                    for d in dirty:
                        fails.append(f"{s['commitcode']} modified tracked file {d.strip()}")
    bib = open(os.path.join(root, 'refs.bib'), encoding='utf-8').read()
    bibkeys = set(re.findall(r'@\w+\{([^,\s]+),', bib))
    for c in sorted(set(c for c in r['cites'] if not c.startswith('#'))):
        if c not in bibkeys:
            fails.append(f'CITE {c}')
    for m in FORBIDDEN.finditer(text):
        fails.append(f'FORBIDDEN {m.group(0)!r}')
    for f in fails:
        print('FAIL', f)
    (_, q0, n0, l0), (_, q1, n1, l1) = counts[0], counts[1]
    extra = ''.join(f'; {q} quotes, {n} names, {l} locations in {t.strip()}' for t, q, n, l in counts[2:])
    print(f"{q0} quotes, {n0} names, {l0} locations in the November tree; {q1} quotes, {n1} names, "
          f"{l1} locations in the readable edition{extra}; "
          f"{len(set(r['cites']))} citation keys checked; {len(fails)} failures")
    return 1 if fails else 0


if __name__ == '__main__':
    root = sys.argv[2] if len(sys.argv) > 2 else ROOT_DEFAULT
    if sys.argv[1] == 'extract':
        cmd_extract(root)
    else:
        sys.exit(cmd_check(root))
