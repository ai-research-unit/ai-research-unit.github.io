# __Radiality and the Four Strata in the Plane of a Chosen Axis__

## Introduction

The biquaternion algebra carries two invariants of an element, the square of the vector part $B^2$ and the quaternion norm $N$, and the two conditions cut the four strata. This article
computes both invariants on the plane of a chosen axis, proves that the radiality of $\mathbb{B}$ restricts to the radiality of the reduced layer, and reads the four strata on the plane. The
result is that radiality survives the reduction: an element of the plane is radial in $\mathbb{B}$ exactly when its reduced image is radial in $\mathbb{B}_{\mathrm{red}}$.

**Question.** What do $B^2$ and $N$ become on the plane $\mathbb{A}_{\vec u_{\mathrm r}}$, and which strata of $\mathbb{B}$ meet the plane?

**Answer.** For $X=a e_t+b S$ with $S=i\vec u_{\mathrm r}$: $B^{2}=-b^{2}$, $N=a^{2}-b^{2}$, and the characteristic polynomial is $X^{2}-2aX+(a^{2}-b^{2})=(X-a)^{2}-b^{2}$ with the roots $a\pm b$. The
element is radial exactly when $b\neq0$; the plane contains the strata $\Sigma_{11}$ (generic), $\Sigma_{01}$ (the two idempotent lines minus zero), $\Sigma_{10}$ (the scalar line minus zero) and
$\Sigma_{00}$ (the origin alone); the dual-number row never occurs on the plane, because the plane has no non-zero nilpotent; and the four sets agree with the four strata of
$\mathbb{B}_{\mathrm{red}}$ under the isomorphism.

## The Two Invariants on the Plane

**Conventions.** $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ and
$$
B^{2}=\vec Q\cdot\vec Q=Q_x^{2}+Q_y^{2}+Q_z^{2},\qquad \vec Q^{2}=-B^{2}e_t,\qquad N=\tilde Q^{\natural}\tilde Q=Q_t^{2}+B^{2},
$$
the corpus's conventions of [The Spectrum of a Biquaternion](the-spectrum-of-a-biquaternion.html) and [The Characteristic Quadratic of the Biquaternion
Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html). The element is **radial** when $B^2\neq0$ and **non-radial** when $B^2=0$.

**Theorem (the invariants).** For $X=a e_t+b S$ with $S=i\vec u_{\mathrm r}$ and $\vec u_{\mathrm r}$ a real unit pure element,
$$
\vec X=b i\vec u_{\mathrm r},\qquad B^{2}=-b^{2},\qquad N=a^{2}-b^{2}.
$$
*Proof.* $\vec X$ is the vector part of $bS$, that is $b i\vec u_{\mathrm r}$; with the axis real and unit, $\vec u_{\mathrm r}\cdot\vec u_{\mathrm r}=1$, so
$B^{2}=(b i)^{2}(\vec u_{\mathrm r}\cdot\vec u_{\mathrm r})=-b^{2}$. Then $N=Q_t^{2}+B^{2}=a^{2}-b^{2}$, with $Q_t=a$. Equivalently $X^{\natural}=a e_t-b S$ and
$X^{\natural}X=a^{2}-b^{2}S^{2}=(a^{2}-b^{2})e_t$.

**Theorem (the characteristic polynomial).** The characteristic polynomial of $X$ is
$$
p_X(\lambda)=\lambda^{2}-2a\lambda+(a^{2}-b^{2})=(\lambda-a)^{2}-b^{2},
$$
with the two roots $\lambda_\pm=a\pm b$; equivalently $\lambda_\pm=a\pm iB$ with $B$ a square root of $-b^{2}$.
*Proof.* Substitute $Q_t=a$ and $B^{2}=-b^{2}$ in $\lambda^{2}-2Q_t\lambda+N$ of [The Spectrum of a Biquaternion](the-spectrum-of-a-biquaternion.html); expanding
$(\lambda-a)^{2}-b^{2}$ gives the same polynomial.

**The radial criterion on the plane.**
$$
X\ \text{radial}\iff B^{2}\neq0\iff b\neq0\iff a+b\neq a-b\iff\lambda_+\neq\lambda_- .
$$
*Proof.* $B^{2}=-b^{2}$ vanishes exactly when $b=0$; the roots $a\pm b$ are distinct exactly when $b\neq0$.

**The non-radial elements of the plane** are the scalar line $\mathbb{C}e_t=\{a e_t:\ a\in\mathbb{C}\}$, on which $B^{2}=0$ and $N=a^{2}$.

**The sign.** On the real plane $\{a e_t+b S:\ a,b\in\mathbb{R}\}$ — the Hermitian slice of the plane — the invariant is $B^{2}=-b^{2}\le0$, strictly negative for $b\neq0$, and the roots $a\pm b$
are real: the Hermitian elements of the plane are radial off the scalar line. For $b$ purely imaginary the sign of $B^{2}$ is positive. The predicate is $B^{2}\neq0$ in both cases, which is
the corpus's radiality and not a new one.

## The Four Strata on the Plane

**The strata.** For the biquaternion algebra the four strata are
$$
\Sigma_{11}=\{N\neq0,\ B^{2}\neq0\},\quad
\Sigma_{01}=\{N=0,\ B^{2}\neq0\},\quad
\Sigma_{10}=\{N\neq0,\ B^{2}=0\},\quad
\Sigma_{00}=\{N=0,\ B^{2}=0\},
$$
of [The Four Strata of N-Regularity and Radiality](the-four-strata-of-n-regularity-and-radiality.html).

**Theorem (the strata on the plane).** With $X=a e_t+b S$,

| stratum | condition on $(a,b)$ | the set in the plane |
|---|---|---|
| $\Sigma_{11}$ | $b\neq0$, $a\neq\pm b$ | the generic points, $a\pm b\neq0$ and $b\neq0$ |
| $\Sigma_{01}$ | $a=\pm b$, $b\neq0$ | the two idempotent lines minus zero: $2b\tilde\Pi_{\mathrm{id},++}$ and $-2b\tilde\Pi_{\mathrm{id},--}$ |
| $\Sigma_{10}$ | $b=0$, $a\neq0$ | the scalar line minus zero |
| $\Sigma_{00}$ | $b=0$, $a=0$ | the origin alone |

*Proof.* $N=a^{2}-b^{2}=(a+b)(a-b)$ and $B^{2}=-b^{2}$. $N=0$ with $b\neq0$ gives $a=\pm b$; $a=b$ gives $X=b(e_t+S)=2b\tilde\Pi_{\mathrm{id},++}$ and $a=-b$ gives
$X=b(-e_t+S)=-2b\tilde\Pi_{\mathrm{id},--}$. The two remaining rows are the vanishing conditions on $b$ and $a$.

**Theorem (no dual-number row on the plane).** The centraliser of $X=a e_t+b S$ is
$$
C(X)=
\begin{cases}
\mathbb{B}, & b=0,\\
\mathbb{A}_{\vec u_{\mathrm r}}, & b\neq0,
\end{cases}
$$
and the plane contains no non-zero nilpotent; in particular the dual-number row $\mathbb{C}[\varepsilon]/(\varepsilon^{2})$ never occurs for an element of the plane.
*Proof.* For $b=0$ the element is scalar and its centraliser is the whole algebra. For $b\neq0$ the element is non-central with vector part $b i\vec u_{\mathrm r}$, so its centraliser is
$\mathbb{C}e_t\oplus\mathbb{C}(b i\vec u_{\mathrm r})=\mathbb{C}e_t\oplus\mathbb{C}S=\mathbb{A}_{\vec u_{\mathrm r}}$ by the three-row theorem of [The Centraliser in the Biquaternion
Algebra](the-centraliser-in-the-biquaternion-algebra.html). A nilpotent satisfies $X^{2}=0$, hence $a^{2}+b^{2}=0$ and $2ab=0$, hence $a=b=0$.

**Theorem (the plane is the centraliser of every radial element in it).** For $b\neq0$ the plane is $C(X)$; conversely an element whose centraliser is the plane is a scalar multiple of $e_t$
plus a scalar multiple of $S$, that is lies in the plane. The plane is therefore exactly the centraliser of each of its own radial elements.

## Radiality Survives the Reduction

**The dictionary.** Under the isomorphism $\phi$ of [The Plane of a Chosen Axis: The Copy of the Reduced Algebra](the-plane-of-a-chosen-axis-the-copy-of-the-reduced-algebra.html) the element $X=a e_t+b S$
corresponds to the reduced element with
$$
Q_t=a,\qquad Q_r=i b,\qquad Q_+ =Q_t-iQ_r=a+b,\qquad Q_-=Q_t+iQ_r=a-b .
$$

**Theorem (the agreement).** On the plane the two theories of radiality coincide:
$$
B^{2}\neq0\ \text{in }\mathbb{B}\quad\Longleftrightarrow\quad b\neq0\quad\Longleftrightarrow\quad Q_r\neq0\quad\Longleftrightarrow\quad Q_+\neq Q_-\ \text{in }\mathbb{B}_{\mathrm{red}} .
$$
Moreover the reduced norm and the reduced discriminant restrict to the biquaternion invariants:
$$
\nu(X)=Q_+Q_-=a^{2}-b^{2}=N,\qquad (Q_+-Q_-)^{2}=4b^{2}=-4B^{2}.
$$
*Proof.* $B^{2}=-b^{2}$, $Q_r=i b$, and $Q_+-Q_-=2b$; the reduced criterion is *regular iff $Q_r\neq0$, that is $Q_+\neq Q_-$* of [Radial and Non-Radial Splits in the Reduced
Biquaternion Algebra](radial-and-non-radial-splits-in-the-reduced-biquaternion-algebra.html). The norm is $Q_+Q_-=(a+b)(a-b)$.

**The four strata agree.** Under the same isomorphism the four strata of $\mathbb{B}_{\mathrm{red}}$ of [The Four Strata of the Reduced Biquaternion
Algebra](the-four-strata-of-the-reduced-biquaternion-algebra.html) become the four rows of the table above:

| reduced stratum | condition | the set in the plane |
|---|---|---|
| $\Sigma_{11}$: $Q_\pm\neq0$, $Q_+\neq Q_-$ | $a\pm b\neq0$, $b\neq0$ | the generic points |
| $\Sigma_{01}$: $Q_+Q_-=0$, $Q_+\neq Q_-$ | $a=\pm b$, $b\neq0$ | the two idempotent lines minus zero |
| $\Sigma_{10}$: $Q_+=Q_-\neq0$ | $b=0$, $a\neq0$ | the scalar line minus zero |
| $\Sigma_{00}$: $Q_+=Q_-=0$ | $a=b=0$ | the origin |

**The statement of the section.** *The plane of a chosen axis carries the corpus's radiality, and the radiality it carries is the radiality of the reduced layer: $B^{2}\neq0$ on the plane is the
reduced condition $Q_r\neq0$, the reduced norm is $N$, and the four strata correspond row by row.* This is the algebraic form of the remark that the reduction retains radiality, as at the
Peirce basis.

## Summary

- For $X=a e_t+b S$: $\vec X=b i\vec u_{\mathrm r}$, $B^{2}=-b^{2}$, $N=a^{2}-b^{2}$, $p_X(\lambda)=(\lambda-a)^{2}-b^{2}$, roots $a\pm b$.
- Radial $\iff b\neq0$; the non-radial part of the plane is the scalar line.
- Strata on the plane: $\Sigma_{11}$ generic; $\Sigma_{01}$ the two idempotent lines minus zero; $\Sigma_{10}$ the scalar line minus zero; $\Sigma_{00}$ the origin.
- No non-zero nilpotent in the plane; the dual-number row never occurs; $C(X)=\mathbb{A}_{\vec u_{\mathrm r}}$ for $b\neq0$ and $\mathbb{B}$ for $b=0$.
- Under $\phi$: $Q_t=a$, $Q_r=i b$, $Q_\pm=a\pm b$; $\nu=N$; $(Q_+-Q_-)^2=-4B^2$; the four strata agree.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$ | the square of the vector part, corpus convention |
| $N=Q_t^{2}+B^{2}$ | the quaternion norm |
| $X=a e_t+b S$ | a general element of the plane |
| $Q_t=a$, $Q_r=i b$ | its reduced coordinates |
| $Q_\pm=Q_t\mp iQ_r=a\pm b$ | the reduced idempotent coordinates |

## Further Reading

- [Radial and Non-Radial Splits in the Reduced Biquaternion Algebra](radial-and-non-radial-splits-in-the-reduced-biquaternion-algebra.html), the reduced radial criterion.
- [Relations between the Reduced Norm and the N-Regular and Radial Strata](relations-between-the-reduced-norm-and-the-n-regular-and-radial-strata.html), the two reduced invariants compared.
- [The Four Strata of the Reduced Biquaternion Algebra](the-four-strata-of-the-reduced-biquaternion-algebra.html), the reduced strata.
- [The Four Strata of N-Regularity and Radiality](the-four-strata-of-n-regularity-and-radiality.html), the biquaternion strata.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), the invariants in general.
