# The Alpöge–Claude and Alpöge–Anonymous–Claude Lean proofs of the Riemann hypothesis: an annotated map, and the main line step by step

An annotated map of the Lean 4 sources that prove the Riemann hypothesis: the source tree published with L. Alpöge's note of 20 November 2026, whose theorem `riemannHypothesis : RiemannHypothesis` is stated with Mathlib's proposition, and the readable edition of the Alpöge–Anonymous–Claude Lean proofs released in December 2026, whose project `14-l-function-zeros` proves the extended Riemann hypothesis for every number field. Version 1.3 adds a step-by-step account of the readable edition's main line, and reads its core as the shorter rewriting `lsernau/abc-lean` states it.

[Read the article (PDF)](https://github.com/cadamcat/riemann-hypothesis-exposition/releases/latest/download/riemann-hypothesis-exposition-article.pdf) · [Watch the film (4K, 8 min)](https://github.com/cadamcat/riemann-hypothesis-exposition/releases/download/v1.2.0/riemann-hypothesis-exposition-film-4k.mp4). The film describes version 1.2 of the article.

- Author: Yao Xu.
- Version: v1.3.0 (article); the film is that of v1.2.0.
- Date: 24 December 2026.
- Readers: graduate students and research mathematicians. §1 is written for a general reader.

## What the article covers

1. **Status (§3).** Four Lean developments, kept apart: the November tree (175,187 files, Lean v4.33.1); a shorter rewriting of it that proves the same five statements (`lsernau/grh-lean`, commit `72fead10`); the December release in its readable edition (Lean v4.34.1); and a shorter rewriting of the December proofs (`lsernau/abc-lean`, commit `6b1a33c1`, Lean v4.36.0), which proves Mathlib's `RiemannHypothesis` and the extended Riemann hypothesis in one tree. For each: what was checked, by whom, how. MathDB's evidence review, which records the Riemann hypothesis as solved on the strength of the November proof and notes that no settled conventional account of the proof exists yet. Exactly what we checked ourselves.
2. **The readable edition's proof of the extended Riemann hypothesis, step by step (§4).** Nine steps from the published statement down to an input bundle of five theorems, each with its Lean statement, a conventional explanation where we can give one, and a status label:
   - Hecke's functional equation, proved in the source;
   - the reduction to a zero-free continuation of (s − 1)ζ_K(s) to Re s > 1/2;
   - passage to a Galois closure, with primes weighted by their Frobenius classes;
   - a Landau-type criterion: a one-sided bound, with power saving, on Frobenius-weighted prime sums gives the zero-free half-plane;
   - the quantitative core, which proves that bound for every Galois number field from an "arithmetic Gaussian geometry" with an "Arakelov degree". We describe this core by its statements and say where we can give no conventional counterpart.

   **The core as the shorter rewriting states it (§4.2).** `abc-lean` carries the account further, in six stages, each labelled and cited at file and line:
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
5. **The developments compared (§13).** The readable edition is not the November tree under new names: its statement, toolchain and main line from the Galois-closure step down differ. Both trees prove the functional equation of the Dedekind zeta function, with the same normalizing function. No systematic comparison of the two sources' statements was made. Each rewriting is then set beside the proof it rewrites: `grh-lean` has the shape of the November main line, with between √x and 2√x theta lifts at scale x, as in the note; `abc-lean` is compared with project 14 in §4.2.

## Status of each part

Every mathematical claim in the article carries one of six labels:

- **classical**: a published theorem or standard fact, with a citation.
- **author's claim**: an author's own description: Alpöge's note for the November proof; the READMEs and file comments of the two rewritings for their own proofs. We know of no description of the December proofs by their authors.
- **proved in Lean, built and axiom-checked by us**: used for one lemma only, the bridge below.
- **stated in the Lean source (file:line)**: a location in one of the four sources. Proof bodies are discussed as written.
- **reported by the checker**: what a published verification record says was checked.
- **interpretation**: our reading. Declaration names are not evidence. Most names in the readable edition are machine-made labels.

**Verification status (§3).**
- *November tree.* The Lean FRO and the Mathlib Initiative certified the statement and the proof (21 November 2026). In Sutherland's verification record (https://math.mit.edu/~drew/grh/, last updated 27 November 2026, "All checks have finished") every check that reached a verdict accepted. Two checker builds bundled with Lean v4.36.0 (con-leche and con-ron) declined the export, which the record says is not a rejection, and the bundled lean4lean was not applicable. The accepting checks include an independent sandboxed rebuild that reproduces the export byte for byte, the Lean default and paranoid kernels, nanoda, con-leche and con-ron built from master, lean4lean and `lake comparator`.
- *Readable edition, project 14.* The verification record reports that every check of the target `ExtendedRiemannHypothesis` passes (https://math.mit.edu/~drew/alpoge-anon-claude/projects/14-l-function-zeros/, 16 December 2026).
- *Shorter rewritings.* `grh-lean`: every check of its record that reached a verdict passed; one comparator run on the readable edition was stopped for lack of memory, without a verdict (https://math.mit.edu/~drew/shortgrh/, 27 November 2026). `abc-lean`: "Every check passes: the 287 theorems are proved, with no axioms beyond propext, Quot.sound and Classical.choice", over a fixed list of 13 checks, and its README adds that "no person has read the proof in full". The same record proves the published `ExtendedRiemannHypothesis` from `abc-lean`'s theorem by a 13-line bridge, compiled with `abc-lean`'s Lean v4.36.0 and Mathlib `fc4f59e5` rather than the release's v4.34.1 and `d13f23b7`; the record compared the definitions under the two versions by reading, outside the verification (https://math.mit.edu/~drew/abc-lean/, 20 December 2026).
- *MathDB.* Its evidence review records the Riemann hypothesis as solved, on the strength of the November proof.
- *What we checked ourselves.* A text scan of the November tree, of project 14 and of both rewritings, and text indexes of all four. We started a build of the November tree but stopped it, and we built neither the edition nor the rewritings. We also proved, built and axiom-checked the bridge below.

What remains is the mathematical community's reading and explanation of the argument. The article explains; it does not referee.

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

A narrated film of about 8 minutes follows the outline of version 1.2 of the article: primes and zeros, what the November source states, the analytic half, the two halves of the proof, the author's idea, and where the check stood on 21 November 2026. It is attached to release v1.2.0 in 4K with burned-in subtitles. The subtitles and the narration text are in `film/`. The narration voice is synthesized with an OpenAI speech model. The film has not been updated for version 1.3.

## Quotations are generated, not typed

Every framed Lean statement in the article is extracted by `tools/leanquotes.py` from the source it is attributed to. The same script checks the article and fails, by name, when:

- a quotation differs from its source;
- a declaration name in the text does not exist in that source;
- a cited `file:line` does not start a declaration;
- the edition's checkout is not the cited git tree;
- a clone of a rewriting is not at the cited commit, or has a modified file;
- a citation key is undefined.

Four sources are checked, each with its own macros and index: the November tree, project 14 of the readable edition, `abc-lean` and `grh-lean`. `tools/control.py` plants an altered quotation, a wrong line number and a misspelled name for each source, a wrong expected commit for each rewriting, and an undefined citation key. It passes only if the check reports exactly those fifteen failures.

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
python3 -I control.py                           # "exactly the 15 planted failures"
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
- the status labels;
- the script-generated quotations, their check and its failing control;
- the comparison of the note's twenty items with the November source.

No new mathematics is claimed.

Prepared with the assistance of AI.

## Licence

The article text, figures, LaTeX source, film, subtitles and narration text are licensed under CC BY 4.0 (`LICENSE-CC-BY-4.0.txt`). The scripts in `tools/` and the bridge lemma in `bridge/` are licensed under Apache-2.0 (`LICENSE-APACHE-2.0.txt`). The files in `article/quotes/` are short excerpts quoted for commentary and are not covered by these licences: excerpts of the November source in `<name>.lean`; excerpts of the readable edition, which is under the Apache License 2.0, in `re-<name>.lean`; and excerpts of `abc-lean` and `grh-lean`, both under the Apache License 2.0 (see their `NOTICE` files), in `abc-<name>.lean` and `grh-<name>.lean`. No source is redistributed here.
