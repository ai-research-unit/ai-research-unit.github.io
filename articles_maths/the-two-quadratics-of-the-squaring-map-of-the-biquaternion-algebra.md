# __The Two Quadratics of the Squaring Map of the Biquaternion Algebra__

## Introduction

The squaring map $S(\tilde Q)=\tilde Q^2$ carries two quadratic polynomials. One belongs to the element and reads its spectrum; the other belongs to the equation $\tilde{Ζ}^2=\tilde Q$ and reads the square roots. They are not the same polynomial, and the relation between them is the subject of this article: the constant term of each is the discriminant of the other.

**The two quadratics.** For $\tilde Q=Q_te_t+\vec Q$ the **characteristic quadratic** is

$$
p_{\tilde Q}(X)=X^2-2Q_tX+N,\qquad N=Q_t^2+B^2=\langle\tilde Q\rangle_{\natural};
$$

its discriminant is $-4B^2$. For a root $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ put $x=\mathsf Z_t^2$. For a non-scalar radicand the square-root equation reduces to the **root quadratic**

$$
r_{\tilde Q}(x)=4x^2-4Q_tx-B^2;
$$

its constant term is $-B^2$ and its discriminant is $16N$.

**The duality.** In $p_{\tilde Q}$ the invariant $N$ is the constant term and $B^2$ is the discriminant; in $r_{\tilde Q}$ the invariant $B^2$ is the constant term and $N$ is the discriminant. The two quadratics therefore place the two invariants in opposite roles, and the two vanishings exchange meaning: $N=0$ is a repeated eigenvalue of the element and a repeated $x$-solution of the root equation; $B^2=0$ is a coincident eigenvalue pair of the element and the root solution $x=0$. The fibres of $S$ are classified by the same two bits, read in the dual order.

The result is collected in the table.

| Quantity | Characteristic quadratic $p_{\tilde Q}(X)$ | Root quadratic $r_{\tilde Q}(x)$ |
|---|---|---|
| Variable | $X$, the eigenvalue | $x=\mathsf Z_t^2$ |
| Leading coefficient | $1$ | $4$ |
| Linear coefficient | $-2Q_t$ | $-4Q_t$ |
| Constant term | $N=Q_t^2+B^2$ | $-B^2$ |
| Discriminant | $-4B^2$ | $16N$ |
| Vanishing of $N$ | — | repeated $x$ |
| Vanishing of $B^2$ | coincident eigenvalues | $x=0$ is a solution |

The article is algebraic and form-free. The product, the coefficients and the scalar–vector split are those of *The Complex Four-Dimensional Space* and *The Plain Bilinear Product*. The characteristic polynomial of the $2\times2$ matrix model is $p_{\tilde Q}$; the characteristic polynomial of left multiplication on the four-dimensional complex algebra is $p_{\tilde Q}^2$, so the two readings carry the same roots with the same multiplicities doubled. The spectral theory is *The Spectrum of a Biquaternion*; the fibres are *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*.

## The Characteristic Quadratic

**The characteristic quadratic of an element is $p_{\tilde Q}(X)=X^2-2Q_tX+N$, with discriminant $-4B^2$ and roots $\lambda_\pm=Q_t\pm iB$.**

For $\tilde Q=Q_te_t+\vec Q$ the characteristic polynomial of the $2\times2$ complex matrix $\mathsf M_2(\tilde Q)$ is

$$
p_{\tilde Q}(X)=X^2-(\operatorname{tr}\mathsf M_2(\tilde Q))X+\det\mathsf M_2(\tilde Q)=X^2-2Q_tX+N,
$$

because the trace is $2Q_t$ and the determinant is the quaternionic norm $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$. Its discriminant is

$$
(2Q_t)^2-4N=4Q_t^2-4(Q_t^2+B^2)=-4B^2 .
$$

**Proposition (the roots of the characteristic quadratic).** The roots of $p_{\tilde Q}$ are

$$
\lambda_\pm=Q_t\pm iB,\qquad B^2=(\vec Q,\vec Q),
$$

with $B$ a square root of $B^2$; they coincide exactly when $B^2=0$, and their product is $N$, so a zero eigenvalue occurs exactly when $N=0$.

**Proof.** The quadratic formula gives

$$
\lambda_\pm=\frac{2Q_t\pm\sqrt{-4B^2}}{2}=Q_t\pm iB .
$$

The product is $\lambda_+\lambda_-=Q_t^2-(iB)^2=Q_t^2+B^2=N$ and the difference is $2iB$, whose square is $-4B^2$, which vanishes exactly when $B^2=0$.

Thus the two invariants read the two degenerations of the spectrum: $B^2=0$ makes the eigenvalues coincide, and $N=0$ puts an eigenvalue at zero. The Cayley--Hamilton identity $\tilde Q^2-2Q_t\tilde Q+Ne_t=0$ is the same statement at the level of the algebra; the two statements are compared in *The Spectrum of a Biquaternion*.

## The Root Quadratic

**For a non-scalar radicand $\tilde Q=Q_te_t+\vec Q$ the square-root equation reduces, with $x=\mathsf Z_t^2$, to $4x^2-4Q_tx-B^2=0$, whose constant term is $-B^2$ and whose discriminant is $16N$.**

Write the root in scalar and vector parts,

$$
\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z},\qquad \vec{\mathsf Z}=\mathsf Z_x\vec e_x+\mathsf Z_y\vec e_y+\mathsf Z_z\vec e_z,
$$

with all coefficients in $\mathbb{C}$. The product formula gives

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t+2\mathsf Z_t\vec{\mathsf Z}.
$$

Equating $\tilde{Ζ}^2$ to $\tilde Q=Q_te_t+\vec Q$ splits the equation into two:

$$
2\mathsf Z_t\vec{\mathsf Z}=\vec Q\qquad\text{(the vector part)},
$$

$$
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=Q_t\qquad\text{(the scalar part)} .
$$

When $\vec Q\neq0$ the vector equation forces $\mathsf Z_t\neq0$ and $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. Substituting into the scalar equation and using $(\vec Q/(2\mathsf Z_t),\vec Q/(2\mathsf Z_t))=B^2/(4\mathsf Z_t^2)$ gives

$$
\mathsf Z_t^2-\frac{B^2}{4\mathsf Z_t^2}=Q_t .
$$

Multiplying by $4x$ with $x=\mathsf Z_t^2\neq0$ gives the root quadratic

$$
\boxed{\;4x^2-4Q_tx-B^2=0\;}.
$$

Its constant term is $-B^2$, its linear coefficient is $-4Q_t$, and its discriminant is

$$
(-4Q_t)^2-4\cdot4\cdot(-B^2)=16Q_t^2+16B^2=16N .
$$

The two solutions are

$$
x_\pm=\frac{4Q_t\pm4\sqrt N}{8}=\frac{Q_t\pm\sqrt N}{2},
$$

the square root of $N$ being any one of its two square roots; the choice only exchanges $x_+$ and $x_-$. The solution $x=0$ occurs exactly when the constant term vanishes, that is $B^2=0$; the two solutions coincide exactly when the discriminant vanishes, that is $N=0$.

**Remark (why $x$ and not $\mathsf Z_t$).** The scalar equation is even in $\mathsf Z_t$ once the vector part is eliminated, so it is naturally an equation in the square $x=\mathsf Z_t^2$. Each non-zero solution $x$ gives the two scalar parts $\mathsf Z_t=\pm\sqrt x$ and hence the two opposite roots $\pm\tilde{Ζ}$; the solution $x=0$ gives no root, because a root of a non-scalar radicand has $\mathsf Z_t\neq0$. This is the mechanism by which the root quadratic counts pairs of roots, and why its lost solution at $x=0$ removes a pair.

## The Duality

**Theorem (the constant–discriminant exchange).** For every $\tilde Q=Q_te_t+\vec Q$ with $\vec Q\neq0$ the characteristic quadratic and the root quadratic are

$$
p_{\tilde Q}(X)=X^2-2Q_tX+N,\qquad r_{\tilde Q}(x)=4x^2-4Q_tx-B^2,
$$

and the two invariants occupy opposite positions:

$$
\operatorname{const}p_{\tilde Q}=N,\qquad \operatorname{disc}p_{\tilde Q}=-4B^2,
$$

$$
\operatorname{const}r_{\tilde Q}=-B^2,\qquad \operatorname{disc}r_{\tilde Q}=16N.
$$

**Proof.** The identities are the computations of §*The Characteristic Quadratic* and §*The Root Quadratic*.

**Corollary (the two vanishing conditions).** For a non-scalar radicand:

- $N=0$ holds exactly when the element has a zero eigenvalue ($p_{\tilde Q}$ has a zero root) and exactly when the root quadratic has a repeated solution ($r_{\tilde Q}$ has zero discriminant).
- $B^2=0$ holds exactly when the element has coincident eigenvalues ($p_{\tilde Q}$ has zero discriminant) and exactly when the root quadratic has $x=0$ as a solution.

The duality is collected in the table.

| Condition | In $p_{\tilde Q}$ | In $r_{\tilde Q}$ | Fibre consequence |
|---|---|---|---|
| $N=0$ | a root is $0$ | the two $x$-solutions coincide | two roots (or none if $B^2=0$) |
| $B^2=0$ | the roots coincide | $x=0$ is a solution | one pair of roots is lost |

The table is the bridge between the two classifications: the spectral classification of *The Spectrum of a Biquaternion* and the fibre classification of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra* read the same pair $(N,B^2)$ with the two bits exchanged. The same bridge is the content of *Potency and Fibre Type in the Biquaternion Algebra*, where the four strata of regularity and radiality are matched to the four non-scalar fibre types.

## Summary

For $\tilde Q=Q_te_t+\vec Q$ with $N=Q_t^2+B^2$ and $B^2=Q_x^2+Q_y^2+Q_z^2$:

- The characteristic quadratic is $p_{\tilde Q}(X)=X^2-2Q_tX+N$, with discriminant $-4B^2$ and roots $\lambda_\pm=Q_t\pm iB$.
- For $\vec Q\neq0$ the root quadratic in $x=\mathsf Z_t^2$ is $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2$, with constant term $-B^2$, discriminant $16N$ and solutions $x_\pm=(Q_t\pm\sqrt N)/2$.
- The constant term and discriminant are exchanged: $N$ is the constant term of $p_{\tilde Q}$ and the discriminant of $r_{\tilde Q}$; $B^2$ is the discriminant of $p_{\tilde Q}$ and the constant term of $r_{\tilde Q}$.
- $N=0$ is a zero eigenvalue and a repeated $x$-solution; $B^2=0$ is a pair of coincident eigenvalues and the root solution $x=0$.
- The scalar line $\vec Q=0$ is excluded, because the elimination $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$ divides by $\vec Q$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | Biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | Generic element and radicand |
| $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | Quaternionic norm; constant term of $p_{\tilde Q}$, discriminant $/16$ of $r_{\tilde Q}$ |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square; discriminant $-4$ of $p_{\tilde Q}$, constant term $-1$ of $r_{\tilde Q}$ |
| $p_{\tilde Q}(X)=X^2-2Q_tX+N$ | Characteristic quadratic |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A square root of $\tilde Q$ |
| $x=\mathsf Z_t^2$ | Square of the scalar part of a root |
| $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2$ | Root quadratic, valid for $\vec Q\neq0$ |
| $x_\pm=\tfrac12(Q_t\pm\sqrt N)$ | Its two solutions |

## Further Reading

- [The Squaring Map of the Biquaternion Algebra](the-squaring-map-of-the-biquaternion-algebra.html), for the map and its image.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the fibres read from the root quadratic.
- [The Spectrum of a Biquaternion](the-spectrum-of-a-biquaternion.html), for the characteristic quadratic and its roots.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the two invariants as the two strata conditions.
- [Potency and Fibre Type in the Biquaternion Algebra](potency-and-fibre-type-in-the-biquaternion-algebra.html), for the synthesis of the two classifications.
