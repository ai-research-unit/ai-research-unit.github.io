# __Audit: The Music of the Primes, a Manuscript by Alessandro Maria Masullo__

*Status of this file.* Audit only. No article of the corpus was modified, and none was read with the intent to modify it. The manuscript is a 940-page research monograph in the folder `~/Documents/Material/Doc/`, dated 20 November 2026. Pages cited below are the printed page numbers, which coincide with the PDF page index.

*What the file is for.* It records what the manuscript proves, what it claims and does not prove, and which of its objects the corpus can absorb. It gives the author the shortest list of what stands between the manuscript and a statement of its own main theorem.

**The reader's contract, in five lines.**

1. The manuscript is a research monograph with its own machinery, not a textbook and not a survey. It is not Marcus du Sautoy's book of the same name, and it does not cite it.
2. Its main object is a trace formula on the idele class group $C_F$, stated and proved in Chapter 12, page 519.
3. Its main application is the location of the zeros of Hecke $L$-functions. Chapter 13 is two pages long, and the theorem that carries the application is an empty box on page 522.
4. Nothing in the corpus may assert the Grand Riemann Hypothesis on the strength of this manuscript. The manuscript itself does not yet state the theorem it needs.
5. What the corpus can take is the five objects of the method — adelic theta functions, idelic zeta functions, orbital integrals, the Connes and Deninger programs, orbital bases — and not the conclusion.

## Introduction

**The verdict.** The manuscript is serious and its diagnosis of the literature is accurate. The trace formula of Chapter 12 is a real calculation with a stated theorem and a printed proof. The application that the title promises is absent. Chapter 13 announces the deduction of the location of the zeros from the trace formula, and the theorem that would carry it is a placeholder: *Theorem 13.3.1.2 (Divisor of $L(s,\chi)$)*, followed by the words "Insert statement", with the authorial notes "Correct statement" and "State and prove the Main Theorems" in the footnotes.

**The claim that is asserted in words.** Page 528 states the content that the empty theorem was to carry: "if $\rho\in\mathbb{C}$ is a non-trivial zero of $L(s,\chi)$, then $\rho\in 1/2+i\mathbb{R}$, and if, in addition, $\rho\notin\mathbb{R}$, i.e. $\rho\neq 1/2$, then $N(\rho)\leq[F:\mathbb{Q}]$." That is the Grand Riemann Hypothesis for Hecke $L$-functions over every number field, together with a multiplicity bound. It is asserted in a subsection whose own footnote reads "Correct this subsection", and it is attributed to a theorem that does not exist, through a criterion that the introduction says is never used.

**The acknowledgements are candid and the audit confirms them in the direction that hurts.** The author writes that "the math is complete, and only filling in some writing remains". The census of §4 below does not support the first clause for Chapter 13. It supports it for Chapters 1–12 and for the appendices, where the notes that remain are local repairs rather than missing arguments.

**One sentence.** A twelve-year programme with a written core, a written appendix of 400 pages, and a two-page hole exactly where the theorem would be.

## 1. What was read, and what was not

| part | pages | how it was read |
|---|---|---|
| front matter, contents, acknowledgement, notation | 1–10 | in full |
| Chapter 1, Introduction | 11–56 | in full |
| Chapters 2–11 | 57–496 | headings, statements, and the passages that the introduction cites |
| Chapter 12, the trace formula | 497–520 | in full |
| Chapters 13 and 14 | 521–536 | in full |
| Appendices A–E | 537–932 | headings and the parts cited by Chapters 1, 13 and 14 |
| Bibliography | 933–940 | spot check |

Not verified: the 900 pages of proof. No estimate is offered on whether the analytic estimates close. This audit judges the statements, the cross-references, and the parts of the argument that the introduction advertises as the route to the zeros.

## 2. The gap that decides the paper

**Chapter 13 has three sections and no content of its own.** The three headings are printed on page 521 with their page numbers (522, 522, 522), then repeated on page 522 with no text between them except a two-sentence preamble. §13.1 "Recollections on the Explicit Formulas" and §13.2 "Holomorphic families of test functions" are headings with nothing under them.

**Two of the three sections have their material already written elsewhere in the same document.** This is the useful part of the finding, because it converts a hole into a move.

| section | material exists at | state |
|---|---|---|
| §13.1 Recollections on the Explicit Formulas | Theorem B.4.2.2, page 616, with a proof | written, with a character, and correct in shape |
| §13.2 Holomorphic families of test functions | §1.4.2 and §1.4.3, pages 28–29, the family $\varphi_{h,\varepsilon,z}$ and Montel's theorem | written |
| §13.3 Main Theorems on the location of the zeros | nowhere | the actual open work |

**The one place where a zero-sum identity is written with a character is the appendix.** Theorem B.4.2.2 (page 616) is the classical explicit formula for Hecke $L$-functions, $\chi\in\widehat{C}_F$ present on both sides, and its proof assembles the local computations of §B.4.1 and §B.4.2. That theorem is the tool. It is never applied to the zeros in the body of the paper.

**What is missing is therefore not the machinery but the passage from the trace formula of Chapter 12 to the explicit formula of Appendix B, and then to the zeros.** The author states in §1.4.5 (pages 29–30) that this passage yields "$L'_f(s+1/2,\chi)/L_f(s+1/2,\chi)$ holomorphic over $\mathbb{C}^{>0}\setminus\{1/2\}$", and hence "no zeros over $\mathbb{C}^{>1/2}$". That passage is the whole proof of the main theorem as it currently exists. It is one paragraph long, and it lives in the introduction.

## 3. Defects in the statements, verified

### 3.1. Theorem 12.5.1.1 has no character

The trace formula is stated on page 519 as: "Let $F$ be a number field. Let $\varphi\in\mathcal{D}(C_F)$ be a test function satisfying $\varphi(C_F^1)=0$. Then the following identity holds", with a left side that sums over the places of $F$ and a right side that reads
$$
M(\varphi)(|\cdot|^{1/2})+M(\varphi)(|\cdot|^{-1/2})-\sum_{c,I}N(c)M(\varphi)\bigl(c|\cdot|^{-1/2}\bigr),
$$
where $c$ "varies over the zeros of the Hecke $L$-function $c\mapsto L(c)$".

Neither side names a character. The proof on page 520 does: it takes $S$ containing "the places at which the character $\chi\in\widehat{C}_F$ is ramified", and it arranges $S$ depending on $\varphi$ and on $\chi$. The theorem quantifies over $F$ and $\varphi$ only, and its sum runs over the zeros of "the Hecke $L$-function", a phrase the statement never ties to a character. As printed, two different Hecke $L$-functions would be forced to have equal weighted zero sums against every admissible $\varphi$, which is false.

The repair is one line and it is not a mathematical issue: insert $\chi\in\widehat{C}_F$ in the statement, write $L(c,\chi)$ in the sum, and write $S=S(\varphi,\chi)$ in the proof. The same repair must be applied to the hypothesis of Theorem 13.3.1.1, and to the phrase "all unitary Hecke characters" in the acknowledgements, which does not match the "arbitrary continuous character" of the body.

### 3.2. Theorem 13.3.1.1 assumes the conclusion

On page 522 the zero sum is restricted to the critical line before any theorem about it has been proved:
$$
\sum_{c\in\Omega(C_F):\,L(c)=0,\,\sigma(c)=1/2}N_{\mathrm{spec}}(c)\int_{C_F}\varphi(g)\,c(g)\,|g|_F^{-1/2}\,d\mu(g).
$$
Two things are wrong with the printed statement, and they are independent.

First, the restriction $\sigma(c)=1/2$ is the conclusion. The trace formula of §1.2.1 sums over the zeros in a vertical strip $c\in C_I$ with $I=[-a,a]$, and the paragraph §1.4.8 (page 31) makes the point of the whole method that $a$ is arbitrary and as small as one pleases. A deduction may pass from the strip to the line only at the end, by letting $a\to0$. Putting $\sigma(c)=1/2$ into the hypothesis of the step that is supposed to establish it is the one error that would make the paper vacuous, and it is visible on the page.

Second, the quantifier over $\chi$ contradicts the codimension claim in the same theorem. Condition (13.3.1.2) is imposed "for all $\chi\in\widehat{C}_F$", and the conclusion then speaks of "the $[F:\mathbb{Q}]$-codimensional linear subspace $A\subset\mathcal{D}(C_F)$ defined by the vanishing conditions from (13.3.1.2)". For a fixed $\chi$, the vanishing of the $\chi$-isotypic coefficient and of its first $[F:\mathbb{Q}]-1$ derivatives is $[F:\mathbb{Q}]$ conditions, and the codimension is right. For all $\chi$ at once it is not. The statement must fix $\chi$, and then say so.

### 3.3. The truncated multiplicity is a definition, and the bound is the theorem

Theorem 13.3.1.1 defines $N_{\mathrm{spec}}(c):=\min\{N(c),[F:\mathbb{Q}]\}$ and uses it in the sum. A definition cannot be false, so the identity survives even if the bound fails. But the spectral side of the trace formula carries $N(c)$ and not $\min\{N(c),[F:\mathbb{Q}]\}$, by the author's own account in §1.2.1 (pages 13–14), where the trace is "$\sum N(\rho)M(\varphi)(\rho-1/2)$" with $N$ the multiplicity. The replacement of $N$ by $N_{\mathrm{spec}}$ is therefore a loss of information, and it is legitimate only after $N(c)\leq[F:\mathbb{Q}]$ has been proved. That bound is exactly what page 528 attributes to the empty Theorem 13.3.1.2.

### 3.4. The contradiction on Weil's criterion

The introduction says the criterion is not used, at length and with a reason. §1.4.6 is titled "Weil's Positivity Criterion is not used" (page 30), and §1.7.2 repeats it (page 35): "The only $\varphi$ of this form that satisfies (1.7.2.1) is identically zero."

Chapter 14 says the main theorem follows from it. Page 528: "Theorem 13.3.1.2, a consequence of the Trace Formula combined with the Positivity Criterion (in its form from Theorem ??)". Page 533 says the same while explaining why the bound is not sharp.

The phrase occurs five times in 940 pages: three times in the two introductory passages that deny its use, twice in Chapter 14 where it is invoked. No statement of it appears under that name anywhere in the body or in Appendix B. So the reference "Theorem ??" points at nothing, and the two halves of the manuscript disagree about whether the central step uses positivity.

One of the two must go. If positivity is used, §1.4.6 and the second bullet of §1.7.2 are wrong, and the paper's central novelty claim — that the zeros are reached without positivity, as Deligne reached the Weil conjectures without the positivity of the intersection pairing — is wrong with them. If positivity is not used, the proof on page 528 must be rewritten, and the phrase "Positivity Criterion of Weil, in its form of Theorem ??" on page 533 must be deleted.

### 3.5. Points to check, not defects

Three passages carry the weight of the deduction and are stated in one sentence each. They are listed as questions, because the 900 pages were not verified.

1. **The passage from the admissible class to the family $\varphi_s$.** The formula holds for $\varphi$ with $\varphi(C_F^1)=0$; the family that produces $L'/L$ is not of this kind, since the text assigns it a nonzero value at the identity. §1.4.6 (page 30) says the family is approximated by admissible functions. Whether the spectral side converges along that approximation without prior control of the zeros is the question, and the answer must not use the conclusion.
2. **The step from the strip to the line.** §1.4.8 (page 31) argues that the point evaluations $\delta_z$ do not extend to $W_I^{s,2}(C_F)$ unless $z\in C_{[-a,a]}$, and that the spectral side therefore sees only the zeros of the strip. That is the mechanism by which $a$ can shrink. It is stated, not proved, in the introduction.
3. **The uniformity in $\chi$.** §1.4.7 (page 31) uses "a sequence of ordinates $\{T_k\}$" on which $1/L_f$ is polynomial, obtained "by means of analogs of arguments of Titchmarsh". For a fixed $\chi$ this is classical. Whether the sequence, and the constants, are uniform over the characters that Theorem 13.3.1.1 quantifies over is not addressed.

## 4. Census of authorial notes

| note | occurrences | pages |
|---|---|---|
| unresolved `??` | 17 | 33, 69, 88, 178, 234, 522, 528, 533, 626, 723, 776, 897, 908 |
| `Return here` | 30 | 25 pages between 199 and 515 |
| `Insert statement`, `Correct statement`, `State and prove the Main Theorems` | 3 | 522 |
| `Correct this subsection` | 1 | 528 |
| notes addressed to Brian Conrad | 6 | 536, 559, 616 (twice), 619, 633 |
| `perhaps omit this mention if ...` | 1 | 587 |

**How to read the table.** The `Return here` notes concentrate in Chapters 4–12 and cluster in the two chapters that produce the trace formula (435–438, 475–483, 514–515). That is where a calculation is being reassembled, and it is consistent with the author's description of a text in a polishing pass.

**The notes that matter are the five on pages 522, 528 and 533.** They are not repairs. They mark the place where a theorem should stand.

**Chapter 14 is carried by the missing theorem.** The label "Theorem 13.3.1.2" is printed on nine pages: 522, 524, 526, 528, 530, 531, 532, 533 and 535. Fourteen pages of complements — the multiplicity bound, the comparison with Global Langlands and the Grand Simplicity Hypothesis, the CM examples on central zeros, the higher-rank section — rest on a statement that is not there.

**One structural remark, not an error.** §1.8, "A view from the sky", repeats the argument of §1.2–§1.4 in condensed form. The repetition is by design, since §1.7 and §1.8 are presented as excerpts from a letter to Peter Sarnak, and the author says the introduction will be replaced. A reader should take §1.2–§1.4 as the argument and §1.8 as its summary.

## 5. What is present, and what it is worth

**The trace formula.** Pages 497–520 contain a statement (Theorem 12.5.1.1) and a printed proof that reduces the global trace to the $S$-local calculation, computes the kernel by Pettis integration, and evaluates the diagonal. Whatever the fate of Chapter 13, this is the part of the manuscript that other people will read, and it is the part the corpus can describe.

**The structure theorems.** Chapters 5–7 contain five structure theorems for the spaces of adelic theta functions and idelic zeta functions, a Čech sequence, a nuclearity statement (§7.4) and a co-primality statement (§7.5). These are the technical spine, and they are the reason the manuscript needs 400 pages of functional analysis.

**The appendices.** Appendix A (topology of $\mathbb{A}_F$, orbital structures, Haar measures, the $S$-unit theorem by lattice counting, the idelic maximal theorem) and Appendix B (convexity, the asymptotic Cauchy and residue theorems, the explicit formulas, recurrence and equidistribution, zero-free regions, partial Euler products) are usable on their own. Appendix B.4 and B.6 are the best short account of the analytic inputs that the corpus names but does not develop.

**A statement about content, not quality.** The manuscript asserts the location of the zeros twice, in prose, on page 30 and on page 528, and proves it nowhere. Every other statement about the zeros in the document is either an input, classical and cited (Appendix B), or an expectation, correctly labelled as a conjecture (Conjectures 14.1.2.1 and 14.1.2.2).

## 6. Coverage of the corpus against the manuscript

The corpus has the ambient material and none of the specific objects. The table is the result of searching `articles_maths` and the menu `maths.md` for each object.

| object of the manuscript | corpus article | verdict |
|---|---|---|
| adeles, ideles, restricted product, idele class group | `adeles-and-ideles.md` | covered, topology only; the analysis is explicitly deferred |
| Haar measure, Tamagawa, additive Fourier transform, Poisson summation | `adelic-analysis.md` | covered |
| Tate's thesis, local and global zeta integrals, functional equation | `adelic-analysis.md` | covered |
| Schwartz–Bruhat functions | one paragraph in `adelic-analysis.md` | mentioned, not an article |
| Hecke characters, conductors, orthogonality | `conjugate-orthogonality-and-the-hecke-characters.md` | covered |
| Hecke and Artin $L$-functions, functional equation | `l-functions.md` | covered |
| explicit formula, Weil distribution, positivity | `positivity-and-the-explicit-formula.md` | covered |
| Selberg's trace formula | one paragraph in `automorphic-forms.md`, "the details are not developed" | stated only |
| nuclear spaces, kernel theorem | `nuclear-spaces.md`, `involutive-nuclear-spaces.md` | covered |
| Sobolev spaces | `sobolev-spaces-and-weak-solutions.md` | covered, no Hardy–Sobolev |
| Connes' noncommutative geometry | `spectral-triples-and-noncommutative-geometry.md` | the geometry, not the trace formula |
| adelic theta functions | none | **absent** |
| idelic Mellin transform, idelic zeta functions, poles and multiplicities | none | **absent** |
| orbital integrals, the geometric side of a trace formula | none | **absent** |
| Connes' 1998 $S$-local trace formula and the spectral realization of the zeros | none | **absent** |
| Deninger's foliated cohomology and the zeta function | none | **absent** |
| Schauder and Markushevich bases, orbital bases | none | **absent** |
| Hardy–Sobolev spaces $W_I^{s,2}$ | none | **absent** |
| the divisor exact sequence of an $L$-function | none | **absent** |
| multiplicity of zeros, Grand Simplicity Hypothesis | none | **absent** |
| maximal curves and the failure of simplicity over function fields | none | **absent** |

The gap is coherent, and the corpus has already drawn the line. `adelic-analysis.md` says of the arithmetic consequences of a zeta or $L$-function — "its Euler product, its analytic continuation, its zeros, its special values" — that they "belong to the arithmetic theory", and that "the statements about the Riemann hypothesis are not treated here". Every absent object sits past that line, in the arithmetic of the idele class group that no article of the corpus owns.

## 7. Suggested strategy for the author

In this order. The first four are mechanical and should take days. The fifth is the paper.

1. **Insert $\chi$ into Theorem 12.5.1.1, and $S=S(\varphi,\chi)$ into its proof.** Page 519. One line each.
2. **Move, do not write, §13.1 and §13.2.** Take Theorem B.4.2.2 from page 616 into §13.1, and §1.4.2 with §1.4.3 into §13.2. Two of the three empty sections close without new mathematics.
3. **State Theorem 13.3.1.2 with its own hypothesis.** It must quantify over a fixed $\chi$, over $\varphi\in\mathcal{D}(C_F)$ with $\varphi(C_F^1)=0$, and it must conclude a divisor identity on $\Omega(C_F)$ with the untruncated $N$, not the truncated $N_{\mathrm{spec}}$.
4. **Fix the strip in Theorem 13.3.1.1.** Replace $\sigma(c)=1/2$ by $c\in C_I$ and let $a\to0$ at the end. Put the quantifier over $\chi$ right.
5. **Decide about positivity, and make the rest of the document agree.** Either the criterion is used, in which case §1.4.6 and the corresponding bullet of §1.7.2 must be rewritten and the Deligne comparison of §1.4.6 withdrawn, or it is not used, in which case page 528 and page 533 must be rewritten and "Theorem ??" deleted. The two passages cannot both stand.
6. **Write the passage between the trace formula and the explicit formula as a proof.** The material is §1.4.2–§1.4.5 and Theorem B.4.2.2. The work is the passage from the admissible class to $\varphi_s$, and the uniformity in $\chi$ of §1.4.7.
7. **Clear the five notes on pages 522, 528 and 533 last.** They are the honest marker of where the paper ends.

A reasonable external reader will accept items 1–4 as typographical, item 5 as a decision, and item 6 as the remaining theorem. The present text invites the opposite reading: that a two-page chapter with an empty box is a formatting problem. It is not.

## 8. Suggested strategy for the corpus

The corpus should describe the objects and never the conclusion. Eleven articles, in the order in which they can be written without waiting for the author's Chapter 13. The file names below are free.

**Tier one, the three objects the corpus lacks and that the manuscript defines.**

1. `adelic-theta-functions-and-their-functional-equation.md`. The theta function $\Phi_F(f)(g)=\sum_{\xi\in F^\times}f(\xi g)$, convergence, the decay statement of §1.1.4, theta inversion from Poisson summation, and the relation to $L$-functions. Links from `adelic-analysis.md` and `adeles-and-ideles.md`.
2. `idelic-zeta-functions-and-the-mellin-transform.md`. The Mellin transform on $C_F$ and on $\Omega(C_F)$, the Riemann surface of continuous quasi-characters, poles and polar multiplicities (§3.1–§3.3, §7.1–§7.2). Links from `zeta-functions.md` and `conjugate-orthogonality-and-the-hecke-characters.md`.
3. `orbital-integrals-and-the-geometric-side-of-a-trace-formula.md`. The orbital integral $O_\gamma(f)$, the geometric expansion, the diagonal and the elliptic terms, periodic orbits and fixed points. This is the article that `automorphic-forms.md` promises and does not deliver in its one-paragraph statement of Selberg. Links from `automorphic-forms.md` and `harmonic-analysis-on-groups.md`.

**Tier two, the two programs the manuscript positions itself against.**

4. `connes-trace-formula-and-the-spectral-realization-of-the-zeros.md`. Connes' 1998 $S$-local trace formula, the absorption spectrum of the scaling action on the adele class space, and the statement that the zeros are an absorption spectrum. Keep the corpus's line: this is a reformulation, not a proof. Links from `spectral-triples-and-noncommutative-geometry.md` and `positivity-and-the-explicit-formula.md`.
5. `deningers-foliated-cohomology-and-the-zeta-function.md`. The foliated space, the action of $\mathbb{R}$ by the logarithm of the norm, the conjectured trace formula and the identification of the zeros with an essential spectrum. Labelled as a conjecture throughout. Links from `zeta-functions.md`.

**Tier three, the functional analysis, held to one article each and kept concrete.**

6. `schauder-and-markushevich-bases-in-nuclear-frechet-spaces.md`. Bases, the approximation property, the difference between a Schauder basis and a Markushevich basis, and orbital bases as the manuscript's application. Links from `nuclear-spaces.md`.
7. `hardy-sobolev-spaces-and-paley-wiener-conditions.md`. The spaces $W_I^{s,2}(G)$, the edge-of-strip norm of §1.1.3, and the Paley–Wiener condition. Optional; write it only if article 6 needs the example.

**Tier four, the four ideas that survive independently of whether Chapter 13 is ever repaired.**

8. `divisor-exact-sequences-of-l-functions.md`. The exact sequence $0\to\mathcal{O}_X(-D)\to\mathcal{O}_X\to\mathcal{O}_D\to0$ for $X=\mathbb{C}$ and $D=\operatorname{div}L$, the matching adelic sequence $0\to|\cdot|^{1/2}H_{0,\mathrm{cont}}\to\mathcal{S}_E(C_F)\to H_F\to0$, and the Mellin transform as the map that turns one into the other. This is the cleanest idea in the manuscript and the corpus should have it. Links from `zeta-functions.md` and `adelic-analysis.md`.
9. `holomorphic-families-of-test-functions-and-the-logarithmic-derivative.md`. The family $\varphi_{h,\varepsilon,z}$, Montel's theorem applied to the trace as a function of $z$, and the extraction of $L'/L$. State the mechanism and say what it would prove if the spectral side were controlled.
10. `multiplicity-of-the-zeros-of-hecke-l-functions-and-the-grand-simplicity-hypothesis.md`. What is known unconditionally, what Global Langlands and the Grand Simplicity Hypothesis predict, the $[F:\mathbb{Q}]$ bound of page 528 stated as a *conjecture with its motivation*, and the CM examples in which the central zero exceeds it. Links from `l-functions.md` and `positivity-and-the-explicit-formula.md`.

**One more, and it is the most attractive to a general reader.**

11. `maximal-curves-and-the-simplicity-hypothesis-over-function-fields.md`. The last part of Chapter 14 argues that the method does not adapt to global function fields of positive characteristic, and why the failure is expected: maximal curves produce high-multiplicity zeros, so the function-field analogue of simplicity is false. That is a statement of fact about a known phenomenon, and it is independent of everything above.

**Two editorial rules for all eleven.**

- No corpus article may state that the zeros lie on the critical line, or that the multiplicity is bounded, except as a conjecture attributed to the place where it is conjectured.
- Every article in tiers one to four that describes the trace formula must attribute it to Theorem 12.5.1.1 of the manuscript, and must reproduce the hypothesis $\varphi(C_F^1)=0$, because the formula is false without it and the corpus would otherwise inherit a false generality.

## 9. What this audit does not claim

It does not claim that the trace formula of Chapter 12 is wrong. It does not claim that the strategy fails. It does not claim that the author cannot close Chapter 13; the material for two of its three sections is already written, and the third is a definite mathematical task rather than a vague one.

It claims four things, all of them checkable on the page: that the theorem the title promises is not stated; that the trace formula as printed omits the character that its own proof uses; that the step from the strip to the critical line is taken before it is earned; and that the document contains two contradictory statements about whether Weil's positivity is used, one of which must be deleted.

## Summary

The manuscript is a 940-page programme with a written trace formula, a 400-page appendix, and an empty theorem on page 522 where its main result should stand. The empty theorem is cited on nine pages and carried in words on page 528, where the Grand Riemann Hypothesis for Hecke $L$-functions is asserted as a consequence. Three printing defects compound the hole: no character in Theorem 12.5.1.1, the critical line assumed in Theorem 13.3.1.1, and a truncated multiplicity that hides an unproved bound. The introduction says Weil's positivity is not used; Chapter 14 says the main theorem follows from it; the criterion is stated nowhere.

For the corpus the conclusion is simple. The objects are worth articles: adelic theta functions, idelic zeta functions, orbital integrals, the Connes and Deninger programs, orbital bases, the divisor exact sequence, the multiplicity conjecture, and the failure over function fields. The conclusion is not worth an article, and no corpus article should repeat it until Chapter 13 exists.
