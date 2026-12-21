# __The Root Quadratic of the Squaring Map of the Biquaternion Algebra__

## Introduction

The fibre of the squaring map $S(\tilde Q)=\tilde Q^2$ over a radicand $\tilde Q$ is the square-root set

$$
S^{-1}(\tilde Q)=\{\tilde{Ζ}\in\mathbb{B}:\tilde{Ζ}^2=\tilde Q\}.
$$

This article reduces the equation $\tilde{Ζ}^2=\tilde Q$ to one degree-two polynomial and reads from its coefficients the degeneration of the fibre. The polynomial is the **root quadratic**. It is the root-side companion of *The Characteristic Quadratic of the Biquaternion Algebra*: that polynomial belongs to the element and reads its spectrum, whereas the root quadratic belongs to the square-root equation and reads the roots. The comparison of the two polynomials, and the match between the potency classification and the fibre classification that results from it, is the subject of *Potency and Fibre Type in the Biquaternion Algebra*.

For a non-scalar radicand $\tilde Q=Q_te_t+\vec Q$ with $\vec Q\neq0$, the scalar and vector parts of $\tilde{Ζ}^2=\tilde Q$ force the scalar part $\mathsf Z_t$ of every root to be non-zero and determine the vector part by $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. What remains is an equation in the square $x=\mathsf Z_t^2$ alone:

$$
r_{\tilde Q}(x)=4x^2-4Q_tx-B^2 .
$$

Its constant term is $-B^2$ and its discriminant is $16N$, where $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$. Hence $x=0$ is a solution exactly when $B^2=0$, and the two solutions coincide exactly when $N=0$. The solution $x=0$ is inadmissible, since a root of a non-scalar radicand has $\mathsf Z_t\neq0$; the root quadratic therefore counts opposite pairs of roots, and a solution at $x=0$ is a pair that is lost rather than a root. The four strata of regularity and radiality are the four degeneration patterns of $r_{\tilde Q}$: two distinct non-zero solutions on $\Sigma_{11}$ (apotent, four roots), one admissible solution on the non-scalar part of $\Sigma_{10}$ (scaled unipotent, two roots), one double admissible solution on $\Sigma_{01}$ (scaled idempotent, two roots), and on $\Sigma_{00}$ (nilpotent) none at the non-zero nilpotents (empty fibre) and the whole square-zero cone over the origin, the trivial nilpotent. On the scalar line $\vec Q=0$ the reduction fails and the fibre is positive-dimensional; those are the exceptional fibres of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*.

The square formula and the map are *The Squaring Map of the Biquaternion Algebra*; the master fibre table and the scalar-line fibres are *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*; the strata are *Introduction to the Four Strata of Regularity and Radiality*; the potency names are *The Potencies of the Four Strata*.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_x\vec e_y=\vec e_z$ and $\vec e_k^2=-e_t$; $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ and all coordinates in $\mathbb{C}$; the quaternion conjugation is ${}^{\natural}$, $\tilde Q^{\natural}=Q_te_t-\vec Q$, and $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q=Q_t^2+B^2$. Put $(\vec Q,\vec Q)=Q_x^2+Q_y^2+Q_z^2=B^2$ and $\vec Q^2=-B^2e_t$. The null cone is $\mathcal N=\{N=0\}$ and the non-radial cone is $\mathcal S=\{B^2=0\}$. The four strata are

$$
\Sigma_{11}=\{N\neq0,\ B^2\neq0\},\quad
\Sigma_{10}=\{N\neq0,\ B^2=0\},\quad
\Sigma_{01}=\{N=0,\ B^2\neq0\},\quad
\Sigma_{00}=\{N=0,\ B^2=0\},
$$

$\Sigma_{10}$ contains the scalar line $\{Q_te_t:Q_t\neq0\}$ and the non-scalar elements $\{N\neq0,\ B^2=0,\ \vec Q\neq0\}$. The equation is $\tilde{Ζ}^2=\tilde Q$ with $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$; the root quadratic is an equation for $x=\mathsf Z_t^2$.

## The Square-Root Equation

Write the radicand and a candidate root as

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
$$

$$
\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z},\qquad \vec{\mathsf Z}=\mathsf Z_x\vec e_x+\mathsf Z_y\vec e_y+\mathsf Z_z\vec e_z .
$$

The square formula of *The Squaring Map of the Biquaternion Algebra*, applied to $\tilde{Ζ}$, is

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t+2\mathsf Z_t\vec{\mathsf Z}.
$$

Since $e_t$ and the three $\vec e_k$ form a basis, the equation $\tilde{Ζ}^2=\tilde Q$ is equivalent to the two equations

$$
2\mathsf Z_t\vec{\mathsf Z}=\vec Q
\qquad\text{(vector)},
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=Q_t
\qquad\text{(scalar)}.
$$

The vector equation is linear in $\vec{\mathsf Z}$: once $\mathsf Z_t$ is known and non-zero, it determines $\vec{\mathsf Z}$ by scalar multiplication. The scalar equation then becomes an equation for $\mathsf Z_t$. The rest of the reduction consists in making that substitution and recognising that the resulting equation involves $\mathsf Z_t$ only through its square.

## The Non-Scalar Reduction

Assume $\vec Q\neq0$. Then the vector equation forces $\mathsf Z_t\neq0$: if $\mathsf Z_t=0$, its left side would vanish while its right side is $\vec Q\neq0$. Therefore one may divide by $2\mathsf Z_t$ and obtain

$$
\vec{\mathsf Z}=\frac{\vec Q}{2\mathsf Z_t}.
$$

Substituting this value into the scalar equation, and using $(\vec Q,\vec Q)=B^2$, gives

$$
\mathsf Z_t^2-\frac{B^2}{4\mathsf Z_t^2}=Q_t .
$$

The equation is even in $\mathsf Z_t$: it involves the root only through $x=\mathsf Z_t^2$. Multiplying by $4x$, with $x\neq0$ because $\mathsf Z_t\neq0$, gives the root quadratic

$$
r_{\tilde Q}(x)=4x^2-4Q_tx-B^2=0 .
$$

Conversely, let $x\neq0$ satisfy $r_{\tilde Q}(x)=0$, choose $\mathsf Z_t$ with $\mathsf Z_t^2=x$, and set $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. Then the vector equation holds by construction, and the scalar equation holds because $x-B^2/(4x)=Q_t$ is $r_{\tilde Q}(x)=0$ divided by $4x$. So the non-scalar roots of $\tilde Q$ are exactly the elements obtained this way from the non-zero solutions of the root quadratic.

## The Root Quadratic

**Definition (the root quadratic).** For a non-scalar radicand $\tilde Q$ the **root quadratic** is

$$
r_{\tilde Q}(x)=4x^2-4Q_tx-B^2 .
$$

It is a quadratic in the variable $x=\mathsf Z_t^2$, not in $\mathsf Z_t$. Its coefficients are the leading coefficient $4$, the linear coefficient $-4Q_t$, and the constant term $-B^2$. Its discriminant is

$$
(-4Q_t)^2-4\cdot4\cdot(-B^2)=16Q_t^2+16B^2=16N .
$$

By Vieta, the sum of its two solutions is $Q_t$ and their product is $-B^2/4$. When $N\neq0$ the solutions are

$$
x_\pm=\frac{4Q_t\pm4\sqrt N}{8}=\frac{Q_t\pm\sqrt N}{2},
$$

where $\sqrt N$ is either square root of $N$; the choice of sign only exchanges $x_+$ and $x_-$. When $N=0$ the double solution is $x=Q_t/2$. The constant term and the discriminant again carry the two stratum conditions: the constant term is $-B^2$, so $x=0$ is a solution of $r_{\tilde Q}$ exactly when $B^2=0$; the discriminant is $16N$, so the two solutions coincide exactly when $N=0$.

**Admissibility and roots.** A solution $x$ of $r_{\tilde Q}$ produces a root of $\tilde Q$ only when $x\neq0$. When $x\neq0$, one takes either square root $\mathsf Z_t$ of $x$ and puts

$$
\tilde{Ζ}=\mathsf Z_te_t+\frac{\vec Q}{2\mathsf Z_t}.
$$

The two choices of $\mathsf Z_t$ are opposite, and replacing $\mathsf Z_t$ by $-\mathsf Z_t$ sends the vector part to its negative as well; so the two choices produce the opposite pair $\pm\tilde{Ζ}$. Both roots give the same $x=\mathsf Z_t^2$, because $\mathsf Z_t^2$ is unchanged. Conversely, every root of a non-scalar radicand has $\mathsf Z_t\neq0$ by the reduction, hence $x=\mathsf Z_t^2\neq0$ is a non-zero solution of $r_{\tilde Q}$, and the formula recovers the root. The root quadratic therefore counts **opposite pairs** of roots, not roots.

**Proposition (root count).** For a non-scalar radicand $\tilde Q$, the roots of $\tilde{Ζ}^2=\tilde Q$ are the disjoint union of the opposite pairs $\pm\tilde{Ζ}$ indexed by the non-zero solutions $x$ of the root quadratic $r_{\tilde Q}$:

$$
S^{-1}(\tilde Q)=\bigcup_{\substack{x\neq0\\ r_{\tilde Q}(x)=0}}\ \Bigl\{\pm\Bigl(\sqrt x\,e_t+\frac{\vec Q}{2\sqrt x}\Bigr)\Bigr\}.
$$

In particular the fibre is finite, and its cardinality is twice the number of distinct non-zero solutions of $r_{\tilde Q}$.

*Proof.* The reduction shows that every root has $\mathsf Z_t\neq0$ and $x=\mathsf Z_t^2$ solving $r_{\tilde Q}$; conversely every non-zero solution gives exactly two opposite roots. ∎

The displayed set should be read with a chosen square root $\sqrt x$ of $x$. The number of distinct non-zero solutions is $2$, $1$ or $0$ according to the stratum, as the next section computes.

## The Four Strata Read from the Coefficients

The constant term $-B^2$ governs the solution $x=0$, and the discriminant $16N$ governs the coincidence of the two solutions. Together with the admissibility condition $x\neq0$ these two readings give the four cases. With $\vec Q\neq0$ the reduction applies; this holds automatically on $\Sigma_{11}$ and $\Sigma_{01}$ because $B^2\neq0$, and on $\Sigma_{10}$ it excludes only the scalar line, which is treated in §*The Scalar Line*. On $\Sigma_{00}$ it excludes the origin, which is the trivial nilpotent and is kept in the $\Sigma_{00}$ row.

For each admissible solution $x\neq0$ of $r_{\tilde Q}$, the roots of $\tilde{Ζ}^2=\tilde Q$ are the opposite pair

$$
\tilde{Ζ}_\pm(x)=\pm\left(\sqrt x\,e_t+\frac{\vec Q}{2\sqrt x}\right),
$$

with $\sqrt x$ either square root of $x$. The table below spells out the roots for each stratum; the column $\tilde{Ζ}$ is the result.

| stratum | conditions | admissible $x$ ($r_{\tilde Q}(x)=0$, $x\neq0$) | roots $\tilde{Ζ}=\pm\left(\sqrt{x}\,e_t+\dfrac{\vec Q}{2\sqrt{x}}\right)$ at each admissible $x$ | count | potency |
|---|---|---|---|---:|---|
| $\Sigma_{11}$ | $N\neq0$, $B^2\neq0$ | $x_+=\dfrac{Q_t+\sqrt N}{2}$ and $x_-=\dfrac{Q_t-\sqrt N}{2}$ | two opposite pairs, one at $x_+$ and one at $x_-$ | $4$ | apotent |
| $\Sigma_{10}$ | $N\neq0$, $B^2=0$ | $x=Q_t$ ($x=0$ is lost) | one opposite pair at $x=Q_t$ | $2$ | scaled unipotent |
| $\Sigma_{01}$ | $N=0$, $B^2\neq0$ | $x=\dfrac{Q_t}{2}$ (double) | one opposite pair at $x=Q_t/2$ | $2$ | scaled idempotent |
| $\Sigma_{00}$ | $N=0$, $B^2=0$ | none for $\vec Q\neq0$; no reduction at $\tilde Q=0$ | $\varnothing$ for $\vec Q\neq0$; the whole cone $\Sigma_{00}$ at $\tilde Q=0$ | $0$ (continuum at $\tilde Q=0$) | nilpotent |

Each row is the corresponding case of the two coefficients.

- **$\Sigma_{11}$.** The discriminant $16N$ is non-zero, so there are two distinct solutions. Their product is $-B^2/4\neq0$, so neither is zero. Both are admissible, and each gives an opposite pair: the four roots displayed.
- **$\Sigma_{10}$.** The constant term is $-B^2=0$, so $x=0$ is a solution; the other solution is the sum $Q_t$. Since $N=Q_t^2\neq0$, that other solution is non-zero. The solution $x=0$ is inadmissible, so only $x=Q_t$ contributes, giving the two roots displayed. The disappearance of the pair at $x=0$ is the quadratic's reading of the degeneration of the fibre in $\Sigma_{10}$.
- **$\Sigma_{01}$.** The discriminant $16N$ is zero, so the two solutions coincide at half the sum, $x=Q_t/2$. Since $Q_t^2=N-B^2=-B^2\neq0$, that double solution is non-zero and admissible. It is one admissible value, hence the two roots displayed.
- **$\Sigma_{00}$.** Both coefficients vanish in the sense that $N=0$ and $B^2=0$; then $Q_t^2=N-B^2=0$, so $Q_t=0$ and $\tilde Q=\vec Q$, $r_{\tilde Q}(x)=4x^2$. Its only solution is $x=0$, which is inadmissible for $\vec Q\neq0$. For the non-zero element there is no root, and the fibre is empty; the origin is the trivial nilpotent of $\Sigma_{00}$: there $\vec Q=0$, the reduction fails, and the fibre is the whole square-zero cone $\Sigma_{00}$, as §*The Scalar Line* states.

This is the fibre table of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*, read from the root quadratic. The potency column records the matching stratum: the degeneration of $r_{\tilde Q}$ is the same pair $([N=0],[B^2=0])$ as the degeneration of the characteristic quadratic of $\tilde Q$, where $N$ and $-B^2$ appear as constant term and discriminant in the opposite positions. The exchange is stated and used in *Potency and Fibre Type in the Biquaternion Algebra*.

## Worked Examples

**A regular radial example.** Take $\tilde Q=e_t+\vec e_x$. Then $Q_t=1$, $B^2=1$ and $N=2$, so $\tilde Q\in\Sigma_{11}$ and the root quadratic is

$$
r_{\tilde Q}(x)=4x^2-4x-1 .
$$

Its discriminant is $32=16N$ and its solutions are $x_\pm=(1\pm\sqrt2)/2$. Neither is zero; both are admissible, and they give the four roots

$$
\pm\left(\sqrt{\frac{1+\sqrt2}{2}}\,e_t+\frac{\vec e_x}{2\sqrt{(1+\sqrt2)/2}}\right),
\qquad
\pm\left(\sqrt{\frac{1-\sqrt2}{2}}\,e_t+\frac{\vec e_x}{2\sqrt{(1-\sqrt2)/2}}\right).
$$

The four roots are distinct and lie in $\Sigma_{11}$, in agreement with the first row of the table.

**The regular non-radial witness.** Take $\tilde Q=e_t+\vec e_x+i\vec e_y$. Then $Q_t=1$, $B^2=1+i^2=0$ and $N=1$, and $\vec Q=\vec e_x+i\vec e_y\neq0$, so $\tilde Q\in\Sigma_{10}$ and $\tilde Q$ is a scaled unipotent. The root quadratic is

$$
r_{\tilde Q}(x)=4x^2-4x=4x(x-1),
$$

with solutions $x=0$ and $x=1$. The solution $x=0$ is inadmissible; $x=1$ is admissible and gives the pair

$$
\pm\left(e_t+\frac{\vec e_x+i\vec e_y}{2}\right).
$$

Indeed the vector part $(\vec e_x+i\vec e_y)/2$ is square-zero, so the square of $e_t+(\vec e_x+i\vec e_y)/2$ is $e_t+\vec e_x+i\vec e_y=\tilde Q$. The pair at $x=0$ is lost, and the fibre has the two roots displayed.

**The non-regular radial witness.** Take $\tilde Q=e_t+i\vec e_x$. Then $Q_t=1$, $B^2=-1$ and $N=0$, so $\tilde Q\in\Sigma_{01}$ and $\tilde Q$ is a scaled idempotent. The root quadratic is

$$
r_{\tilde Q}(x)=4x^2-4x+1=(2x-1)^2,
$$

with the double solution $x=1/2$. The double solution is non-zero and admissible; it gives the pair

$$
\pm\frac{1}{\sqrt2}\bigl(e_t+i\vec e_x\bigr),
$$

whose square is $e_t+i\vec e_x$. The two roots of the fibre come from one double solution of the root quadratic.

**A non-zero nilpotent.** Take $\tilde Q=\vec e_x+i\vec e_y$. Then $Q_t=0$ and $B^2=1+i^2=0$, so $\tilde Q\in\Sigma_{00}\setminus\{0\}$ and $\tilde Q$ is nilpotent. The root quadratic is $r_{\tilde Q}(x)=4x^2$, with the single solution $x=0$, which is inadmissible. The fibre is empty, as the fourth row asserts.

## The Scalar Line

The non-scalar reduction uses $\vec Q\neq0$ twice: to deduce $\mathsf Z_t\neq0$ from $2\mathsf Z_t\vec{\mathsf Z}=\vec Q$, and to solve for $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. On the scalar line $\vec Q=0$ it fails, and the fibre changes character. Write $\tilde Q=qe_t$.

If $q\neq0$, then $\tilde Q$ lies on the scalar line of $\Sigma_{10}$. The vector equation $2\mathsf Z_t\vec{\mathsf Z}=0$ factorises: either $\vec{\mathsf Z}=0$ or $\mathsf Z_t=0$. In the first case the scalar equation is $\mathsf Z_t^2=q$, which gives the two scalar roots $\pm\sqrt q\,e_t$. In the second case $\mathsf Z_t=0$, the scalar equation is $-(\vec{\mathsf Z},\vec{\mathsf Z})=q$; its solutions form the pure family $\{ \vec{\mathsf Z}:(\vec{\mathsf Z},\vec{\mathsf Z})=-q\}$, a complex quadric of complex dimension $2$, whose elements are pure and have $B^2(\tilde{Ζ})=-q\neq0$ and $N(\tilde{Ζ})=-q\neq0$, hence lie in $\Sigma_{11}$. So the fibre has two isolated points on the scalar line and a four-real-parameter family in the generic stratum: it is positive-dimensional and it mixes strata. The root quadratic $r_{\tilde Q}(x)=4x^2-4qx=4x(x-q)$ has the single admissible solution $x=q$, which sees only the scalar pair $\pm\sqrt q\,e_t$ and misses the pure family completely. The root quadratic is therefore a statement about the non-scalar reduction only.

If $q=0$, the radicand is the origin $0\in\Sigma_{00}$ and the equation $\tilde{Ζ}^2=0$ is the defining equation of $\Sigma_{00}$: the fibre is the whole square-zero cone, the origin together with the non-zero nilpotents. This is *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*.

The scalar line is not a fifth stratum: it is the scalar line inside $\Sigma_{10}$, and the origin is a point of $\Sigma_{00}$. The full description of these exceptional fibres, including the positive-dimensional families and their strata, is *The Fibre Classification of the Squaring Map of the Biquaternion Algebra* and *The Square Roots of a Nonzero Complex Scalar*.

## The Comparison with the Characteristic Quadratic

For the same radicand $\tilde Q$ the two polynomials are

$$
p_{\tilde Q}(X)=X^2-2Q_tX+N,\qquad
r_{\tilde Q}(x)=4x^2-4Q_tx-B^2 .
$$

They are quadratics in different variables and for different problems: $p_{\tilde Q}$ is a polynomial in an eigenvalue variable and asks for the spectrum of the element; $r_{\tilde Q}$ is a polynomial in the squared scalar part of a root and asks for the fibre of the squaring map. The two invariants $N$ and $B^2$ appear in exchanged roles. In $p_{\tilde Q}$ the constant term is $N$ and the discriminant is $-4B^2$, so the constant term reads Regularity and the discriminant reads Radiality. In $r_{\tilde Q}$ the constant term is $-B^2$ and the discriminant is $16N$, so the constant term reads Radiality and the discriminant reads Regularity. The comparison in full, and its equivalence with the potency classification, is in *Potency and Fibre Type in the Biquaternion Algebra*.

## Summary

For a non-scalar radicand $\tilde Q=Q_te_t+\vec Q$ with $N=Q_t^2+B^2$ and $B^2=Q_x^2+Q_y^2+Q_z^2$:

- the equation $\tilde{Ζ}^2=\tilde Q$ reduces to the root quadratic $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2=0$ in $x=\mathsf Z_t^2$;
- its constant term is $-B^2$ and its discriminant is $16N$; its two solutions have sum $Q_t$ and product $-B^2/4$;
- the admissible solutions are the non-zero ones, and each gives the opposite pair $\pm(\sqrt x\,e_t+\vec Q/(2\sqrt x))$; the fibre size is twice the number of distinct non-zero solutions;
- the four strata are the four degeneration patterns: $\Sigma_{11}$ two distinct non-zero solutions and four roots (apotent); non-scalar $\Sigma_{10}$ the lost $x=0$ and one admissible $x=Q_t$, two roots (scaled unipotent); $\Sigma_{01}$ one double admissible $x=Q_t/2$, two roots (scaled idempotent); $\Sigma_{00}$ the whole stratum is nilpotent: none for $\vec Q\neq0$ (empty fibre) and the whole square-zero cone at the origin;
- on the scalar line $\vec Q=0$ the reduction fails: a non-zero scalar has two scalar roots plus a four-real-parameter pure family in $\Sigma_{11}$, and the origin has the whole square-zero cone as fibre.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | Radicand; non-scalar when $\vec Q\neq0$ |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A candidate square root |
| $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | Quaternionic norm; discriminant of $r_{\tilde Q}$ is $16N$ |
| $B^2=Q_x^2+Q_y^2+Q_z^2=(\vec Q,\vec Q)$ | Square of the vector part; constant term of $r_{\tilde Q}$ is $-B^2$ |
| $x=\mathsf Z_t^2$ | The root-quadratic variable; admissible when $x\neq0$ |
| $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2$ | The root quadratic |
| scalar line | The elements $Q_te_t\in\Sigma_{10}$ with $\vec Q=0$ |
| $\Sigma_{ij}$ | The stratum with $N\neq0$ for $i=1$, $N=0$ for $i=0$, and $B^2\neq0$ for $j=1$, $B^2=0$ for $j=0$ |

## Further Reading

- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral companion $p_{\tilde Q}$ and its coefficients.
- [The Squaring Map of the Biquaternion Algebra](the-squaring-map-of-the-biquaternion-algebra.html), for the map $S$, the square formula and the image.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the master fibre table, the stratum-preservation theorem and the scalar-line exception.
- [The Square Roots of a Non-Scalar Regular Radial Element: Four Square Roots](the-square-roots-of-a-non-scalar-regular-radial-element-four-square-roots.html), for the $\Sigma_{11}$ fibre.
- [The Square Roots of a Scaled Unipotent Non-Radial Element: Two Square Roots](the-square-roots-of-a-jordan-regular-non-radial-element-two-square-roots.html), for the non-scalar $\Sigma_{10}$ fibre and the lost $x=0$.
- [The Square Roots of a Non-Regular Radial Element: Two Square Roots](the-square-roots-of-a-non-regular-radial-element-two-square-roots.html), for the $\Sigma_{01}$ fibre and the double solution.
- [The Square Roots of a Nonzero Nilpotent: The Empty Fibre](the-square-roots-of-a-nonzero-nilpotent-the-empty-fibre.html), for the $\Sigma_{00}\setminus\{0\}$ empty fibre.
- [The Square Roots of a Nonzero Complex Scalar](the-square-roots-of-a-nonzero-complex-scalar.html), for the exceptional scalar-line fibre.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the fibre over the origin.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the two cones and the four strata.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html), for the potency vocabulary.
- [Potency and Fibre Type in the Biquaternion Algebra](potency-and-fibre-type-in-the-biquaternion-algebra.html), for the comparison of the two quadratics and the match with the fibre types.
