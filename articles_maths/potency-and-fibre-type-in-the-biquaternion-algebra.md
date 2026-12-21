# __Potency and Fibre Type in the Biquaternion Algebra__

## Introduction

The biquaternion algebra carries two parallel classifications. One is the **potency classification** of *The Potencies of the Four Strata*: every element belongs to one of the four strata of regularity and radiality,

$$
\Sigma_{11}=\{N\neq0,\ B^2\neq0\},\quad
\Sigma_{10}=\{N\neq0,\ B^2=0\},\quad
\Sigma_{01}=\{N=0,\ B^2\neq0\},\quad
\Sigma_{00}=\{N=0,\ B^2=0\},
$$

and its potency is apotent, scaled unipotent, scaled idempotent or nilpotent accordingly. The other is the **fibre classification** of the squaring map $S(\tilde Q)=\tilde Q^2$ of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*: the fibre $S^{-1}(\tilde Q)$ has four, two, two or zero elements off the scalar line, according to the same four strata.

**The thesis.** The two classifications are not merely indexed by the same pair: they are two sides of one classification, with two invariants read in dual order, and with one exception, the scalar line.

**The match.** For non-scalar $\tilde Q$:

| Stratum | Potency | Characteristic quadratic | Root quadratic | Fibre of $S$ |
|---|---|---|---|---|
| $\Sigma_{11}$ | apotent | distinct non-zero eigenvalues | two distinct non-zero $x$ | $4$ roots |
| $\Sigma_{10}^{\mathrm J}$ | scaled unipotent (Jordan non-scalar) | repeated non-zero eigenvalue | $x=0$ and $x=Q_t\neq0$ | $2$ roots |
| $\Sigma_{01}$ | scaled idempotent | distinct eigenvalues, one zero | double $x=Q_t/2\neq0$ | $2$ roots |
| $\Sigma_{00}\setminus\{0\}$ | nilpotent | repeated zero eigenvalue | $x=0$ only | $0$ roots |

For the two scalar cases the row of the potency table and the row of the fibre table must be separated from the non-scalar rows:

| Stratum part | Potency | Fibre of $S$ |
|---|---|---|
| $\Sigma_{10}^{\mathrm s}=\{qe_t:q\neq0\}$ | scaled unipotent, scalar | $2$ scalar roots plus a $4$-parameter pure family |
| $\Sigma_{00}$ at $0$ | nilpotent (the origin) | the whole square-zero cone $\Sigma_{00}$ |

The two scalar pieces are the exception: the pair $(N,B^2)$ still determines the potency, but not the fibre, because the reduction of the root equation divides by $\vec Q$.

The article is a synthesis. The proofs of the four non-scalar fibres are in the four fibre articles; the potency readings are proved in *The Potencies of the Four Strata* and the four stratum articles; the quadratic duality is in *The Two Quadratics of the Squaring Map of the Biquaternion Algebra*.

**Conventions.** Throughout, $\tilde Q=Q_te_t+\vec Q$, $N=Q_t^2+B^2=\langle\tilde Q\rangle_{\natural}$, $B^2=Q_x^2+Q_y^2+Q_z^2$, $S(\tilde Q)=\tilde Q^2$, and $\Sigma_{10}=\Sigma_{10}^{\mathrm s}\sqcup\Sigma_{10}^{\mathrm J}$ with $\Sigma_{10}^{\mathrm s}=\mathbb{C}^{\times}e_t$ the scalar part and $\Sigma_{10}^{\mathrm J}$ the non-scalar Jordan part.

## The Two Sides

**The potency side.** For $\tilde Q\in\mathbb{B}$ the potency is defined by the shape of the element's square; it is constant on each stratum:

- $\Sigma_{11}$: apotent, no non-zero scalar multiple of which is nilpotent, idempotent or unipotent;
- $\Sigma_{10}$: scaled unipotent $\alpha u$ with $\alpha\in\mathbb{C}^{\times}$ and $(u-e_t)^2=0$; the scalar part of $u$ is $1$, and the coefficient is $\alpha=Q_t$;
- $\Sigma_{01}$: scaled idempotent $\alpha e$ with $\alpha\in\mathbb{C}^{\times}$ and $e^2=e$, $e\notin\{0,e_t\}$; the scalar part of $e$ is $\tfrac12$, and the coefficient is $\alpha=2Q_t$;
- $\Sigma_{00}$: nilpotent, $\tilde Q^2=0$.

The details, with the precise shapes and the exclusion of the ordinary-ring endpoints, are *The Potencies of the Four Strata*. In particular the vocabulary is separated from the ordinary-ring vocabulary: in the corpus, $0$ is nilpotent and $e_t$ is unipotent, while an **idempotent** is a non-trivial solution of $p^2=p$, excluding $0$ and $e_t$.

**The fibre side.** The fibre $S^{-1}(\tilde Q)$ is classified in *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*: off the scalar line the four strata give four, two, two and zero roots, and the roots remain in the stratum of their square.

## The Common Invariants

**Theorem (two invariants, two readings).** Let $\tilde Q$ be non-scalar. The characteristic quadratic $p_{\tilde Q}(X)=X^2-2Q_tX+N$ and the root quadratic $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2$ satisfy

$$
\operatorname{const}p_{\tilde Q}=N,\qquad \operatorname{disc}p_{\tilde Q}=-4B^2,
$$

$$
\operatorname{const}r_{\tilde Q}=-B^2,\qquad \operatorname{disc}r_{\tilde Q}=16N.
$$

Hence $N$ is the constant term of the characteristic quadratic and the discriminant of the root quadratic, while $B^2$ is the discriminant of the characteristic quadratic and the negative constant term of the root quadratic. The potency stratum is the sign pair $([N\neq0],[B^2\neq0])$; the fibre type is determined by the same pair, with the roles of constant term and discriminant exchanged.

**Proof.** The identities are the constant–discriminant exchange of *The Two Quadratics of the Squaring Map of the Biquaternion Algebra*. The stratum is by definition indexed by whether $N$ and $B^2$ vanish. The fibre table is obtained by reading the discriminant and constant term of $r_{\tilde Q}$: discriminant zero ($N=0$) makes the $x$-solutions coincide; constant term zero ($B^2=0$) makes $x=0$ a solution; and the root $x=0$ is excluded for a non-scalar radicand because $\vec Q\neq0$ forces $\mathsf Z_t\neq0$. ∎

**Corollary (the potency is a function of the fibre type off the scalar line).** For non-scalar $\tilde Q$, the pair $([N\neq0],[B^2\neq0])$ — hence the potency — is determined by the fibre $S^{-1}(\tilde Q)$:

- four roots $\iff\Sigma_{11}\iff$ apotent;
- two roots with a double non-zero $x$ $\iff\Sigma_{01}\iff$ scaled idempotent;
- two roots with one lost $x=0$ $\iff\Sigma_{10}^{\mathrm J}\iff$ scaled unipotent Jordan;
- empty fibre $\iff\Sigma_{00}\setminus\{0\}\iff$ nilpotent.

Conversely the fibre type is determined by the potency stratum, since the stratum determines the pair $(N,B^2)$. The correspondence is a bijection between the four non-scalar potency rows and the four non-scalar fibre types.

**Remark (the scalar line breaks the equivalence of the tables).** On $\Sigma_{10}^{\mathrm s}$ the element is scalar and the fibre is infinite (two points plus a four-parameter family); on $\Sigma_{00}$ the origin has fibre $\Sigma_{00}$ while every other nilpotent has empty fibre. The potency classification still separates these cases (the non-zero scalar is scaled unipotent; the origin and the non-zero nilpotents are all nilpotent), but the fibre classification does not: the origin and the rest of $\Sigma_{00}$ share a potency and differ in their fibre, and the non-zero scalar shares its stratum with the Jordan elements while its fibre differs in kind (positive-dimensional rather than finite). The scalar line is the exact locus where "potency = fibre type" fails.

## What the Correspondence Is and Is Not

**It is an equivalence of classification data, not of objects.** The potency is a property of the element; the fibre is a property of the map over the element. The theorem says the two are functions of one another off the scalar line, because both are functions of the pair $(N,B^2)$ with the two invariants in dual positions.

**It is not a claim of a canonical bijection between roots and elements.** The fibre has $4$, $2$, $2$ or $0$ elements, and the potency is a single class. The correspondence is at the level of strata and fibre types, not a pairing of individual roots with individual elements.

**It is not a claim that the fibres form a fibration.** The cardinality and dimension jump across the two cones; the fibre classification is a stratified classification, not a bundle classification. This is why the four non-scalar rows are stated separately, and why the scalar line is separated.

**The two bits are necessary.** The four sign patterns of $(N,B^2)$ all occur, so neither bit alone determines the potency or the fibre type; the pair is minimal. The two differentials $dN=2(Q_t,\vec Q)$ and $dB^2=2(0,\vec Q)$ are linearly independent off $Q_t=0$ and $\vec Q=0$, confirming that the two invariants are independent there.

## Summary

Let $\tilde Q$ be non-scalar, with $N=Q_t^2+B^2$ and $B^2=(\vec Q,\vec Q)$.

| Stratum | Potency | Fibre of $S$ | Degeneration of $r_{\tilde Q}$ |
|---|---|---|---|
| $\Sigma_{11}$ | apotent | $4$ roots | two distinct non-zero $x$ |
| $\Sigma_{10}^{\mathrm J}$ | scaled unipotent | $2$ roots | $x=0$ lost, $x=Q_t$ kept |
| $\Sigma_{01}$ | scaled idempotent | $2$ roots | double $x=Q_t/2$ |
| $\Sigma_{00}\setminus\{0\}$ | nilpotent | empty | only $x=0$ |

- The characteristic quadratic $p_{\tilde Q}=X^2-2Q_tX+N$ has constant term $N$ and discriminant $-4B^2$; the root quadratic $r_{\tilde Q}=4x^2-4Q_tx-B^2$ has constant term $-B^2$ and discriminant $16N$.
- The two invariants are in dual positions, so the four strata of potency are matched to the four non-scalar fibre types.
- The scalar line $\Sigma_{10}^{\mathrm s}\cup\{0\}$ is the exact exception: there the fibre can be positive-dimensional, and over $0$ it is the whole cone while every other nilpotent has empty fibre.
- The correspondence is between stratum types, not between individual elements or roots, and it is not a fibration.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Sigma_{ij}$ | The four strata of regularity and radiality |
| $\Sigma_{10}^{\mathrm s},\Sigma_{10}^{\mathrm J}$ | Scalar and Jordan parts of the regular non-radial stratum |
| $N=Q_t^2+B^2$ | Quaternionic norm; constant term of $p_{\tilde Q}$ |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square; discriminant of $p_{\tilde Q}$ |
| $p_{\tilde Q}(X)=X^2-2Q_tX+N$ | Characteristic quadratic |
| $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2$ | Root quadratic, with $x=\mathsf Z_t^2$ |
| $S(\tilde Q)=\tilde Q^2$ | The squaring map |

## Further Reading

- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html), for the potency classification.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the strata and the two invariants.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table.
- [The Two Quadratics of the Squaring Map of the Biquaternion Algebra](the-two-quadratics-of-the-squaring-map-of-the-biquaternion-algebra.html), for the constant–discriminant duality.
- [The Square Roots of a Non-Scalar Regular Radial Element: Four Square Roots](the-square-roots-of-a-non-scalar-regular-radial-element-four-square-roots.html), for the $\Sigma_{11}$ fibre.
- [The Square Roots of a Jordan Regular Non-Radial Element: Two Square Roots](the-square-roots-of-a-jordan-regular-non-radial-element-two-square-roots.html), for the $\Sigma_{10}^{\mathrm J}$ fibre.
- [The Square Roots of a Non-Regular Radial Element: Two Square Roots](the-square-roots-of-a-non-regular-radial-element-two-square-roots.html), for the $\Sigma_{01}$ fibre.
- [The Square Roots of a Nonzero Nilpotent: The Empty Fibre](the-square-roots-of-a-nonzero-nilpotent-the-empty-fibre.html), for the $\Sigma_{00}\setminus\{0\}$ fibre.
- [The Square Roots of a Nonzero Complex Scalar](the-square-roots-of-a-nonzero-complex-scalar.html), for the exceptional scalar line.
