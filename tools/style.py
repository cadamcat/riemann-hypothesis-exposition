"""Style and source checks for the exposition (text only; nothing from any source runs).

Usage:
  python3 -I style.py check [DIR] [--pdf PDF]   LABEL and STALE on DIR/main.tex, DIR/sections, DIR/figures and
                                               DIR/../README.md; with --pdf also LABEL on the PDF's text
  python3 -I style.py sources [DIR]             SOURCE: every citation added in version 1.4 says what its cited
                                               place says (needs ABC_SRC and RH_REFS, below)
  python3 -I style.py control [DIR]             plants one fault of each kind in a copy and passes only if the two
                                               checks above report exactly the planted failures, by name

Failure names:
  LABEL        a status-label macro (\\sti, \\stl, ...) or a bracketed label ("[interpretation]", ...) is left
  STALE        wording that ages ("new", "recent", "still", "to date", "will", ...) outside quotations,
               Lean names, paths and mathematics
  SOURCE       a phrase that the article attributes to a source is not at the place the article cites
  SOURCE-CITE  the paragraph no longer cites the source the entry is about
  SOURCE-ART   the article no longer contains the sentence an entry is about (the table is stale)
  SOURCE-MISSING  a source file is not available

Sources: ABC_SRC is the abc-lean clone (as for leanquotes.py). RH_REFS is a directory with saved copies:
  mathdb-315854-2026-12-24.json   the MathDB record of 24 December 2026, as returned by its API
  leanfro-2026-11-21/index.md     the joint statement of the Lean FRO and the Mathlib Initiative
  alpo-2026-11-20/dl/remark.pdf   the note (alpo.ge/remark.pdf); read with pdftotext, by page or by item
"""
import json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT_DEFAULT = os.path.normpath(os.path.join(HERE, '../article'))
ABC_SRC = os.environ.get('ABC_SRC', os.path.normpath(os.path.join(HERE, '../abc-lean')))
RH_REFS = os.environ.get('RH_REFS', os.path.normpath(os.path.join(HERE, '../refs')))

LABEL_MACROS = re.compile(r'\\(?:sttag|stcs|stc|stad|sta|stlx|stl|strlx|strl|stalx|stald|stal|stglx|stgld|stgl|'
                          r'staas|staa|stgas|stga|stus|str|sti)(?![A-Za-z])')
LABEL_TEXT = re.compile(r"\[(?:classical|interpretation|reported by the checker|author['’]s claim|"
                        r"stated in the Lean source|proved in Lean)", re.I)
STALE = re.compile(r"\b(?:new|newer|newest|newly|recent|recently|to date|so far|currently|current|now|nowadays|yet|"
                   r"still|at present|at the moment|for the moment|for now|soon|upcoming|forthcoming|in progress|"
                   r"pending|will|latest|today|these days|no longer|up to date|future|next version|later version|"
                   r"we plan|we intend)\b", re.I)
# macros whose arguments are names, paths, keys or labels, not prose
ARGMACROS = (r'nolinkurl|texttt|url|lean|rlean|alean|glean|mathlib|leanloc|leanlocx|rloc|rlocx|rlocs|aloc|alocx|'
             r'alocs|alocd|gloc|glocx|glocs|glocd|leanquote|rquote|aquote|gquote|cite[pt]?|ref|label|input|'
             r'begin|end|bibliography|bibliographystyle|usetikzlibrary|usepackage|setmainfont|setsansfont|'
             r'setmathfont|setmonofont|definecolor|newcommand|renewcommand|newtheorem|fvset|directlua')


def tex_files(root):
    fs = [os.path.join(root, 'main.tex')]
    for d in ('sections', 'figures'):
        p = os.path.join(root, d)
        if os.path.isdir(p):
            fs += sorted(os.path.join(p, f) for f in os.listdir(p) if f.endswith('.tex'))
    return [f for f in fs if os.path.exists(f)]


def blank(m):
    return re.sub(r'[^\n]', ' ', m.group(0))


def prose(t):
    """The text with comments, quotations, verbatim blocks, mathematics and macro arguments blanked
    (line numbers are kept)."""
    t = re.sub(r'(?<!\\)%[^\n]*', blank, t)
    t = re.sub(r'\\begin\{(Verbatim|verbatim|tikzpicture)\}.*?\\end\{\1\}', blank, t, flags=re.S)
    t = re.sub(r"``.*?''", blank, t, flags=re.S)
    t = re.sub(r'\\\[.*?\\\]', blank, t, flags=re.S)
    t = re.sub(r'\$[^$]*\$', blank, t)
    for _ in range(3):
        t = re.sub(r'\\(?:' + ARGMACROS + r')\*?(?:\[[^\]]*\])?(?:\{[^{}]*\})+', blank, t)
    return t


def md_prose(t):
    t = re.sub(r'```.*?```', blank, t, flags=re.S)
    t = re.sub(r'`[^`\n]*`', blank, t)
    t = re.sub(r'\]\([^)]*\)', blank, t)
    t = re.sub(r'https?://\S+', blank, t)
    t = re.sub(r'"[^"\n]*"|“[^”\n]*”', blank, t)
    return t


def lineno(t, i):
    return t.count('\n', 0, i) + 1


def cmd_check(root, pdf=None):
    fails = []
    for f in tex_files(root):
        rel = os.path.relpath(f, root)
        t = open(f, encoding='utf-8').read()
        nc = re.sub(r'(?<!\\)%[^\n]*', blank, t)
        for m in LABEL_MACROS.finditer(nc):
            fails.append(f'LABEL {rel}:{lineno(nc, m.start())} {m.group(0)}')
        for m in LABEL_TEXT.finditer(nc):
            fails.append(f'LABEL {rel}:{lineno(nc, m.start())} {m.group(0)}')
        p = prose(t)
        for m in STALE.finditer(p):
            fails.append(f'STALE {rel}:{lineno(p, m.start())} {m.group(0).lower()}')
    readme = os.path.normpath(os.path.join(root, '..', 'README.md'))
    if os.path.exists(readme):
        t = open(readme, encoding='utf-8').read()
        for m in LABEL_TEXT.finditer(t):
            fails.append(f'LABEL README.md:{lineno(t, m.start())} {m.group(0)}')
        p = md_prose(t)
        for m in STALE.finditer(p):
            fails.append(f'STALE README.md:{lineno(p, m.start())} {m.group(0).lower()}')
    if pdf:
        txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True, text=True).stdout
        txt = re.sub(r'\s+', ' ', txt)   # a label may be broken across lines
        for m in LABEL_TEXT.finditer(txt):
            fails.append(f'LABEL {os.path.basename(pdf)}: {m.group(0)}')
    for x in fails:
        print('FAIL', x)
    print(f'{len(tex_files(root))} TeX files and README checked for labels and ageing wording'
          f'{" and the PDF text" if pdf else ""}; {len(fails)} failures')
    return fails


# ---- SOURCE: the citations added in version 1.4 -------------------------------------------------------
# kind: 'mathdb' (the JSON record), 'leanfro' (the statement), 'note-page' (page N of the note, N read from the
# article by `where`), 'note-item' (item N of the note, N read from the article by `where`), 'abc-line' (lines
# N..N+span of a file of abc-lean, N read from the article by `where`). `cite` is a regex the paragraph must
# contain (the citation itself); `where` is a regex with one group giving the cited page, item or line.
ENTRIES = [
    dict(id='E1', file='sections/01-general.tex', art="MathDB's record of the problem lists earlier partial results",
         kind='mathdb', cite=r'\\cite\{mathdb\}',
         phrases=['Hadamard and de la Vallée Poussin, 1896', 'Hardy, 1914',
                  'Pratt, Robles, Zaharescu and Zeindler, 2020', r'3\cdot10^{12}', 'Platt and Trudgian, 2021',
                  'Guth and Maynard (2026)', 'did not exclude off-line zeros at arbitrary height']),
    dict(id='E2', file='sections/03-status.tex', art='articles in Scientific American and in Science',
         kind='mathdb', cite=r'Zenodo \\cite\{mathdb\}',
         phrases=['scientificamerican.com', 'science.org', 'zenodo.org',
                  'Audit-of-the-Claimed-Lean-Proof-of-the-Riemann-Hypothesis']),
    dict(id='E3', file='sections/03-status.tex', art='The record also lists an earlier attempt on the problem',
         kind='mathdb', cite=r"zeta zeros'' \\cite\{mathdb\}",
         phrases=['Claude (unreleased research version)', '2026-08-16', "'outcome': 'partial'",
                  'Anthropic reports a 67.2% critical-line proportion for zeta zeros']),
    dict(id='E4', file='sections/03-status.tex', art='the post, of 12 November 2026, is linked from the',
         kind='leanfro', cite=r'\\cite\{leanfro-mathlib\}', phrases=['xenaproject.wordpress.com/2026/11/12/']),
    dict(id='E5', file='sections/03-status.tex', art='thanks everyone in the community who provided resources',
         kind='leanfro', cite=r'\\cite\{leanfro-mathlib\}',
         phrases=['Thanks are owed to', 'everyone in the community', 'who provided resources for the verification',
                  'leanprover.zulipchat.com']),
    dict(id='E6', file='sections/03-status.tex', art='no person has checked the citations of the',
         kind='abc-line', cite=r'\\alocx\{abc-lean/ATTRIBUTION\.md\}', where=r'\\alocx\{abc-lean/ATTRIBUTION\.md\}\{(\d+)\}',
         path='ATTRIBUTION.md', span=0, phrases=['Comments cite the literature', 'no person has checked them']),
    dict(id='E7', file='sections/04b-rewriting.tex', art="In the rewriting's overview, a height like Arakelov's",
         kind='abc-line', cite=r'\\alocx\{abc-lean/README\.md\}', where=r'\\alocx\{abc-lean/README\.md\}\{(\d+)\}',
         path='README.md', span=0,
         phrases=["a height like Arakelov's on a space of filtrations that read p-adic digits supplies the product formula",
                  "For Riemann the same height bounds sums over primes, by an inequality like Castelnuovo–Severi's "
                  "in Weil's proof for curves"]),
    dict(id='E8', file='sections/09-window.tex', art='The note gives one line of motivation for this part',
         kind='note-item', cite=r'item~11 reads', where=r'item~(\d+) reads',
         phrases=['Iwasawa tower via analogy to pigeonhole on']),
    dict(id='E9', file='sections/09-window.tex', art='of the note names the obstacle',
         kind='note-item', cite=r'Item~17 of the note names', where=r'Item~(\d+) of the note names',
         phrases=["that we couldn't kill by twisting", 'fight for a significant weakening of Vandiver']),
    dict(id='E10', file='sections/09-window.tex', art='of the note\nis a',
         kind='note-item', cite=r'Item~19 of the note', where=r'Item~(\d+) of the note\s+is a',
         phrases=['precise choice of the Iwasawa tower']),
    dict(id='E11', file='sections/10-automorphic.tex', art="Why automorphic forms, in the note's words",
         kind='note-page', cite=r'\(p\.~\d+\)', where=r'\(p\.~(\d+)\)',
         phrases=["In Stepanov's argument resolving Riemann over function fields one uses a divisor involving multiplicity",
                  'multiplicity is hard to find over the integers, corresponding to something like differentiating whole numbers',
                  'led us to examine chaining theta lifts if we were to have the same tricks recur but work in a '
                  'natively automorphic manner',
                  "Claude's suggested length of chain of theta lifts, in view of each mimicking multiplicity"]),
    dict(id='E12', file='sections/10-automorphic.tex', art='describes\nthe chain',
         kind='note-item', cite=r'Item~8 describes', where=r'Item~(\d+) describes',
         phrases=['Iterated theta lifts', 'between totally definite unitary groups', 'wins multiplicity m']),
]


def norm(s):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('√', ' ')
    s = s.replace('--', '–')
    return re.sub(r'\s+', ' ', s).strip().lower()


def note_text(page=None):
    pdf = os.path.join(RH_REFS, 'alpo-2026-11-20/dl/remark.pdf')
    if not os.path.exists(pdf):
        return None
    args = ['pdftotext', '-enc', 'UTF-8'] + (['-f', str(page), '-l', str(page)] if page else []) + [pdf, '-']
    return subprocess.run(args, capture_output=True, text=True).stdout


def note_item(n):
    t = note_text()
    if t is None:
        return None
    m = re.search(r'(?m)^\s*' + str(n) + r'\.\s+\d+/\d+/\d+\+?:', t)
    if not m:
        return ''
    nxt = re.search(r'(?m)^\s*' + str(n + 1) + r'\.\s+\d+/\d+/\d+\+?:', t[m.end():])
    return t[m.start(): m.end() + (nxt.start() if nxt else 2000)]


def mathdb_text():
    f = os.path.join(RH_REFS, 'mathdb-315854-2026-12-24.json')
    if not os.path.exists(f):
        return None
    d = json.load(open(f, encoding='utf-8'))
    return json.dumps(d, ensure_ascii=False) + '\n' + str(d) + '\n' + d['progress']['summary']


def cmd_sources(root):
    fails = []
    for e in ENTRIES:
        f = os.path.join(root, e['file'])
        t = re.sub(r'(?<!\\)%[^\n]*', '', open(f, encoding='utf-8').read()) if os.path.exists(f) else ''
        paras = re.split(r'\n\s*\n', t)
        hit = [p for p in paras if norm(e['art']) in norm(p)]
        if not hit:
            fails.append(f"SOURCE-ART {e['id']} ({e['file']}: {e['art']!r} not found)"); continue
        p = hit[0]
        if not re.search(e['cite'], p):
            fails.append(f"SOURCE-CITE {e['id']} ({e['file']}: the paragraph does not cite {e['cite']!r})"); continue
        k = e['kind']
        if k == 'mathdb':
            src, place = mathdb_text(), 'the MathDB record'
        elif k == 'leanfro':
            g = os.path.join(RH_REFS, 'leanfro-2026-11-21/index.md')
            src, place = (open(g, encoding='utf-8').read() if os.path.exists(g) else None), 'the joint statement'
        else:
            m = re.search(e['where'], p)
            n = int(m.group(1))
            if k == 'note-page':
                src, place = note_text(n), f'page {n} of the note'
            elif k == 'note-item':
                src, place = note_item(n), f'item {n} of the note'
            else:
                g = os.path.join(ABC_SRC, e['path'])
                if os.path.exists(g):
                    L = open(g, encoding='utf-8').read().split('\n')
                    src = '\n'.join(L[n - 1: n + e['span']]) if n <= len(L) else ''
                else:
                    src = None
                place = f"abc-lean/{e['path']}:{n}"
        if src is None:
            fails.append(f"SOURCE-MISSING {e['id']} ({place})"); continue
        ns = norm(src)
        for ph in e['phrases']:
            if norm(ph) not in ns:
                fails.append(f"SOURCE {e['id']} ({place} does not contain {ph[:50]!r})")
    for x in fails:
        print('FAIL', x)
    print(f'{len(ENTRIES)} added citations checked against their cited places; {len(fails)} failures')
    return fails


def cmd_control(root):
    if cmd_check(root) or cmd_sources(root):
        raise SystemExit('control: the article does not check clean; fix it first')
    tmp = tempfile.mkdtemp(prefix='rh-style-control-')
    try:
        dst = os.path.join(tmp, 'article')
        shutil.copytree(root, dst, ignore=shutil.ignore_patterns('*.pdf', '*.aux', '*.log', '*.toc', '*.out',
                                                                  '*.fls', '*.fdb_latexmk', '*.bbl', '*.blg'))
        readme = os.path.join(root, '..', 'README.md')
        if os.path.exists(readme):
            shutil.copy(readme, os.path.join(tmp, 'README.md'))

        def edit(rel, old, new):
            g = os.path.join(dst, rel)
            t = open(g, encoding='utf-8').read()
            assert t.count(old) >= 1, (rel, old)
            open(g, 'w', encoding='utf-8').write(t.replace(old, new, 1))
            return t[:t.index(old)].count('\n') + 1
        expected = []
        # 1. a leftover label
        ln = edit('sections/01-general.tex', 'The extended hypothesis contains', '\\sti{} The extended hypothesis contains')
        expected.append(f'LABEL sections/01-general.tex:{ln} \\sti')
        # 2. wording that ages
        ln = edit('sections/03-status.tex', 'The record pages give', 'The record pages, recently updated, give') \
            if 'The record pages give' in open(os.path.join(dst, 'sections/03-status.tex'), encoding='utf-8').read() \
            else edit('sections/03-status.tex', 'All of them were read on', 'All of them, recently updated, were read on')
        expected.append(f'STALE sections/03-status.tex:{ln} recently')
        # 3. an added citation whose cited place does not contain the phrase: README line 98 -> 97, note page 1 -> 2
        edit('sections/04b-rewriting.tex', "proof for\ncurves'' (\\alocx{abc-lean/README.md}{98})",
             "proof for\ncurves'' (\\alocx{abc-lean/README.md}{97})")
        expected += [f"SOURCE E7 (abc-lean/README.md:97 does not contain {ph[:50]!r})" for ph in ENTRIES[6]['phrases']]
        edit('sections/10-automorphic.tex', "was $\\sqrt X$'' (p.~1)", "was $\\sqrt X$'' (p.~2)")
        expected += [f"SOURCE E11 (page 2 of the note does not contain {ph[:50]!r})" for ph in ENTRIES[10]['phrases']]
        # 4. the paragraph cites another source than the one the phrase is from
        edit('sections/03-status.tex', 'proof deposited on Zenodo \\cite{mathdb}', 'proof deposited on Zenodo \\cite{leanfro-mathlib}')
        expected.append(f"SOURCE-CITE E2 (sections/03-status.tex: the paragraph does not cite {ENTRIES[1]['cite']!r})")
        got = sorted(x for x in cmd_check_quiet(dst) + sources_quiet(dst))
        expected = sorted(expected)
        if got == expected:
            print(f'control: the checks report exactly the {len(expected)} planted failures:')
            for x in expected:
                print('  ', x)
            return 0
        print('control: MISMATCH')
        print('expected:', *expected, sep='\n  ')
        print('reported:', *got, sep='\n  ')
        return 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def quiet(fn, *a):
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a)


def cmd_check_quiet(root):
    return quiet(cmd_check, root)


def sources_quiet(root):
    return quiet(cmd_sources, root)


if __name__ == '__main__':
    a = sys.argv[1:]
    pdf = None
    if '--pdf' in a:
        i = a.index('--pdf'); pdf = a[i + 1]; del a[i:i + 2]
    root = a[1] if len(a) > 1 else ROOT_DEFAULT
    if a[0] == 'check':
        sys.exit(1 if cmd_check(root, pdf) else 0)
    elif a[0] == 'sources':
        sys.exit(1 if cmd_sources(root) else 0)
    else:
        sys.exit(cmd_control(root))
