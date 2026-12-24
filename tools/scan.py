"""Static scan of Lean sources for proof-bypassing or code-running constructs (text only; nothing is run).
Usage: python3 -I scan.py DIR [DIR...]   prints matches per pattern (comments and strings stripped).
Control: python3 -I scan.py --control DIR  copies one file of DIR to a temp dir, plants one instance of
each pattern, and checks that every pattern is reported there by name."""
import os, re, sys, tempfile, shutil
PATS = {
 'axiom': r'^\s*(?:private\s+|protected\s+)?axiom\s', 'sorry': r'\bsorry\b', 'admit': r'\badmit\b',
 'native_decide': r'\bnative_decide\b', 'implemented_by': r'implemented_by', 'extern': r'@\[\s*extern',
 'unsafe': r'\bunsafe\b', '#eval': r'#eval\b', 'initialize': r'^\s*(?:builtin_)?initialize\b',
 'run_cmd': r'\brun_cmd\b|\brun_elab\b|\brun_meta\b', 'addDecl': r'\baddDecl\b',
 'IO': r'\bIO\.(?:Process|FS|getEnv|println)|\bSystem\.FilePath\b',
 'skipKernel': r'debug\.skipKernelTC|Kernel\.(?:enableDiag|skip)|ofReduceBool|Lean\.ofReduceBool',
 'local RiemannHypothesis def': r'^\s*def\s+RiemannHypothesis\b', 'local riemannZeta def': r'^\s*(?:noncomputable\s+)?def\s+riemannZeta\b',
}
def strip(t):
    t = re.sub(r'/-.*?-/', lambda m: '\n' * m.group(0).count('\n'), t, flags=re.S)  # block comments (not nested-aware)
    t = re.sub(r'--[^\n]*', '', t)
    t = re.sub(r'"(?:[^"\\\n]|\\.)*"', '""', t)
    return t
def scan(dirs):
    hits = {k: [] for k in PATS}
    n = 0
    for d in dirs:
        for root, _, fs in os.walk(d):
            if '/.lake' in root or '/.git' in root: continue
            for f in fs:
                if not f.endswith('.lean'): continue
                p = os.path.join(root, f); n += 1
                t = strip(open(p, encoding='utf-8', errors='replace').read())
                for k, rx in PATS.items():
                    for i, l in enumerate(t.split('\n'), 1):
                        if re.search(rx, l): hits[k].append(f'{os.path.relpath(p, d)}:{i}: {l.strip()[:100]}')
    return n, hits
if sys.argv[1] == '--control':
    d = sys.argv[2]; tmp = tempfile.mkdtemp()
    try:
        src = next(os.path.join(r, f) for r, _, fs in os.walk(d) for f in fs if f.endswith('.lean'))
        body = open(src, encoding='utf-8').read() + '\n' + '\n'.join([
          'axiom planted : False', 'theorem p1 : True := by sorry', 'theorem p2 : True := by admit',
          'theorem p3 : 1 = 1 := by native_decide', '@[implemented_by x] def p4 := 1', '@[extern "c"] opaque p5 : Nat',
          'unsafe def p6 := 1', '#eval 1', 'initialize p7 : IO.Ref Nat ← IO.mkRef 0', 'run_cmd pure ()',
          'def p8 := addDecl', 'def p9 := IO.Process.spawn', 'set_option debug.skipKernelTC true',
          'def RiemannHypothesis : Prop := True', 'def riemannZeta := 0']) + '\n'
        open(os.path.join(tmp, 'Planted.lean'), 'w', encoding='utf-8').write(body)
        n, hits = scan([tmp]); miss = [k for k in PATS if not hits[k]]
        print('control:', 'every pattern reported' if not miss else f'MISSED {miss}'); sys.exit(1 if miss else 0)
    finally: shutil.rmtree(tmp, ignore_errors=True)
n, hits = scan(sys.argv[1:])
print(n, 'files')
for k, v in hits.items():
    print(f'{k}: {len(v)}'); [print('   ', x) for x in v[:12]]
