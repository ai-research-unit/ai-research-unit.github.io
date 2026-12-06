# __Audit: Masullo, *The Music of the Primes*, against the Mathematical Corpus__

*Status of this file.* **A record of an audit, not a rewrite.** It states what was examined, what was found, what was verified numerically, and what was added to the corpus. No claim below is made unless the evidence is named.

## 1. The Object Audited

Manuscript: Alessandro Maria Masullo, *The Music of the Primes*, single PDF, about 940 pages, undated draft released 2026; author states the mathematics is complete and the exposition is not, the introduction is to be replaced, and "glitches here and there" are acknowledged (`mop_front.txt` lines 281–302).

Source of the audit: the extracted text `/tmp/mop_full.txt` (3,042,392 bytes, 16,722 lines), with `/tmp/mop_front.txt`, `/tmp/mop_intro.txt`, `/tmp/mop_ch13.txt`, `/tmp/mop_end.txt` as the section files, and the scripts in `/tmp/verify_mop/`.

Corpus: `/home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit/`, 2,647 Markdown files under `articles_maths/` (2,639 before the eight additions of §6), index `maths.md`.

## 2. Scope of the Examination

Read in full: front matter and acknowledgements, table of contents, §1.1–§1.7 (the strategy, the divisor sequence of §1.2.1, the letter to Sarnak), §12.5.1 (statement of the main theorem), §13.3 (the main theorems on the zeros), §14.1–§14.2 (multiplicities, positive characteristic, higher rank).

Read in part: §2–§11 by headings and by the passages cited below; the appendices A–E by table of contents only.

**Not read:** the proofs of Chapters 2–11 in detail; the appendices in detail; the bibliography in detail. Any statement below about those parts is a statement about their headings, not a verification of their content.

## 3. Findings

### 3.1 Blocking defects

**B1. The principal theorem has no statement.** Theorem 13.3.1.2 is titled "Divisor of L(s, χ)" and its body is empty: the three footnote markers read, in the source, "Correct statement.", "Insert statement.", "State and prove the Main Theorems, also explaining how to deduce them by approximation φ → e^{−s|log t|} as Re s > 1." (`mop_ch13.txt` lines 344–350). The application of the whole work — the divisor of the Hecke $L$-function and the multiplicity bound — is therefore **not written**, and no claim about the location of the zeros can be checked from this draft.

**B2. The reference at the point of invocation is dangling.** "Upon combining Theorem 13.3.1.1 and Theorem ??, we obtain the following:" (`mop_ch13.txt` line 343). The missing theorem is the one that would convert the trace identity into a statement about the divisor.

**B3. Placeholders counted in the full text.** "Theorem ??" occurs 3 times, "Lemma ??" 2, "Insert statement" 1, "Correct statement" 1. No occurrence of "TODO", "Proof omitted" or "unproved".

**B4. The introduction is declared non-final by its author** ("The introduction itself is unfinished and will be soon replaced by a proper one", `mop_front.txt` line 294). §1 is therefore a plan, not a report of results.

### 3.2 Mathematical issues

**M1. The multiplicity is truncated by definition.** Theorem 13.3.1.1 defines $N_{\mathrm{spec}}(c)=\min\{N(c),[F:\mathbb{Q}]\}$ (equation 13.3.1.1) and then sums $N_{\mathrm{spec}}$, not $N$. The truncation is a definition, so any "multiplicity bound" phrased in $N_{\mathrm{spec}}$ is a tautology for $N(c)>[F:\mathbb{Q}]$. The untruncated identity of Theorem 12.5.1.1 carries the true $N(c)$ (`mop_full.txt` §12.5.1). Consequence: a bound on $N(c)$ cannot be read off the truncated identity without an argument that the truncation is not active, and no such argument is present in the passages read.

**M2. The trace identity of §13.3 is conditional on an unverified codimension claim.** Theorem 13.3.1.1 assumes the moment-vanishing conditions (13.3.1.2) for $0\le k\le[F:\mathbb{Q}]-1$ and every $\chi$, and asserts that the admissible $\varphi$ form an "$[F:\mathbb{Q}]$-codimensional linear subspace $A\subset D(C_F)$". The codimension is asserted, not proved at the point of use; if $A$ were $\{0\}$ the identity would be vacuous.

**M3. Two statements share one name.** §13.3 says the trace formula is "established in Theorem 12.5.1.1" and then restates it as Theorem 13.3.1.1 with strictly more hypotheses (the moment conditions). The reader is given one name for two statements.

**M4. "Compatibility" with the Grand Simplicity Hypothesis is not evidence.** §14.1 states that the multiplicity bound "is compatible with expectations from Global Langlands and the Grand Simplicity Hypothesis". The Grand Simplicity Hypothesis is a conjecture; compatibility with it constrains nothing.

**M5. The positive-characteristic concession is correct in substance.** §14.2 states that the method does not adapt to global function fields and names the existence of maximal curves as the cause. That is right: the Hermitian curve over $\mathbb{F}_{q^{2}}$ has $L(X,T)=(1+qT)^{2g}$, a single zero of multiplicity $2g$ (verified below, V6), so the direct analogue of the Simplicity Hypothesis is false there, in the strongest possible way. The concession is therefore a defect of the method, not an error of the manuscript.

**M6. Generality is asserted but unverified.** The acknowledgements state the strategy as "all number fields, all unitary Hecke characters". With B1, the generality cannot be checked: the theorem that would state it is empty.

### 3.3 Presentation

**P1. Editorial instructions sit inside theorem environments** (B1). A referee cannot distinguish a placeholder from a proof obligation.

**P2. Notation collides between §1 and the number-theory articles.** §1 writes the additive character as $\psi$ and the test function as $f$; the corpus writes the additive character $Ξ_{\mathrm{wfn}}$ (fixed in *Adelic Analysis*) and reserves the lowercase Greek letters of the sector pair. A corpus article that adopted the manuscript's letters would break the notation conventions.

**P3. Display mathematics is broken in the extracted text** (sums, integrals and limits split across lines; `\sum` indices separated from their bodies). This is at least a property of the PDF text layer. Consequence for this audit: every formula was re-derived or recomputed, never transcribed.

### 3.4 What was found correct

**C1. The toy example of §1.2.8 is correct and is now proved in the corpus.** The quotient of the multiplicative half-line by the powers of $\gamma$ is the circle of length $\log\gamma$; the exponential system is its character system; the averaging operator has kernel the differences along the scaling; the Mellin transform carries the sequence to $0\to(1-\gamma^{-s})AS\to AS\to$ quotient $\to0$; the convolution operator is diagonal with eigenvalues the Mellin transform on the dual lattice; and the trace equals the sum of the kernel over the lattice by Poisson summation. All of it is in *Periodic Schauder Bases on Modulated Groups*, with the factor $\log\gamma$ that the manuscript's normalisation absorbs, and with the numerical checks of §4.

**C2. The divisor sequence of §1.2.1 is correct.** The exact sequence of a locally finite divisor, its $H^1$ vanishing on a Stein space, the jet map and the degree as the count of zeros in a box are standard and are now in *Divisor Exact Sequences of L-Functions*; the Euler factor $1-\gamma^{-s}$ of the toy example is its finite-place case.

**C3. The concession on positive characteristic is correct and sharp.** §14.2 blames maximal curves, and the Hermitian curve with $L=(1+qT)^{2g}$ is the sharpest instance; *Maximal Curves and the Simplicity Hypothesis over Function Fields* proves the sharpness.

**C4. Proposition 2.1.2.4 on the local Schwartz space is correct.** Finite-dimensional truncations, the finest locally convex topology, strict LF, nuclear and Montel, nuclear Fréchet dual, complemented subspaces: each assertion follows from the standard theory and is in *Nuclear LF-Spaces and Hardy–Sobolev Topologies*.

**C5. The geometric idea of Chapter 8 is correct.** Periodic orbits are fixed points of the group elements, the inertia groupoid is the right bookkeeping, and the diagonal smoothing of §12.1–§12.2 is exactly what localises the trace onto the fixed-point sets; *The Inertia Groupoid and the Orbifold Trace* states the discrete model.

## 4. Numerical and Symbolic Verification

Each item was recomputed from scratch in `/tmp/verify_mop/` with the repository's own interpreter (`.venv/bin/python`, `mpmath`, `sympy`). Nothing was taken from the manuscript.

| ID | Claim | Check | Result |
|---|---|---|---|
| V1 | $\vartheta_{\mathrm{thf}}(g)=\lvert g\rvert^{-1}\vartheta_{\mathrm{thf}}(g^{-1})$ for the Gaussian | series and quadrature, values at $g=1,2,4,10$ | equal to every printed digit |
| V2 | $\vartheta^{\times}_{\mathrm{thf},f}(g)=\lvert g\rvert^{-1}\vartheta^{\times}_{\mathrm{thf},\mathcal F[f]}(g^{-1})-f(0)+\lvert g\rvert^{-1}\mathcal F[f](0)$ | 100 points $g\in[0.2,10.1]$, 40-digit arithmetic, both sides computed independently | worst residual $6.9\cdot10^{-41}$ |
| V3 | $f(0)=\mathcal F[f](0)=0$ for $f=h$ | direct evaluation | both $0.0$ |
| V4 | Degree sums: $\sum_i[K_i:\mathbb{Q}]=\deg(\text{minimal polynomial})$ | 50 quadratic fields $\mathbb{Q}(\sqrt d)$ and the cubic field $\mathbb{Q}(2^{1/3})$, against 100 primes | 0 violations |
| V5 | SU(2) Weyl integration: total mass, character orthonormality | quadrature, 100 pairs $n,m\le13$ | mass $1$, worst deviation $7.1\cdot10^{-31}$ |
| V6 | Riemann–von Mangoldt $N(T)=\frac{T}{2\pi}\log\frac{T}{2\pi e}+\frac78+O(T^{-1})$ | first 100 ordinates $T_k$ against $k$ | $\max_k\lvert N(T_k)-k\rvert=0.998$; deviations $-0.551,-0.652,-0.707,-0.190$ at $k=1,10,50,100$ |
| V7 | Hermitian curve $y^{q}+y=x^{q+1}$: $N_1=q^{3}+1$ | brute-force counts over $\mathbb{F}_{4},\mathbb{F}_{16},\mathbb{F}_{64}$ and $\mathbb{F}_{9},\mathbb{F}_{81},\mathbb{F}_{729}$ | $9,9,81$ and $28,28,892$; the formula $N_n=q^{2n}+1-2g(-q)^{n}$ matches all six |
| V8 | $\log Z$ of the maximal elliptic curve reproduces the counts | series expansion of $\log\bigl((1+2T)^{2}/((1-T)(1-4T))\bigr)$ | $9,9,81,225,1089,3969$ for $n=1,\dots,6$ |
| V9 | Mellin transform and inversion | $M(\mathbf{1}_{[1,2]})(s)=(2^{s}-1)/s$; Bromwich inversion of $e^{-t}$ | worst relative $2.5\cdot10^{-26}$ and $6.2\cdot10^{-30}$ |
| V10 | toy trace formula: $\frac{1}{\log\gamma}\sum_mM(f)(z_m)=\sum_kf(\gamma^{k})$ | Gaussian in the log coordinate, $\gamma=2$, Mellin transform in closed form, 81 terms each side | both $2.557110387034755$, difference $3.9\cdot10^{-31}$ |
| V11 | Fourier series of a smooth function on $X_\gamma$ at the identity | $f(t)=e^{\sin(2\pi\log t/L)}$, partial sums for $M=2,4,8,16,32$ | deviations $5.4\cdot10^{-3}$, $4.5\cdot10^{-5}$, $5.5\cdot10^{-10}$, $1.2\cdot10^{-21}$, $1.6\cdot10^{-30}$; the constant term is $I_0(1)$ |
| V12 | Hermite expansion of $e^{-x^{2}}$ and its coefficient decay | coefficients by quadrature, partial sums on $[-3,3]$ | $a_0=1.08703=\pi^{-1/4}(2\pi/3)^{1/2}$; deviation $3.9\cdot10^{-9}$ at $N=30$; $\sup_{n\le40}\lvert a_n\rvert n^{k}=1.18,\ 29.2,\ 2.2\cdot10^{3}$ for $k=2,4,6$ |
| V13 | Burnside and the orbifold trace | orbit count by enumeration for $S_3$, $S_4$, $\mathbb{Z}/4$, $\mathbb{Z}/6$; the swap with the swap operator | orbits $1,1,1,1$ in every case; orbifold trace $1$ |

Three remarks on the scripts. One print statement in `v1b.py` evaluates the Fourier transform of $x^{2}e^{-\pi x^{2}}$ with a wrong normalisation; the identity check V2 does not use that statement, and the formula it prints is wrong while the residual is right. Two runs (`v3b.py`, `v3c.py`) reported violations of the degree sum because their field data were wrong; `v3d.py` corrects the data and reports none. A first pass over the archimedean zeta integral integrated over $(0,\infty)$ only, which returns half the value; with the two halves, $2\int_0^\infty e^{-\pi x^{2}}x^{s-1}dx=\pi^{-s/2}\Gamma(s/2)$ to $2.3\cdot10^{-31}$ relative, so the identity $Z(\digamma_{\mathrm{sch}},\lvert\cdot\rvert^{s})=\pi^{-s/2}\Gamma(s/2)\zeta(s)$ of *Adelic Analysis* and of the new article is correct as written with the measure $d^{\times}x=dx/\lvert x\rvert$ on $\mathbb{R}^{\times}$, and the earlier remark in this audit that it held only up to a convention was wrong.

Verdict of the verification (V1–V9 on the manuscript, V10–V13 on the models of the new articles): every claim of the manuscript that was in testable form **passed**. No numerical or symbolic contradiction with the manuscript was found. The audit found no error of computation; it found a missing statement (B1) and two definitional issues (M1, M2).

## 5. Corpus Coverage, Before and After

The manuscript's subjects were mapped to the corpus (`maths.md`, 2,647 Markdown files). The mapping:

| Manuscript | Corpus before | Corpus after |
|---|---|---|
| §1.1, ch. 2 adelic θ-functions and their functional equation | *Adelic Analysis* (Tate's thesis) only | new: *Adelic Theta Functions and Their Functional Equation* |
| ch. 3, ch. 7 idelic zeta functions, poles and polar multiplicities (Thm 7.1.3.2) | *Zeta Functions*, *L-Functions* | new: *Idelic Zeta Functions and the Mellin Transform* |
| §1.2.1 divisor exact sequence of an $L$-function | *Positivity and the Explicit Formula* (partial) | new: *Divisor Exact Sequences of L-Functions* |
| ch. 8, ch. 12 orbital integrals and the geometric side | none | new: *Orbital Integrals and the Geometric Side of a Trace Formula* |
| §14.2 maximal curves, positive characteristic | none | new: *Maximal Curves and the Simplicity Hypothesis over Function Fields* |
| ch. 4 periodic Schauder bases on modulated groups | only the Schauder fixed-point theorem | new: *Periodic Schauder Bases on Modulated Groups*, the toy example of §1.2.8 proved in full |
| ch. 5, §9, §10.1 nuclear LF-spaces, Hardy–Sobolev topologies on θ-spaces | *Nuclear Spaces*, *Sobolev Spaces* (partial) | new: *Nuclear LF-Spaces and Hardy–Sobolev Topologies*, with Proposition 2.1.2.4 and the Paley–Wiener levels |
| ch. 8 periodic orbits and fixed points of the adelic action | none | new: *The Inertia Groupoid and the Orbifold Trace*, discrete model with the diagonal-smoothing mechanism of §12.1–§12.2 |
| ch. 10 spectral side of the trace formula | *Positivity and the Explicit Formula* (partial) | closed in the toy case by *Periodic Schauder Bases on Modulated Groups*; the adelic side **gap** |
| ch. 11 shell structure | none | **gap**: the degeneration $\mathbf{1}_{\mathcal{O}_v}\to\mathbf{1}_{\mathcal{O}_v^{\times}}$ depends on the unaudited convergence lemmas 11.1.1.1–11.1.1.2 |
| ch. 12 geometric side, proof of Theorem 12.5.1.1 | none | **gap**: about 100 pages; only its structural principle (fixed-point localisation) is covered |
| appendix E topological stacks | none | new: *The Inertia Groupoid and the Orbifold Trace* |
| appendix A–D background | covered (*Algebraic Number Theory*, *Analytic Number Theory*, *Topological Vector Spaces*, *Schwartz–Bruhat Functions*) | covered |

The five gaps at chs. 4, 5, 8, 10–12, and appendix E are deliberate: each depends on a theorem whose statement is missing (B1) or on a proof that was not audited (M2, M3). Writing an article from a heading would have put unverified mathematics into the corpus.

## 6. Changes Made

Eight articles were written, in the corpus's notation, each with the manuscript's section named and with the verification it rests on, and `maths.md` was edited to index them at their subjects:

1. `articles_maths/adelic-theta-functions-and-their-functional-equation.md`
2. `articles_maths/idelic-zeta-functions-and-the-mellin-transform.md`
3. `articles_maths/divisor-exact-sequences-of-l-functions.md`
4. `articles_maths/orbital-integrals-and-the-geometric-side-of-a-trace-formula.md`
5. `articles_maths/maximal-curves-and-the-simplicity-hypothesis-over-function-fields.md`
6. `articles_maths/periodic-schauder-bases-on-modulated-groups.md`
7. `articles_maths/nuclear-lf-spaces-and-hardy-sobolev-topologies.md`
8. `articles_maths/the-inertia-groupoid-and-the-orbifold-trace.md`

Each is an entry of `maths.md`, placed at its subject: the first two after *Adelic Analysis*, the third after *L-Functions*, the fourth after *Multiplication Operators on an L-Function*, the fifth after *The Riemann Hypothesis*, the sixth and seventh after *Nuclear Spaces*, the eighth after *Groupoids with an Involution*.

The only other file written is this audit. No `AGENT`/`AGENTS` file was created or edited by this session.

## 7. Residual Risk

1. **The audit cannot certify the mathematics of the manuscript**, only the parts in testable form (§4) and the parts written in full (§3). With Theorem 13.3.1.2 empty, the work's central assertion is untested, and a later draft may change every statement in §13.
2. **Three findings are about the text, not the mathematics**: B1–B4 may be artefacts of the draft released under time pressure, which the author says he was still writing.
3. **M1 and M2 are findings about the written statements**, and would remain findings even if the intended proofs exist: a definition cannot carry a bound, and an asserted codimension needs a proof.
4. **The eight new articles are independent of the manuscript's unverified machinery**: they are proved from standard sources (Weil, Ihara, Stichtenoth, Cartan's theorem B, Tate, Grothendieck, Lidskii, Burnside) and cite the manuscript only for the statement of a problem and for its own definitions.
5. **The articles for chs. 4, 5, 8, 9 and appendix E are models, not the manuscript's theorems.** They prove the standard mathematics in the standard setting — the circle, the Schwartz space of the line and of a local field, Sobolev and Paley–Wiener scales, a finite group acting on a finite set — and they say so. The adelic versions of Chapters 10–12 remain unproved in the corpus, and the shell structure of Chapter 11 remains uncovered because its convergence lemmas were not audited.
