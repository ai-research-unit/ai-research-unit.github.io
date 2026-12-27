# __The Generalised Riemann Hypothesis and the Extended Hypothesis__

## Introduction

The Riemann hypothesis is the statement that every nontrivial zero of the Riemann zeta function has real part $\tfrac12$. Its extensions to other $L$-functions are not one statement but several: the generalised Riemann hypothesis for Dirichlet $L$-functions, the generalised hypothesis for the Dedekind zeta functions of number fields and their Hecke $L$-functions, the "extended" hypothesis of the algorithmic literature, and the grand hypothesis for all automorphic $L$-functions. The names **generalised**, **extended** and **grand** are used with overlapping meanings in different parts of the literature, and the function-field analogue is a theorem rather than a conjecture. This article separates the statements, records which are open and which are proved, and fixes the vocabulary. It is the mandatory disambiguation for the corpus's statements about "the extended Riemann hypothesis": a proof of one of these statements is not a proof of another, and a claim that does not name the class of $L$-functions, the base field and the range of zeros is not a well-defined claim.

The prerequisites are [The Riemann Hypothesis](the-riemann-hypothesis.html) for the classical hypothesis and its equivalences, [Zeta Functions](zeta-functions.html) and [L-Functions](l-functions.html) for the Euler products, completions and functional equations, [Algebraic Number Theory](algebraic-number-theory.html) for Dedekind zeta functions and Hecke characters, and [Analytic Number Theory](analytic-number-theory.html) for primes in arithmetic progressions. The function-field theorem of Weil is in [The Riemann Hypothesis](the-riemann-hypothesis.html) and [Maximal Curves and the Simplicity Hypothesis over Function Fields](maximal-curves-and-the-simplicity-hypothesis-over-function-fields.html).

## The Statements

**The Riemann hypothesis (RH).** The nontrivial zeros of $\zeta(s)$ have real part $\tfrac12$; equivalently, every zero of the completed function $\Lambda(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$ in the critical strip lies on $\Re s=\tfrac12$. The hypothesis is open; the numerical verification and the unconditional zero-free region are recorded in [The Riemann Hypothesis](the-riemann-hypothesis.html).

**The generalised Riemann hypothesis for Dirichlet $L$-functions (GRH-Dirichlet).** For every Dirichlet character $\chi$ modulo $q$ (equivalently, for every primitive character), every nontrivial zero of the Dirichlet $L$-function $L(s,\chi)=\sum_{n\ge1}\chi(n)n^{-s}$ satisfies
$$
\Re s=\tfrac12 .
$$
For the principal character, $L(s,\chi_0)=\zeta(s)\prod_{p\mid q}(1-p^{-s})$, so GRH-Dirichlet includes RH. The statement is open.

**The generalised Riemann hypothesis for a number field $K$ (GRH-$K$).** For a number field $K$, every nontrivial zero of the Dedekind zeta function $\zeta_K(s)$ satisfies $\Re s=\tfrac12$. A stronger form, which includes the twists, is that every nontrivial zero of every Hecke $L$-function $L(s,\digamma_{\mathrm{hck}})$ attached to a Hecke character $\digamma_{\mathrm{hck}}$ of $K$ satisfies $\Re s=\tfrac12$ (the Hecke character is written $\psi$ in the received notation); this implies GRH-$K$. For $K=\mathbb Q$ this is RH (and its Dirichlet twists are GRH-Dirichlet). For an abelian extension $K/\mathbb Q$, Kronecker–Weber expresses $\zeta_K$ as a product of Dirichlet $L$-functions, so GRH-Dirichlet implies GRH-$K$ in that case; for a general number field the statement is open. The hypothesis for all number fields at once is often called the **generalised Riemann hypothesis** (for number fields) and is the form used in the Chebotarev and prime-progression estimates.

**The grand Riemann hypothesis (GRH-grand).** Every automorphic $L$-function on $\mathrm{GL}_n$ over a number field, normalized so that its critical line is $\Re s=\tfrac12$, has all its nontrivial zeros on that line. This is the form that includes the $L$-functions of modular forms, of Artin representations (when they are automorphic), and of automorphic representations of higher rank. It is open and is stronger than the Dirichlet and Dedekind forms; the Artin holomorphy conjecture is itself open, so for a general Artin $L$-function even the precise analytic object requires care. The automorphic framework is treated in *Automorphic Forms*.

**The extended Riemann hypothesis (ERH).** The phrase is not a single canonical statement. In the number-theoretic literature it is used for the hypothesis on Dedekind zeta functions and Hecke $L$-functions of number fields (the GRH-$K$ form above); in the algorithmic literature on primality testing, primitive roots and the least quadratic nonresidue it is used for the Dirichlet form (GRH-Dirichlet). In both readings it refers to a family of $L$-functions associated to a base field or a modulus; the table below records the identification used in each context. What the phrase never denotes is the classical RH for $\zeta$ alone, and it does not denote a theorem over number fields.

**The function-field analogue.** For a smooth projective curve $X$ over a finite field $\mathbb F_q$, the zeta function $\zeta_X$ is a rational function of $q^{-s}$ with functional equation, and all its zeros satisfy $\Re s=\tfrac12$; this is a theorem of Weil, and it generalizes to varieties over finite fields by Deligne. For a curve this is the exact analogue of RH; it is a theorem, not a conjecture. The zeta functions of curves and varieties over finite fields are treated in [The Riemann Hypothesis](the-riemann-hypothesis.html) and [Maximal Curves and the Simplicity Hypothesis over Function Fields](maximal-curves-and-the-simplicity-hypothesis-over-function-fields.html). The function-field theorem does not imply any statement over number fields.

## The Vocabulary, Collected

| name | statement | status over number fields | status over function fields |
|---|---|---|---|
| RH | nontrivial zeros of $\zeta$ have $\Re s=\tfrac12$ | open | theorem (Weil for curves) |
| GRH-Dirichlet | all Dirichlet $L(s,\chi)$ have zeros on $\Re s=\tfrac12$ | open | theorem (Weil, Deligne) |
| GRH-$K$ | all Dedekind $\zeta_K$ (and Hecke $L$-functions) have zeros on $\Re s=\tfrac12$ | open; abelian $K$ follows from GRH-Dirichlet | theorem |
| ERH | the "extended" hypothesis; in context either GRH-Dirichlet or GRH-$K$ | open | theorem |
| GRH-grand | all automorphic $L$-functions on $\mathrm{GL}_n$ | open; includes Artin $L$-functions when holomorphic | zeta functions of varieties: theorem (Deligne); the general automorphic statement is separate |
| Lindelöf | $L(\tfrac12+it)\ll_\varepsilon(1+\lvert t\rvert)^\varepsilon$ | open; weaker than RH (RH implies it) | theorem in many cases |

The rows are ordered by increasing strength in the number-field column, except that the ERH row is a naming convention and not a separate mathematical statement. A claim of having proved "the extended Riemann hypothesis" must specify which row is meant; a proof of the function-field theorem, for instance, is not a proof of any number-field row.

## What Follows from the Generalised Hypotheses

Under GRH-Dirichlet, the prime number theorem in arithmetic progressions takes the uniform form
$$
\pi(x;q,a)=\frac{\operatorname{Li}(x)}{\digamma_{\mathrm{tot}}(q)}+O\bigl(\sqrt x\log(qx)\bigr)
$$
for $(a,q)=1$, with explicit constants, $\digamma_{\mathrm{tot}}$ being Euler's totient (written $\varphi$ in the received notation); the same explicit formula gives effective bounds for the least prime in an arithmetic progression, the least quadratic nonresidue modulo a prime (of order $(\log p)^2$ under GRH), and, through the characters, effective versions of the Chebotarev theorem for abelian extensions. Under the GRH-$K$ form the same estimates hold for the Dedekind zeta function and the Hecke $L$-functions of $K$, which is the form used in the effective Chebotarev density theorem and in the class number and unit estimates of [Algebraic Number Theory](algebraic-number-theory.html). The Riemann hypothesis itself implies the Lindelöf hypothesis and the density hypothesis; the generalised forms imply the corresponding statements for each $L$-function in the family. None of these conditional statements is unconditional.

**What is not implied.** A proof of GRH-Dirichlet does not prove GRH for a non-abelian number field; a proof of GRH-$K$ for one fixed $K$ does not prove it for another; a proof of the function-field theorem proves nothing over $\mathbb Q$; and none of these statements is known to imply Schanuel's conjecture, the abc conjecture or the existence of a spectral operator for $\zeta$. The converse implications are also not known.

## The Numerical and Unconditional Position

For $\zeta$, the first $10^{13}$ zeros have been verified numerically (rigorously up to height $3\cdot10^{12}$), and the classical zero-free region is of the shape $\Re s>1-c/\log\lvert t\rvert$ (with Vinogradov–Korobov refinements); see [The Riemann Hypothesis](the-riemann-hypothesis.html). For Dirichlet $L$-functions and Dedekind zeta functions, numerical verification is available for ranges of conductors and heights, but no general proof exists. The best unconditional bounds for primes in arithmetic progressions are far weaker than the GRH form; the Siegel–Walfisz theorem gives the GRH-shaped estimate only for moduli $q\le(\log x)^A$, and the possible exceptional zero (Siegel zero) is the obstruction to uniformity. The function-field theorem is proved, and the failure of the analogue of the grand simplicity hypothesis in positive characteristic is recorded in [Maximal Curves and the Simplicity Hypothesis over Function Fields](maximal-curves-and-the-simplicity-hypothesis-over-function-fields.html); simplicity is a separate issue from the location of the zeros.

## The Disambiguation of the Claim

The phrase "the extended Riemann hypothesis" has at least the following readings in circulation, and the corpus distinguishes them.

1. **ERH as GRH-Dirichlet.** All Dirichlet $L$-functions have their nontrivial zeros on $\Re s=\tfrac12$. This is the reading of the algorithmic literature on deterministic primality tests, primitive roots and least nonresidues.
2. **ERH as GRH-$K$.** All Dedekind zeta functions (equivalently, all Hecke $L$-functions) of number fields have their nontrivial zeros on $\Re s=\tfrac12$. This is the reading in the effective Chebotarev theorem and in the arithmetic applications over a fixed field.
3. **GRH as the grand hypothesis.** All automorphic $L$-functions on $\mathrm{GL}_n$ have their zeros on the critical line. This is the strongest reading and is not proved for $n\ge1$ over number fields (the $n=1$ case includes Dirichlet and Hecke $L$-functions).
4. **The function-field reading.** The analogous statement for curves and varieties over finite fields, which is a theorem of Weil and Deligne and is not a number-field statement at all.
5. **The Lindelöf reading.** The Lindelöf hypothesis is sometimes mentioned alongside RH; it is weaker than RH for $\zeta$ and is a different statement.

A claim that "the extended Riemann hypothesis is proved" is therefore incomplete until it names the class of $L$-functions, the base field, the normalization of the critical line and whether the statement is over number fields or function fields. The corpus makes no assertion that any of readings 1–3 has been proved, and the arithmetic tensor geometry of Part IV is a lower-bound theory, not a proof of any of them.

## Summary

The Riemann hypothesis is the case of $\zeta$; the generalised hypothesis extends it to Dirichlet $L$-functions (GRH-Dirichlet) and to Dedekind and Hecke $L$-functions of number fields (GRH-$K$); the "extended Riemann hypothesis" (ERH) is used for either of these families depending on the context; the grand hypothesis extends it to all automorphic $L$-functions; and the function-field analogue is a theorem of Weil and Deligne. All the number-field forms are open. GRH-Dirichlet gives uniform prime-progression and effective Chebotarev estimates and implies Lindelöf; none of the number-field forms is known to imply Schanuel's conjecture, abc or the existence of a spectral operator for $\zeta$. A claim about "the extended Riemann hypothesis" must specify which of these statements it means.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\zeta(s)$ | Riemann zeta function |
| $L(s,\chi)$ | Dirichlet $L$-function |
| $\zeta_K(s)$ | Dedekind zeta function of $K$ |
| $L(s,\digamma_{\mathrm{hck}})$ | Hecke $L$-function |
| GRH | generalised Riemann hypothesis |
| ERH | extended Riemann hypothesis |
| RH | Riemann hypothesis |

## Further Reading

- [The Riemann Hypothesis](the-riemann-hypothesis.html), for the classical statement, the numerical verification and the function-field theorem.
- [Zeta Functions](zeta-functions.html) and [L-Functions](l-functions.html), for the Euler products, completions and functional equations.
- [Analytic Number Theory](analytic-number-theory.html) and [The Prime Number Theorem](the-prime-number-theorem.html), for the prime-progression estimates.
- [Algebraic Number Theory](algebraic-number-theory.html), for Dedekind zeta functions, Hecke characters and the Chebotarev theorem.
- Enrico Bombieri, "Problems of the Millennium: The Riemann Hypothesis", Clay Mathematics Institute, for the classical statement and its context.
- Peter Sarnak, "Letter to the editor: the Riemann hypothesis", and the surveys of the generalized Riemann hypothesis, for the family of $L$-functions and the automorphic form.
- Jürgen Neukirch, *Algebraic Number Theory* (Springer, 1999), for Dedekind zeta functions and Hecke $L$-functions.
