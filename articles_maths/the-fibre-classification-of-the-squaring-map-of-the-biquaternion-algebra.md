# __The Fibre Classification of the Squaring Map of the Biquaternion Algebra__

## Introduction

This article classifies the fibres of the squaring map

$$
S:\mathbb{B}\longrightarrow\mathbb{B},\qquad S(\tilde Q)=\tilde Q^2 .
$$

For a map $f:X\to Y$, the classification of $f$ by fibres is the study of the sets $f^{-1}(y)$ as $y$ varies over the target: their cardinality, their dimension, and the loci on which these jump. For $f=S$ the fibre over $\tilde Q$ is the square-root set

$$
S^{-1}(\tilde Q)=\{\tilde{Ζ}\in\mathbb{B}:\tilde{Ζ}^2=\tilde Q\},
$$

and the target splits into the four strata of *Introduction to the Four Strata of Regularity and Radiality*:

$$
\Sigma_{11}=\{N\neq0,\ B^2\neq0\},\quad
\Sigma_{10}=\{N\neq0,\ B^2=0\},\quad
\Sigma_{01}=\{N=0,\ B^2\neq0\},\quad
\Sigma_{00}=\{N=0,\ B^2=0\},
$$

where $N=Q_t^2+B^2=\langle\tilde Q\rangle_{\natural}$ is the quaternionic norm and $B^2=Q_x^2+Q_y^2+Q_z^2$ is the square of the vector part.

**The results.** Off the scalar line $\vec Q=0$, the fibre type is a function of the stratum alone: **four** roots over $\Sigma_{11}$, **two** roots over $\Sigma_{01}$, **two** roots over the non-scalar part $\Sigma_{10}\cap\{\vec Q\neq0\}$ of $\Sigma_{10}$, and **no** roots over the non-zero nilpotents $\Sigma_{00}\setminus\{0\}$. Each non-scalar root lies in the same stratum as its square. The scalar line is the single exception: over a non-zero complex scalar $qe_t$ the fibre is the two scalars $\pm\sqrt q\,e_t$ together with a four-real-parameter family of pure roots, and over $0$ it is the whole square-zero cone. The image of $S$ is therefore $\mathbb{B}\setminus(\Sigma_{00}\setminus\{0\})$.

The article is algebraic. The reduction and the root quadratic are those of *The Root Quadratic of the Squaring Map of the Biquaternion Algebra*, the spectral invariants are those of *The Characteristic Quadratic of the Biquaternion Algebra*, and the square formula is that of *The Squaring Map of the Biquaternion Algebra*; the four fibres have one dedicated article each, and their common structure is read here. The potency side of the same classification is *Potency and Fibre Type in the Biquaternion Algebra*.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_x\vec e_y=\vec e_z$, $\vec e_k^2=-e_t$, and $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, $Q_\mu\in\mathbb{C}$. A root is written $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ and $x=\mathsf Z_t^2$. The quaternionic conjugation is ${}^{\natural}$, the norm is $N=\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q$, and the vector square is $B^2=Q_x^2+Q_y^2+Q_z^2$.

## The Fibres of a Map

**The fibre method.** Let $f:X\to Y$ be a map of sets, or of spaces. The **fibre** over $y\in Y$ is the preimage $f^{-1}(y)$, and the programme of fibre classification has three steps:

1. **Normal form.** Reduce the equation $f(x)=y$ to a standard equation in the fibre coordinates, whose solutions are explicit.
2. **Stratification of the target.** Partition $Y$ into loci on which the fibre is locally constant, or on which its degeneration type is constant.
3. **Degenerations.** Read the fibre at each stratum and the jumps between strata; the jumps are the invariants of the map.

A **fibration** is the regular case: a map that is locally trivial over each stratum, so all fibres in a stratum are isomorphic. The squaring map is not a fibration: its fibre has cardinality $4$, $2$, $0$, or the cardinality of a continuum, and its dimension is $0$ or $4$. The fibre method nevertheless applies, and in fact a map whose fibres jump is the natural object of the method: the jumps are the whole classification.

**Two standard analogies.** The method is the same in two familiar settings.

- **Kodaira's singular fibres.** For an elliptic fibration, the fibres are elliptic curves away from a discriminant divisor; over the divisor the fibre degenerates (a nodal cubic, a cycle of lines, a cusp), and the classification of the degeneration types is the Kodaira classification. The target is stratified by the discriminant, and the fibre type is read stratum by stratum.
- **Square-root fibres in finite groups of Lie type.** The map $g\mapsto g^2$ on a finite group has fibres whose structure is controlled by the Jordan decomposition: the fibre over $s$ consists of the square roots of $s$, which are counted and described by the spectral data of $s$. Again the target stratifies by degeneracy of the spectral data, and the fibre type is constant on each stratum.

For the biquaternion squaring map the role of the discriminant divisor is played by the two cones $N=0$ and $B^2=0$; the role of the spectral data is played by the characteristic quadratic $p_{\tilde Q}(X)=X^2-2Q_tX+N$; and the role of the root equation is played by the reduced quadratic $4x^2-4Q_tx-B^2=0$.

## The Non-Scalar Reduction

**For a non-scalar radicand $\vec Q\neq0$, every root has $\mathsf Z_t\neq0$, and $\tilde{Ζ}$ is a root of $\tilde Q$ exactly when $x=\mathsf Z_t^2$ solves $4x^2-4Q_tx-B^2=0$ and $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. Each non-zero solution $x$ contributes the pair $\pm\tilde{Ζ}$.**

Write $\tilde{Ζ}^2=(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z}))e_t+2\mathsf Z_t\vec{\mathsf Z}$ and equate to $Q_te_t+\vec Q$:

$$
2\mathsf Z_t\vec{\mathsf Z}=\vec Q,\qquad \mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=Q_t .
$$

If $\vec Q\neq0$ the first equation gives $\mathsf Z_t\neq0$ and $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$, and the second becomes $4x^2-4Q_tx-B^2=0$ with $x=\mathsf Z_t^2$. The solutions of this quadratic are

$$
x_\pm=\frac{Q_t\pm\sqrt N}{2},
$$

and a root is

$$
\tilde{Ζ}=\mathsf Z_te_t+\frac{\vec Q}{2\mathsf Z_t},\qquad \mathsf Z_t=\pm\sqrt x,\quad x\in\{x_+,x_-\},\quad x\neq0 .
$$

The scalar root $x=0$ is excluded because $\mathsf Z_t\neq0$, and each admissible $x$ gives two opposite roots. This is the non-scalar reduction used in all four fibre articles; it requires no Clifford algebra, no form and no choice of coordinates.

## The Four Non-Scalar Fibres

**Theorem (the non-scalar fibre table).** Let $\tilde Q$ be non-scalar ($\vec Q\neq0$). Then the fibre $S^{-1}(\tilde Q)$ is:

| Stratum of $\tilde Q$ | Condition | Solutions $x$ of $r_{\tilde Q}$ | Fibre $S^{-1}(\tilde Q)$ | Cardinality |
|---|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $B^2\neq0$ | $x_+$, $x_-$ distinct and non-zero | two pairs $\pm\bigl(\sqrt{x_\pm}\,e_t+\vec Q/(2\sqrt{x_\pm})\bigr)$ | $4$ |
| $\Sigma_{10}\cap\{\vec Q\neq0\}$ | $N\neq0$, $B^2=0$, $\vec Q\neq0$ | $x=0$ and $x=Q_t\neq0$ | one pair $\pm\bigl(\sqrt{Q_t}\,e_t+\vec Q/(2\sqrt{Q_t})\bigr)$ | $2$ |
| $\Sigma_{01}$ | $N=0$, $B^2\neq0$ | $x=Q_t/2$ double and non-zero | one pair $\pm\bigl(\sqrt{Q_t/2}\,e_t+\vec Q/(2\sqrt{Q_t/2})\bigr)$ | $2$ |
| $\Sigma_{00}\setminus\{0\}$ | $N=0$, $B^2=0$, $\tilde Q\neq0$ | $x=0$ only | $\varnothing$ | $0$ |

Here $\Sigma_{10}\cap\{\vec Q\neq0\}=\Sigma_{10}\setminus\mathbb{C}^{\times}e_t$ is the Jordan (non-scalar) part of the regular non-radial stratum.

**Proof.** The reduction gives the equation $4x^2-4Q_tx-B^2=0$, whose discriminant is $16N$ and whose constant term is $-B^2$. A solution $x=0$ exists exactly when $B^2=0$; the two roots coincide exactly when $N=0$. Since $\vec Q\neq0$ forces $\mathsf Z_t\neq0$, the solution $x=0$ contributes no root, and each non-zero solution contributes the pair $\pm\tilde{Ζ}$.

- If $N\neq0$ and $B^2\neq0$: the discriminant is non-zero, so there are two distinct roots; the constant term is non-zero, so neither is zero; hence two admissible $x$ and four roots.
- If $N\neq0$ and $B^2=0$: the constant term is zero, so $x=0$ is a root; the other root is $x=Q_t$, because the sum of the roots is $4Q_t/4=Q_t$. Since $N=Q_t^2+B^2=Q_t^2$, $Q_t\neq0$; hence exactly one admissible $x$ and two roots.
- If $N=0$ and $B^2\neq0$: the discriminant is zero, so the double root is $x=Q_t/2$, because the sum of the roots is $Q_t$. Since $0=N=Q_t^2+B^2$ and $B^2\neq0$, $Q_t^2=-B^2\neq0$, hence $Q_t\neq0$ and $x=Q_t/2\neq0$; exactly one admissible value and two roots.
- If $N=0$ and $B^2=0$: then $Q_t^2=N-B^2=0$, and the quadratic is $4x^2=0$, whose only solution is $x=0$, which is excluded; the fibre is empty.

The rows are disjoint and exhaustive for non-scalar $\tilde Q$. ∎

**The four fibre articles.** Each row has its own article, with its proof and worked examples:

- *The Square Roots of a Non-Scalar Regular Radial Element: Four Square Roots*,
- *The Square Roots of a Scaled Unipotent Non-Radial Element: Two Square Roots*,
- *The Square Roots of a Non-Regular Radial Element: Two Square Roots*,
- *The Square Roots of a Nonzero Nilpotent: The Empty Fibre*.

**Proposition (the fibre stays in the stratum).** For a non-scalar $\tilde Q$ and any root $\tilde{Ζ}$ of $\tilde Q$:

$$
N(\tilde{Ζ})^2=N(\tilde Q),\qquad B^2(\tilde Q)=4\mathsf Z_t^2\,B^2(\tilde{Ζ}).
$$

Hence $N(\tilde{Ζ})\neq0\iff N(\tilde Q)\neq0$, and since $\mathsf Z_t\neq0$, $B^2(\tilde{Ζ})\neq0\iff B^2(\tilde Q)\neq0$. Every non-scalar root lies in the same stratum $\Sigma_{ij}$ as its square.

**Proof.** The quaternionic norm is multiplicative, $N(AB)=N(A)N(B)$, so $N(\tilde Q)=N(\tilde{Ζ}^2)=N(\tilde{Ζ})^2$. The vector part of $\tilde Q=\tilde{Ζ}^2$ is $2\mathsf Z_t\vec{\mathsf Z}$, and $2\mathsf Z_t$ is a scalar, so

$$
B^2(\tilde Q)=B^2(2\mathsf Z_t\vec{\mathsf Z})=(2\mathsf Z_t)^2B^2(\vec{\mathsf Z})=4\mathsf Z_t^2B^2(\tilde{Ζ}).
$$

A non-scalar radicand has $\mathsf Z_t\neq0$, so the factor $4\mathsf Z_t^2$ vanishes neither. Both stabilities follow. ∎

**Corollary (the squaring map preserves the strata $\Sigma_{11}$, $\Sigma_{10}\cap\{\vec Q\neq0\}$ and $\Sigma_{01}$).** $S$ maps each of these sets into itself, and maps $\Sigma_{00}\setminus\{0\}$ to $\{0\}$.

## The Scalar Line: the Exceptional Fibres

**For a non-zero complex scalar $\tilde Q=qe_t$ ($q\neq0$) the fibre is the two scalars $\pm\sqrt q\,e_t$ together with the four-real-parameter family of pure $\tilde{Ζ}$ with $(\tilde{Ζ},\tilde{Ζ})=-q$; for $q=0$ the fibre is the whole square-zero cone.**

Here $\vec Q=0$ and the vector equation is $2\mathsf Z_t\vec{\mathsf Z}=0$, which forces $\vec{\mathsf Z}=0$ or $\mathsf Z_t=0$. The two cases are disjoint and exhaustive.

- **Scalar roots ($\vec{\mathsf Z}=0$).** Then $\mathsf Z_t^2=q$, so $\tilde{Ζ}=\pm\sqrt q\,e_t$ (one element, $0$, when $q=0$).
- **Pure roots ($\mathsf Z_t=0$).** Then $\tilde{Ζ}=\vec{\mathsf Z}$ and $(\vec{\mathsf Z},\vec{\mathsf Z})=-q$. Writing $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$, this is two real equations in six real unknowns,
$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=-\operatorname{Re}q,\qquad (\vec\zeta,\vec\zeta')=-\tfrac12\operatorname{Im}q,
$$
a four-real-parameter family. It is non-empty for $q\neq0$: for instance $\vec{\mathsf Z}=\sqrt{-q}\,\vec e_x$ solves it. For $q=0$ it is the pure null cone, whose non-zero elements are the non-zero nilpotents.

The scalar line is the exceptional locus of the fibre classification, in three senses: the reduction divides by $\vec Q$ and fails here; the fibre has positive dimension ($4$ real parameters) instead of being finite; and the fibre is not contained in the stratum of its square. For $q\neq0$ the scalar roots lie in $\Sigma_{10}\cap\{\vec Q=0\}=\{qe_t:q\neq0\}$ (where $N=q^2\neq0$, $B^2=0$) while the pure roots lie in $\Sigma_{11}$ (where $N=B^2=-q\neq0$). The stratum conditions on the square are therefore not conditions on the root here.

**Table of the scalar-line fibres.**

| Radicand | Condition | Scalar roots | Pure roots | Total |
|---|---|---|---|---|
| $qe_t$, $q\neq0$ | $\tilde Q\in\Sigma_{10}\cap\{\vec Q=0\}$ ($N=q^2$, $B^2=0$) | $\pm\sqrt q\,e_t$ | $(\vec{\mathsf Z},\vec{\mathsf Z})=-q$, $4$ real parameters | $2$ points plus a $4$-parameter family |
| $0$ | $\tilde Q=0\in\Sigma_{00}$ | $0$ | $(\vec{\mathsf Z},\vec{\mathsf Z})=0$, the pure null cone | the square-zero cone $\Sigma_{00}$ |

The two special scalar values are treated directly in *The Square Roots of One in the Biquaternion Algebra* ($q=+1$), *The Square Roots of Minus One in the Biquaternion Algebra* ($q=-1$) and *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra* ($q=0$); the general non-zero scalar is *The Square Roots of a Nonzero Complex Scalar*.

## Why the Classification Is by Two Invariants

**The fibre type off the scalar line is a function of the pair $(N,B^2)$ and of nothing else, in the following precise sense: the four sign patterns of the pair are exactly the four rows of the non-scalar table.**

The root quadratic is $4x^2-4Q_tx-B^2=0$. Its constant term is $-B^2$, so the degeneracy at $x=0$ is controlled by $B^2$; its discriminant is $16N$, so the coincidence of the $x$-solutions is controlled by $N$. The remaining data, $Q_t$ and $\vec Q$, only move the roots inside their rows: $Q_t$ positions the solutions via the sum $x_++x_-=Q_t$, and $\vec Q$ moves the vector part via $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. The number of roots, and whether a pair is lost at $x=0$, depend on $(N,B^2)$ alone.

This is the fibre-side reading of the constant–discriminant duality described in *Potency and Fibre Type in the Biquaternion Algebra*: $N$ is the constant term of the characteristic quadratic $p_{\tilde Q}$ and the discriminant, up to the factor $16$, of the root quadratic; $B^2$ is the discriminant, up to the sign and factor $-4$, of $p_{\tilde Q}$ and the negative constant term of the root quadratic. The two bits of the spectral classification are exactly the two bits of the fibre classification.

The statement fails on the scalar line: there $N$ and $B^2$ still exist, but the pair $(N,B^2)$ does not distinguish the two scalar roots from the four-parameter pure family. The next article, *Potency and Fibre Type in the Biquaternion Algebra*, states the equivalence with the potency classification and records the scalar line as its single exception.

## Summary

Let $S(\tilde Q)=\tilde Q^2$ and let $\tilde Q$ be non-scalar, with $N=Q_t^2+B^2$ and $B^2=(\vec Q,\vec Q)$:

| Stratum | Conditions | Fibre | Size |
|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $B^2\neq0$ | two opposite pairs $\pm\bigl(\sqrt{x_\pm}\,e_t+\vec Q/(2\sqrt{x_\pm})\bigr)$ | $4$ |
| $\Sigma_{10}\cap\{\vec Q\neq0\}$ | $N\neq0$, $B^2=0$, $\vec Q\neq0$ | one pair $\pm\bigl(\sqrt{Q_t}\,e_t+\vec Q/(2\sqrt{Q_t})\bigr)$ | $2$ |
| $\Sigma_{01}$ | $N=0$, $B^2\neq0$ | one pair $\pm\bigl(\sqrt{Q_t/2}\,e_t+\vec Q/(2\sqrt{Q_t/2})\bigr)$ | $2$ |
| $\Sigma_{00}\setminus\{0\}$ | $N=0$, $B^2=0$, $\tilde Q\neq0$ | empty | $0$ |

- Each non-scalar root stays in the stratum of its square: $N(\tilde{Ζ})^2=N(\tilde Q)$ and $B^2(\tilde Q)=4\mathsf Z_t^2B^2(\tilde{Ζ})$.
- The scalar line is exceptional: over $qe_t$ with $q\neq0$ the fibre is $\pm\sqrt q\,e_t$ plus a four-real-parameter pure family, and over $0$ it is the whole square-zero cone.
- The image of $S$ is $\mathbb{B}\setminus(\Sigma_{00}\setminus\{0\})$.
- The map is not a fibration: both the cardinality and the dimension of the fibre jump across the two cones.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | Biquaternion algebra |
| $S(\tilde Q)=\tilde Q^2$ | The squaring map |
| $S^{-1}(\tilde Q)$ | The fibre: the set of square roots of $\tilde Q$ |
| $N=Q_t^2+B^2=\langle\tilde Q\rangle_{\natural}$ | Quaternionic norm |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square |
| $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ | The four strata |
| $\Sigma_{10}\cap\{\vec Q\neq0\},\Sigma_{10}\cap\{\vec Q=0\}$ | The Jordan and scalar parts of $\Sigma_{10}$ |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A square root; $x=\mathsf Z_t^2$ |
| $x_\pm=\tfrac12(Q_t\pm\sqrt N)$ | Solutions of the root quadratic |

## Further Reading

- [The Squaring Map of the Biquaternion Algebra](the-squaring-map-of-the-biquaternion-algebra.html), for the map, its image and its basic formula.
- [The Root Quadratic of the Squaring Map of the Biquaternion Algebra](the-root-quadratic-of-the-squaring-map-of-the-biquaternion-algebra.html), for the reduced quadratic and its degenerations.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral quadratic and its coefficients.
- [The Square Roots of a Non-Scalar Regular Radial Element: Four Square Roots](the-square-roots-of-a-non-scalar-regular-radial-element-four-square-roots.html), for the $\Sigma_{11}$ fibre.
- [The Square Roots of a Scaled Unipotent Non-Radial Element: Two Square Roots](the-square-roots-of-a-jordan-regular-non-radial-element-two-square-roots.html), for the $\Sigma_{10}\cap\{\vec Q\neq0\}$ fibre.
- [The Square Roots of a Non-Regular Radial Element: Two Square Roots](the-square-roots-of-a-non-regular-radial-element-two-square-roots.html), for the $\Sigma_{01}$ fibre.
- [The Square Roots of a Nonzero Nilpotent: The Empty Fibre](the-square-roots-of-a-nonzero-nilpotent-the-empty-fibre.html), for the $\Sigma_{00}\setminus\{0\}$ fibre.
- [The Square Roots of a Nonzero Complex Scalar](the-square-roots-of-a-nonzero-complex-scalar.html), for the exceptional scalar fibres.
- [Potency and Fibre Type in the Biquaternion Algebra](potency-and-fibre-type-in-the-biquaternion-algebra.html), for the match with the potency classification.
