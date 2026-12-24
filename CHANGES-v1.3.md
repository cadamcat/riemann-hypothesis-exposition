# Changes in version 1.3.0 (24 December 2026)

Version 1.2.0 (21 November 2026) mapped the November source tree and reported its certification as of
21 November, 12:55 UTC. Since then:

- the verification record of the November tree finished all its checks (27 November);
- a shorter proof of the same statements appeared (25 November);
- 41 further statements were announced (7 December), and their proofs released (12 December) and
  published in a readable edition (16–19 December);
- MathDB's evidence review now records the Riemann hypothesis as solved. Its caveat is that no settled
  conventional account of the proof exists.

Version 1.3 supplies such an account for the readable edition's proof, as far as the Lean source allows,
and brings the status up to date. It also reads the two shorter rewritings, `lsernau/abc-lean` (of the
December proofs) and `lsernau/grh-lean` (of the November proof), as primary Lean sources; the section
"The shorter rewritings" below lists what that changed. The film is unchanged and describes version 1.2.

## The shorter rewritings (second round)

The first draft of v1.3 reported `grh-lean` and `abc-lean` from their verification records only. The
readable edition's README says that `abc-lean` "supersedes this edition as a place to read the proofs",
so this round reads both rewritings as primary Lean sources, at recorded commits, and uses `abc-lean` to
carry §4's account further. The reviewed draft's corrections are kept.

- **§4.2 The core as the shorter rewriting states it (new).** `abc-lean`'s proof of the Riemann
  hypothesis in six stages, each with script-quoted statements and labels:
  - A. the statements, including Mathlib's `RiemannHypothesis` proved inside the same tree;
  - B. the criterion: a one-sided bound with error √X log X for prime powers in every Frobenius class
    gives the extended Riemann hypothesis. Its top-level proof, read in full (the lemmas it applies,
    Landau's lemma among them, by statement), is explained conventionally (Bombieri's averaging and
    Landau's theorem). It does by Landau's theorem what we take Step 5(c) to do: this is consistent with
    our reading, but does not show how project 14 proves 5(c) (interpretation);
  - C. the ladder bound, whose case of two scales gives the one-sided bound;
  - D. the Castelnuovo–Severi inequality for primes: the rewriting's own reading (an analogue of
    D·D ≤ 2d₁d₂ in Weil's proof for curves) and ours (a one-sided inequality of the type of Weil's
    positivity criterion, with an error the size of the diagonal);
  - E. its proof, by one sum of heights bounded above by size and below by divisibility at the primes,
    from the statements and the rewriting's plan; our reading (size against divisibility, as in
    Liouville's inequality and Stepanov's method);
  - F. the inputs (adelic model, filtration cone, steps 1–5 and 6(a) of the rewriting, from which with
    step 7 its README derives the Riemann hypothesis), by statement and comment.
  - Table 6: the steps of project 14 beside their counterparts in `abc-lean`, with what we compared.
- **§4.3 What has no conventional counterpart (rewritten).** The strategy of the core now has a
  conventional description; the object it works on, the proofs of the two height bounds and the
  correspondence with project 14's four conditions do not.
- **§4.1, Step 7 and Step 8.** Point to §4.2. Step 8 now says that `abc-lean` describes its
  own core as an analogue of the Castelnuovo–Severi inequality in Weil's proof, proved by a height
  bounded in two ways; that we read the two bounds as size against divisibility, the shape of Stepanov's
  method (interpretation); and that we have not checked whether project 14's core does the same.
- **§3.** Four developments (Table 1 rebuilt); new §3.6 on `abc-lean` and its record (all 13 checks pass;
  40 statements of the release, `ExtendedRiemannHypothesis` among them, proved from its theorems by
  bridges compiled with its later Mathlib; its README's own words that no person has read the proof in
  full and that its comments and citations are not checked); §3.4 quotes `grh-lean`'s own status ("No mathematician has read it through"); §3.7 adds a text
  scan of both rewritings, with a control; the bridge paragraph notes that `abc-lean` proves Mathlib's
  statement in its own tree; summary updated.
- **§13.** Split into §13.1 (the November tree and project 14, unchanged) and §13.2 (new): `grh-lean`
  beside the November tree (its criterion, its one-sided bound, its main inequality, and between √x and
  2√x theta lifts, as in the note's item 8); `abc-lean` beside project 14 (by reference to §4.2); and what
  the two rewritings share (an outline of Landau's lemma and positivity; in our
  reading also the shape of size against divisibility, a phrase of `grh-lean`) and
  do not.
- **§1, §2, §14, Appendix A, abstract, README.** Updated for the four sources: the label "author's claim"
  now also covers the rewritings' READMEs and comments, which describe the rewritings' own proofs.
- **Bibliography.** New entries: abclean, grhlean, sutherland-abc, weil-curves.
- **Tools.**
  - `leanquotes.py` checks four sources. New macros `\alean`, `\aloc`, `\alocx`, `\alocs`, `\alocd`,
    `\aquote`, `\stal`, `\stalx`, `\stald`, `\staa`, `\staas` (and the same with `g` for `grh-lean`);
    new failure codes AQUOTE-, GQUOTE-DRIFT/-MISSING, ANAME, GNAME, ALOC, GLOC, ABC-COMMIT and GRH-COMMIT
    (a clone at another commit, or with a modified tracked file). Quotations from the rewritings also stop
    at a doc comment of the next declaration. Its output on the first two sources is unchanged.
  - `control.py` plants eight more faults: a drifted quotation, a wrong line and a misspelled name in each
    rewriting, and a wrong expected commit for each.
  - `scan.py` (new): the text scan of the rewritings, with a control that plants every pattern.
- **Why.** The rewriting's statements are about Mathlib's objects or about short definitions, and its
  files explain each step; it lets the account of the core go beyond statements by type. The rewritings
  are separate developments, so every claim names the one it is about.

## Title, abstract, version line

- **Title.** Now covers both Lean sources, each under its own name: "The Alpöge–Claude and
  Alpöge–Anonymous–Claude Lean proofs of the Riemann hypothesis: an annotated map, and the main line step
  by step".
- **Abstract.** Rewritten:
  - the two developments;
  - the status: every check that reached a verdict accepted, and two bundled checker builds declined
    the November export (not a rejection); MathDB records the problem as solved on the strength of the
    November proof, with its caveat;
  - what is new: the step-by-step account, and where it stops.
- **Version line.** "Version 1.3, 24 December 2026".
- **Why.** The v1.2 title and abstract spoke of one source and of a certification as of 21 November.

## Section labels and macros (main.tex)

- **Six status labels**, replacing four (§2):
  - classical;
  - author's claim;
  - proved in Lean, built and axiom-checked by us;
  - stated in the Lean source;
  - reported by the checker;
  - interpretation.

  The old \[Lean\] label meant "stated in the source; the proof is certified as reported". It is split
  into "stated in the Lean source" and "reported by the checker", so that a reader can tell a location
  from a verification claim.
- **The label "proved in Lean, built and axiom-checked by us".** It is used once, for the bridge lemma
  (§3.6). No claim about either source carries it, because we did not complete a build of either.
- **New macros for the readable edition**, checked against its own index:
  `\rlean`, `\rloc`, `\rlocx`, `\rlocs`, `\rquote`, `\strl`, `\strlx`.
- **Also added:** `\str` (reported by the checker), `\stus` (built by us), and a `step` environment.
- **`xurl`.** Long Lean paths now break at any character: 14 overfull lines remain, against 69 in v1.2.
- **Floats.** Tables and figures may go on float pages (`[htbp]`), and `placeins` with the `section`
  option keeps each one within its own section. Without this, the large status tables drifted to the end
  of the document.

## §1 For the general reader

- Adds the December statements and the readable edition.
- States that the mechanical question is settled, and that MathDB records the problem as solved on the
  strength of the November proof; its caveat concerns the November claim, and the account given here is
  of the December proof.
- Gives an outline of the December argument in plain terms.
- **Why.** v1.2 described one source and a check "certified" on 21 November.

## §2 What this article is

- **Objects.** Four sources read: the November tree; project 14 of the readable edition at `d4095ece`;
  `grh-lean` at `72fead10` (guide and top files); `abc-lean` at `6b1a33c1` (main line for Riemann).
- **Labels.** The six labels, with a warning that the edition's machine-made names are not
  descriptions.
- **Scope.** The extent of the new account.

## §3 Status (replaces §10 Verification status)

- **§3.1.** A table of the four Lean developments: source and size, toolchain, statements, record.
- **§3.2.** MathDB's record:
  - the status Solved;
  - the verification entry (method lean_kernel, 22 November);
  - the toolchain and the mirror of the November tree;
  - MathDB's own check;
  - the summary and the caveat, quoted.

  The cited news reports and the audit were not read.
- **§3.3.** The November tree:
  - the joint statement, condensed; its criteria table is kept;
  - the final verification record of 27 November, with all checks finished (table updated). New entries:
    - the sandboxed rebuild with a byte-identical export;
    - the Lean default and paranoid kernels;
    - Comparator v4.33.0, with the record's caveat (stub build step, the record's own compile of the
      challenge);
    - lake comparator;
    - con-ron --compare;
    - the one non-deterministic module;
    - the two checker builds bundled with Lean v4.36.0 that declined the export (not a rejection), and
      the bundled lean4lean, not applicable;
  - the five theorems, kept;
  - the arithmetic consequences, updated: Robin1984 at `5ce18bf3` and a third, cyclotomic consequence.
- **§3.4.** The shorter proof (`lsernau/grh-lean`), from its record and its README.
- **§3.5.** The December release and the readable edition:
  - the renaming, the edits (none in project 14) and the checks of project 14 (table);
  - the edition's name for the December proofs, and the attribution in its `NOTICE`;
  - the further theorems of project 14 that the edition states and checks: GRH for Artin
    L-functions, and their holomorphy;
  - the record's own scope remark;
  - the edition's notes on names and on a superseding rewriting.
  - **New finding:** an unconditional `valDual : RiemannHypothesis` in a file that no proof file
    imports. It was compiled, but it is not a checked target.
- **§3.6.** The shorter rewriting of the December proofs (`abc-lean`) and its record (see below).
- **§3.7.** What we checked ourselves, stated exactly:
  - the text scans of both sources;
  - the indexes;
  - the build of the November tree, started and stopped at about 37,000 modules, with no axiom check
    and no replay;
  - no build of the edition;
  - the bridge lemma (`bridge/ERHImpliesRH.lean`): built with Lean v4.34.1 and Mathlib d13f23b7, with
    standard axioms, and a failing control. The record's own bridge, from the same statement to the
    Formal Conjectures form of the extended Riemann hypothesis, is cited; it does not reach Mathlib's
    `RiemannHypothesis`.
- **§3.8.** Summary and context.
- **Why.**
  - The v1.2 table showed two checks still running.
  - The December proofs and MathDB's status were not covered.
  - A reader needs to know exactly what we checked ourselves, as distinct from what is reported.

## §4 The readable edition's proof of the extended Riemann hypothesis: the main line (new)

- **The nine steps:**
  1. the statement;
  2. Hecke's functional equation;
  3. reduction to a zero-free half-plane;
  4. Galois closure and Frobenius weights;
  5. the Landau-type criterion;
  6. truncation;
  7. the quantitative core;
  8. the input bundle;
  9. its suppliers.
- **Each step** gives the Lean statement (script-quoted), a conventional explanation where one exists,
  and labels. The text says how far we read each step's proof.
- **Our own computations, labelled interpretation:**
  - the closed form of the regularized logarithm;
  - the monotonicity of F;
  - the main term (4/|G|) log q;
  - the zero contribution;
  - the double-coset count.
- **Where the account stops.** It says explicitly where there is no conventional counterpart we can
  give (Steps 7–9). Step 7 says where its content lies: the four conditions hold for every Galois field
  without the step's hypothesis, which supplies only the existence of data.
- **Why.** This is the account MathDB's caveat asks for.

## §5 From the steps to the Lean declarations (new)

- Table 6: 65 declarations, each with file and line, all checked by script.
- Figure 1 (placed at the start of §4): the main line. Solid arrows mean that a proof applies a theorem, dashed ones that a theorem
  proves a hypothesis; the caption gives the places where the pieces are combined.
- The side route `valDual`.
- **Why.** A reader who wants to check a step needs the declarations that state and prove it.

## §§6–12 The November tree (formerly §§3–9)

- **Unchanged in content.** They are renumbered, and their labels now print "stated in the Lean
  source" and "author's claim". The dependency figure takes its statement number from `\ref`.
- **Remark table (§12).** Paths are now set with `\nolinkurl` so that they break.
- **Why.** What v1.2 said about the November tree is still right.

## §13 The developments compared (new)

- A side-by-side table.
- A shared piece: the November tree also proves the functional equation of the Dedekind zeta function,
  with the same normalizing function as Step 3. No systematic comparison of the two sources' statements
  was made, so the differences are stated for the main lines from the Galois closure down.
- Shared shape: one-sided power-saving bounds, positivity, slope-type inequalities.
- Differences: no automorphic or Galois-cohomology input on the December main line.
- **Why.** The earlier framing, that the readable edition re-releases the November proof, is not borne
  out by the sources. The article must keep them apart.

## §14 Sources and contributions (formerly §11)

- **Sources.** The new sources, the clean-room statement, and the changes since 1.2.0.

## Appendix A Method

- Index and cone figures for the edition. The cone's controls include one documented miss: a supplier
  reached through a projection.
- The two-source citation check, with its seven-fault control.
- The bridge lemma.

## Bibliography

- **New entries:** mathdb, sutherland-grh (final), sutherland-shortgrh, sutherland-edition,
  sutherland-p14, sutherland-further, sutherland-bridges, edition, edition-verification, edition-edits,
  alpostatements, hecke1917, neukirch,
  landau1903, chebotarev, lagarias-odlyzko, ingham, vonneumann, gaudron, schoenfeld.
- **Kept:** the entries of v1.0–1.2. They are still cited for earlier states of the record.

## Tools

- `index.py`: reads `public import` and `@[expose] public section` (module syntax of the readable
  edition). Its output on the November tree is byte-identical to before (decls, imports, files).
- `leanquotes.py`:
  - checks names, locations and quotations against the source they are attributed to, with new failure
    codes RNAME, RLOC, RQUOTE-DRIFT and RQUOTE-MISSING;
  - checks the edition's git tree (EDITION-TREE);
  - makes edition quote file names safe on case-insensitive file systems;
  - extends the FORBIDDEN path check.
- `control.py` (new): the failing control. It plants fifteen faults and requires exactly those fifteen
  failures, by name (seven in the first round; eight more for the rewritings, below).
- `edges.py`: `RH_OUT` and `RH_JOBS` environment variables, so that it also runs on the edition.
  Unchanged on the November tree.
- `bridge/` (new): `ERHImpliesRH.lean`, `lakefile.toml` and `lean-toolchain`.

## README

- Updated title, version and date. The film is now marked as describing v1.2.
- Updated coverage, labels, status, reproduction steps (both sources, the control, the bridge),
  sources and licence (the bridge is Apache-2.0; the edition's quoted excerpts are marked).
- The bridge section says how the lemma was checked (plain `lean` with a prebuilt Mathlib) and marks the
  Lake route as untested.
