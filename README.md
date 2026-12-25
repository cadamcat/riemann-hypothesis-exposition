# The Alpöge–Claude and Alpöge–Anonymous–Claude Lean proofs of the Riemann hypothesis: an annotated map, and the main line step by step

An annotated map of the Lean 4 sources that prove the Riemann hypothesis: the source tree published with L. Alpöge's note of 20 November 2026, whose theorem `riemannHypothesis : RiemannHypothesis` is stated with Mathlib's proposition, and the readable edition of the Alpöge–Anonymous–Claude Lean proofs released in December 2026, whose project `14-l-function-zeros` proves the extended Riemann hypothesis for every number field. It gives a step-by-step account of the readable edition's main line, and reads its core as the shorter rewriting `lsernau/abc-lean` states it.

[Read the article (PDF)](https://github.com/cadamcat/riemann-hypothesis-exposition/releases/latest/download/riemann-hypothesis-exposition-article.pdf) · [Watch the film (4K, 8 min)](https://github.com/cadamcat/riemann-hypothesis-exposition/releases/download/v1.2.0/riemann-hypothesis-exposition-film-4k.mp4). The film describes version 1.2 of the article.

- Author: Yao Xu.
- Version: v1.4.0 (article); the film is that of v1.2.0.
- Date: 25 December 2026.
- Readers: graduate students and research mathematicians. §1 is written for a general reader.

## What the article covers

1. **Status (§3).** Four Lean developments, kept apart: the November tree (175,187 files, Lean v4.33.1); a shorter rewriting of it that proves the same five statements (`lsernau/grh-lean`, commit `72fead10`); the December release in its readable edition (Lean v4.34.1); and a shorter rewriting of the December proofs (`lsernau/abc-lean`, commit `6b1a33c1`, Lean v4.36.0), which proves Mathlib's `RiemannHypothesis` and the extended Riemann hypothesis in one tree. For each: what was checked, by whom, how. MathDB's evidence review, which records the Riemann hypothesis as solved on the strength of the November proof and whose summary of 24 December 2026 notes that no settled conventional account of the proof exists. Exactly what we checked ourselves.
2. **The readable edition's proof of the extended Riemann hypothesis, step by step (§4).** Nine steps from the published statement down to an input bundle of five theorems, each with its Lean statement, a conventional explanation where we can give one, and where each part comes from (classical, the Lean source, or our reading):
   - Hecke's functional equation, proved in the source;
   - the reduction to a zero-free continuation of (s − 1)ζ_K(s) to Re s > 1/2;
   - passage to a Galois closure, with primes weighted by their Frobenius classes;
   - a Landau-type criterion: a one-sided bound, with power saving, on Frobenius-weighted prime sums gives the zero-free half-plane;
   - the quantitative core, which proves that bound for every Galois number field from an "arithmetic Gaussian geometry" with an "Arakelov degree". We describe this core by its statements and say where we can give no conventional counterpart.

   **The core as the shorter rewriting states it (§4.2).** `abc-lean` carries the account further, in six stages, each cited at file and line:
   - its criterion, explained conventionally: Bombieri's averaging over Frobenius classes and Landau's theorem turn one-sided bounds with error √X log X for primes in every Frobenius class into the zero-free half-plane;
   - its core, an inequality of Castelnuovo–Severi type for primes, which we read as a one-sided form of Weil's positivity criterion for the explicit formula, with an error the size of the diagonal;
   - its proof: one sum of heights, bounded above by the size of a random vector of algebraic integers and below by divisibility at the primes, where Frobenius makes digits coincide;
   - its inputs, an "adelic model" and a "filtration cone", which are not constructed explicitly. For these, as for the core of project 14, we give statements but no conventional counterpart.

   A table sets the rewriting's steps beside those of project 14. The correspondences are of role and shape; we did not match declarations.
3. **The map from the steps to 65 Lean declarations of the readable edition (§5).** Each declaration is located at file and line; a figure of the main line opens §4.
4. **The November tree (§§6–12).** Kept from version 1.2:
   - the exported theorems and their classical reductions;
   - the analytic half (a weighted prime sum and a Landau-type criterion on windows);
   - the window bound (lengths of Ш¹ of Tate twists over cyclotomic fields);
   - the automorphic half (Galois representations, local Langlands for GL_n, theta lifts);
   - the twenty items of the author's note, set against the source.
5. **The developments compared (§13).** The readable edition is not the November tree under other names: its statement, toolchain and main line from the Galois-closure step down differ. Both trees prove the functional equation of the Dedekind zeta function, with the same normalizing function. No systematic comparison of the two sources' statements was made. Each rewriting is then set beside the proof it rewrites: `grh-lean` has the shape of the November main line, with between √x and 2√x theta lifts at scale x, as in the note; `abc-lean` is compared with project 14 in §4.2.

## Status

The Lean FRO and the Mathlib Initiative certified the statement and the proof of the November tree on 21 November 2026, and in Sutherland's verification record (https://math.mit.edu/~drew/grh/, last updated 27 November 2026) every check that reached a verdict accepted; two checker builds bundled with Lean v4.36.0 declined the export, which the record says is not a rejection. The record of project 14 of the readable edition reports that every check of its target passes (https://math.mit.edu/~drew/alpoge-anon-claude/projects/14-l-function-zeros/, 16 December 2026). The record of `grh-lean` reports a pass for every check that reached a verdict, one comparator run having stopped for lack of memory (https://math.mit.edu/~drew/shortgrh/, 27 November 2026); that of `abc-lean` reports that every check of its fixed list of 13 passes (https://math.mit.edu/~drew/abc-lean/, 20 December 2026), and its README says that no person has read the proof in full. MathDB's evidence review records the Riemann hypothesis as solved, on the strength of the November proof, and its summary of 24 December 2026 notes that the public accounts give no settled conventional explanation of why the proof works. We built none of the four developments: we scanned, indexed and mapped them as text, and compiled one bridge lemma (below). §3 of the article gives the full account. The article explains; it does not referee.

## Changes in v1.4.0

- The bracketed status labels of v1.3.0 are gone. Each sentence says where its statement comes from: a classical result with its citation, a Lean source at file and line, an author's own description, a verification record, or our reading. What was checked, by whom and how, is stated once in §1 and in full in §3.
- Paragraphs that interrupted the account were moved: how far we read, from §4 and §4.2 to §4.3; the analogy with Stepanov's method, ahead of the core steps in §4; the rewriting's own caveat on its checks, from §4.2 to §3.6.
- Short paragraphs give the picture behind three hard steps, in the sources' own words where they have any: Stage D of §4.2 (the rewriting's overview, and Weil's proof for curves), §9 (items 11 and 17 of the note) and §10 (the note on multiplicity and theta lifts).
- Sentences name earlier and parallel work that the sources record: MathDB's list of earlier partial results (§1); the reports, the audit and the earlier attempt by Claude that MathDB's record lists, and the joint statement's thanks to the community and the date of the Xena Project post (§3).
- Wording that dates is replaced by dates, and references to a list of questions that the article does not contain are removed.
- The top-level figure of the November proof is scaled to the text width and two tables are adjusted, so that the PDF (65 pages) has no overfull lines.
- `tools/style.py` checks for leftover labels, wording that dates and the added citations, with a failing control; `tools/control.py` plants its faults on the location macros that replace the labels.

## The bridge lemma

`bridge/ERHImpliesRH.lean` copies the published statement `ExtendedRiemannHypothesis.Statement` verbatim and proves `ExtendedRiemannHypothesis.Statement → RiemannHypothesis` (Mathlib's). It needs Lean v4.34.1 and Mathlib `d13f23b7`, the versions of the readable edition's project 14.

We checked the file with plain `lean` from Lean v4.34.1, with `LEAN_PATH` pointing at a prebuilt Mathlib at that commit. The output ends with `depends on axioms: [propext, Classical.choice, Quot.sound]`. A control copy with the hypothesis weakened (`0 < s.re` replaced by `1 < s.re` in the condition on zeros) fails to compile.

`bridge/lakefile.toml` and `bridge/lean-toolchain` pin the same versions, but the Lake route has not been tested:

```bash
cd bridge
lake exe cache get                # untested
lake env lean ERHImpliesRH.lean   # untested
```

Sutherland's record of the release as received has a Lean bridge from the same published statement to the Formal Conjectures form of the extended Riemann hypothesis (https://math.mit.edu/~drew/alpoge-anon-claude/release/bridges/). Neither that record nor the edition has one to Mathlib's `RiemannHypothesis`. The rewriting `abc-lean` makes that passage inside its own tree: it proves Mathlib's `RiemannHypothesis` directly.

## The film

A narrated film of about 8 minutes follows the outline of version 1.2 of the article: primes and zeros, what the November source states, the analytic half, the two halves of the proof, the author's idea, and where the check stood on 21 November 2026. It is attached to release v1.2.0 in 4K with burned-in subtitles. The subtitles and the narration text are in `film/`. The narration voice is synthesized with an OpenAI speech model. The film has not been updated for versions 1.3 and 1.4.

## Quotations are generated, not typed

Every framed Lean statement in the article is extracted by `tools/leanquotes.py` from the source it is attributed to. The same script checks the article and fails, by name, when:

- a quotation differs from its source;
- a declaration name in the text does not exist in that source;
- a cited `file:line` does not start a declaration;
- the edition's checkout is not the cited git tree;
- a clone of a rewriting is not at the cited commit, or has a modified file;
- a citation key is undefined.

Four sources are checked, each with its own macros and index: the November tree, project 14 of the readable edition, `abc-lean` and `grh-lean`. `tools/control.py` plants an altered quotation, a wrong line number and a misspelled name for each source, a wrong expected commit for each rewriting, and an undefined citation key. It passes only if the check reports exactly those faults: seventeen failures in v1.4.0, because the wrong line numbers planted for the November tree and the edition fall on locations that the article cites twice.

`tools/style.py check` fails, by name, on a leftover status label in the TeX sources, the README or the PDF text (`LABEL`) and on wording that dates outside quotations, Lean names, paths and mathematics (`STALE`). `tools/style.py sources` checks every citation added in v1.4.0 against the place it cites, and fails when a phrase the article attributes to a source is not there (`SOURCE`), when the paragraph does not cite that source (`SOURCE-CITE`) or when the sentence is gone (`SOURCE-ART`); it needs `ABC_SRC` and `RH_REFS`, a directory with saved copies of the MathDB record, the joint statement and the note (layout in the script). `tools/style.py control` plants a label, an ageing word, two wrong cited places and a wrong citation key in a copy, and passes only if exactly those failures are reported.

`tools/scan.py` is the text scan of §3.7 (proof-bypassing and code-running constructs, with comments and strings removed); `python3 -I scan.py --control DIR` plants one instance of each pattern in a copy of a file and passes only if every pattern is reported.

To reproduce:

1. *November tree.* Download the archive announced in the note and check it. Its parts are `lean.tar.gz.part01` to `part14`, and the concatenated archive has SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`. Unpack it so that the source is at `lean/src/` in this repository, or set `RH_SRC` to its location.
2. *Readable edition.* Clone https://github.com/AndrewVSutherland/alpoge-anon-claude and check out commit `d4095ece07abc1a29b3b774a14932f72dc158b13`. A sparse checkout of `projects/14-l-function-zeros` is enough. Put it at `edition/` in this repository, or set `RE_SRC` to the directory `projects/14-l-function-zeros`.
3. *Rewritings.* Clone https://github.com/lsernau/abc-lean at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` to `abc-lean/` (or set `ABC_SRC`), and https://github.com/lsernau/grh-lean at commit `72fead102f663d5c7a407964a13dc0cf9d977207` to `grh-lean/` (or set `GRH_SRC`). They must be git clones: the check compares their commits.
4. Run:

```bash
cd tools
python3 -I index.py "$RH_SRC" out               # November tree, a minute or two
python3 -I index.py "$RE_SRC/src" out-re        # readable edition, project 14, a few seconds
python3 -I index.py "$ABC_SRC/src" out-abc      # abc-lean, a second
python3 -I index.py "$GRH_SRC/grh/src" out-grh  # grh-lean, folder grh/, a second
python3 -I leanquotes.py check                  # 0 failures expected
python3 -I control.py                           # "exactly the 17 planted failures"
python3 -I style.py check ../article --pdf ../article/main.pdf   # 0 failures expected
RH_REFS=DIR python3 -I style.py sources         # 0 failures expected
RH_REFS=DIR python3 -I style.py control         # "exactly the 9 planted failures"
python3 -I scan.py "$ABC_SRC" "$GRH_SRC"; python3 -I scan.py --control "$ABC_SRC/src"
python3 -I edges.py build && python3 -I edges.py cone riemannHypothesis     # optional: cone estimates (Appendix A)
RH_SRC="$RE_SRC/src" RH_OUT=out-re python3 -I edges.py build
RH_SRC="$RE_SRC/src" RH_OUT=out-re python3 -I edges.py cone ArtinLSeries.RepresentationGalTheory.extendedRiemannHypothesis
```

Nothing from any source is compiled or run by these scripts; they read the sources as text.

Build the PDF with `cd article && latexmk -lualatex main.tex`.

## Sources and contributions

The mathematics and the Lean sources are due to their authors:

- the note and the November archive: L. Alpöge;
- the 41 statements of December 2026: L. Alpöge;
- the December proofs (the Alpöge–Anonymous–Claude Lean proofs, released on 12 December 2026): original source copyright L. Alpöge (the edition's `NOTICE`);
- the readable edition, its edits and the verification records: A. V. Sutherland;
- the shorter rewritings `lsernau/grh-lean` and `lsernau/abc-lean`: their authors, as their READMEs attribute them (for `abc-lean`, "The simplification is by Luke Sernau, with Claude");
- Mathlib: its contributors;
- the classical results: the authors cited in the article.

This exposition is our own work and has not been peer reviewed. We contribute:
- the step-by-step account of the readable edition's main line and its map to the Lean declarations;
- the reading of the core through `abc-lean`, and the table of correspondences with project 14;
- the comparison of the developments, each rewriting beside the proof it rewrites;
- the bridge lemma;
- the map of the November proof from `Main.lean` down six to seven levels;
- for each statement, where it comes from, said in the sentence;
- the script-generated quotations, their check and its failing control;
- the comparison of the note's twenty items with the November source.

The article claims no mathematical result of its own.

Prepared with the assistance of AI.

## Licence

The article text, figures, LaTeX source, film, subtitles and narration text are licensed under CC BY 4.0 (`LICENSE-CC-BY-4.0.txt`). The scripts in `tools/` and the bridge lemma in `bridge/` are licensed under Apache-2.0 (`LICENSE-APACHE-2.0.txt`). The files in `article/quotes/` are short excerpts quoted for commentary and are not covered by these licences: excerpts of the November source in `<name>.lean`; excerpts of the readable edition, which is under the Apache License 2.0, in `re-<name>.lean`; and excerpts of `abc-lean` and `grh-lean`, both under the Apache License 2.0 (see their `NOTICE` files), in `abc-<name>.lean` and `grh-<name>.lean`. No source is redistributed here.
