# __The Characteristic Quadratic of the Biquaternion Algebra__

## Introduction

The squaring map $S(\tilde Q)=\tilde Q^2$ has a spectral reading. The eigenvalues of an element $\tilde Q$ are the scalars $\lambda$ for which $\tilde Q-\lambda e_t$ is not invertible, and they are the roots of one degree-two polynomial, the **characteristic quadratic**. This article isolates that polynomial and reads from its coefficients the stratum of the element. The quadratic of the square-root equation $\tilde{Ζ}^2=\tilde Q$ is a different polynomial, in a different variable; it belongs to *The Root Quadratic of the Squaring Map of the Biquaternion Algebra*. The comparison of the two polynomials, and the match between the potency classification and the fibre classification that results from it, is the subject of *Potency and Fibre Type in the Biquaternion Algebra*.

For $\tilde Q=Q_te_t+\vec Q$ the characteristic quadratic is

$$
p_{\tilde Q}(X)=X^2-2Q_tX+N,\qquad N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2,
$$

where $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q$ is the quaternionic norm and $B^2=Q_x^2+Q_y^2+Q_z^2$ is the square of the vector part. The constant term and the discriminant of $p_{\tilde Q}$ are exactly the two invariants of the algebra. The constant term is $N$: it vanishes exactly when one eigenvalue is zero, and therefore exactly on the null cone $\mathcal N=\{N=0\}$, the locus of the non-invertible elements. The discriminant is $-4B^2$: it vanishes exactly when the two eigenvalues coincide, and therefore exactly on the non-radial cone $\mathcal S=\{B^2=0\}$. The four strata of regularity and radiality are consequently the four degeneration patterns of $p_{\tilde Q}$, and by *The Potencies of the Four Strata* the same four patterns are the four potency classes.

The full spectral theory — eigenvalue vectors, spectral idempotents, the spectral theorem — is *The Spectrum of a Biquaternion*. The strata as sets, the two cones and the partition are *Introduction to the Four Strata of Regularity and Radiality*; the potency definitions and their proofs are *The Potencies of the Four Strata*; the fibre side is *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_x\vec e_y=\vec e_z$ and $\vec e_k^2=-e_t$; $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ and all coordinates in $\mathbb{C}$; the quaternion conjugation is ${}^{\natural}$, $\tilde Q^{\natural}=Q_te_t-\vec Q$, and $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q=Q_t^2+B^2$. Put $(\vec Q,\vec Q)=Q_x^2+Q_y^2+Q_z^2=B^2$ and $\vec Q^2=-B^2e_t$. The null cone is $\mathcal N=\{N=0\}$ and the non-radial cone is $\mathcal S=\{B^2=0\}$. The four strata are

$$
\Sigma_{11}=\{N\neq0,\ B^2\neq0\},\quad
\Sigma_{10}=\{N\neq0,\ B^2=0\},\quad
\Sigma_{01}=\{N=0,\ B^2\neq0\},\quad
\Sigma_{00}=\{N=0,\ B^2=0\},
$$

and $\Sigma_{10}$ is the disjoint union of its scalar line $\Sigma_{10}^{\mathrm{s}}=\{Q_te_t:Q_t\neq0\}$ and its Jordan part $\Sigma_{10}^{\mathrm{J}}=\{N\neq0,\ B^2=0,\ \vec Q\neq0\}$.

## The Spectral Criterion and the Quadratic

Recall the eigenvalue problem of *The Spectrum of a Biquaternion*. A scalar $\lambda\in\mathbb{C}$ is an **eigenvalue** of $\tilde Q$ when $\tilde Q-\lambda e_t$ is not invertible in the plain product. The quaternionic norm decides that invertibility. Conjugating $\tilde Q-\lambda e_t=(Q_t-\lambda)e_t+\vec Q$ gives $(Q_t-\lambda)e_t-\vec Q$ because the conjugation is $\mathbb{C}$-linear, and therefore

$$
(\tilde Q-\lambda e_t)^{\natural}(\tilde Q-\lambda e_t)
=\bigl((Q_t-\lambda)^2+B^2\bigr)e_t
=\bigl((\lambda-Q_t)^2+B^2\bigr)e_t .
$$

By the theorem of *Introduction to the Four Strata of Regularity and Radiality*, an element is invertible exactly when its quaternionic norm is non-zero. Hence $\tilde Q-\lambda e_t$ is invertible exactly when the scalar $(\lambda-Q_t)^2+B^2$ is non-zero, and

$$
\lambda\text{ is an eigenvalue of }\tilde Q
\iff
(\lambda-Q_t)^2+B^2=0 .
$$

This is the spectral criterion, and it is already a quadratic equation in $\lambda$.

**Definition (the characteristic quadratic).** The polynomial

$$
p_{\tilde Q}(X)=(X-Q_t)^2+B^2=X^2-2Q_tX+Q_t^2+B^2=X^2-2Q_tX+N
$$

is the **characteristic quadratic** of $\tilde Q$. Its roots are the eigenvalues of $\tilde Q$.

The coefficient of $X$ is $-2Q_t$, twice the scalar part of the element; the constant term is the quaternionic norm $N$. The leading coefficient is $1$ because the polynomial is monic. In the $2\times2$ complex matrix model $\mathsf{M}_2(\tilde Q)$ of *The Spectrum of a Biquaternion*, the trace is $2Q_t$ and the determinant is $N$, so $p_{\tilde Q}$ is also the characteristic polynomial of $\mathsf{M}_2(\tilde Q)$. The left multiplication $L_{\tilde Q}$ on the four-dimensional complex algebra has characteristic polynomial $p_{\tilde Q}^2$: the regular representation of $\mathsf{M}_2(\mathbb{C})$ consists of two copies of the defining two-dimensional module, so each eigenvalue occurs in $L_{\tilde Q}$ with its multiplicity doubled. The two polynomials $p_{\tilde Q}$ and $p_{\tilde Q}^2$ have the same roots, and the unqualified object is the monic degree-two polynomial $p_{\tilde Q}$.

**Proposition (the roots).** Let $B$ be a fixed complex square root of $B^2=(\vec Q,\vec Q)$. The roots of $p_{\tilde Q}$ are

$$
\lambda_\pm=Q_t\pm iB .
$$

They satisfy

$$
\lambda_++\lambda_-=2Q_t,\qquad
\lambda_+\lambda_-=N,\qquad
(\lambda_+-\lambda_-)^2=-4B^2 .
$$

In particular $0$ is a root of $p_{\tilde Q}$ exactly when $N=0$, and the two roots coincide exactly when $B^2=0$.

*Proof.* The quadratic formula applied to $(X-Q_t)^2+B^2=0$ gives $X=Q_t\pm\sqrt{-B^2}=Q_t\pm iB$. The sum is $2Q_t$, and the product is $(Q_t+iB)(Q_t-iB)=Q_t^2+B^2=N$. The difference of the roots is $2iB$, whose square is $-4B^2$. Finally $0$ is a root exactly when $p_{\tilde Q}(0)=N=0$, and the difference of the roots vanishes exactly when $B^2=0$. ∎

The choice of square root $B$ is immaterial: replacing $B$ by $-B$ exchanges $\lambda_+$ and $\lambda_-$ and leaves $p_{\tilde Q}$, its unordered root set, its constant term and its discriminant unchanged. Note also that $B^2$ is complex and can vanish for a non-zero vector part, so the roots $\lambda_\pm$ need not be real.

**Remark (the discriminant).** The discriminant of $p_{\tilde Q}$ is

$$
\operatorname{disc}p_{\tilde Q}=(-2Q_t)^2-4N
=4Q_t^2-4(Q_t^2+B^2)=-4B^2 .
$$

The vanishing of the discriminant is therefore the vanishing of the vector square $B^2$, and nothing else.

## The Two Coefficients and the Four Strata

The two conditions of regularity and radiality are read from the constant term and the discriminant of $p_{\tilde Q}$. The linear coefficient $-2Q_t$ is the trace and does not enter either condition.

**The constant term is Regularity.** Since $p_{\tilde Q}(0)=N$, and since $N=\tilde Q^{\natural}\tilde Q$ is non-zero exactly when $\tilde Q$ is invertible, with inverse $\tilde Q^{\natural}/N$, the constant term vanishes exactly on the null cone $\mathcal N$:

$$
N=0
\iff
p_{\tilde Q}(0)=0
\iff
0\text{ is a root of }p_{\tilde Q}
\iff
\tilde Q\text{ is Non-Regular}
\iff
\tilde Q\in\mathcal N .
$$

So the constant term of the characteristic quadratic is the regularity bit: it is non-zero precisely on the Regular set $\{N\neq0\}=\Sigma_{11}\sqcup\Sigma_{10}$.

**The discriminant is Radiality.** A quadratic over $\mathbb{C}$ has a repeated root exactly when its discriminant vanishes, and the discriminant of $p_{\tilde Q}$ is $-4B^2$. Hence

$$
B^2=0
\iff
\operatorname{disc}p_{\tilde Q}=0
\iff
\text{the two roots of }p_{\tilde Q}\text{ coincide}
\iff
\tilde Q\text{ is Non-Radial}
\iff
\tilde Q\in\mathcal S .
$$

So the discriminant of the characteristic quadratic is the radiality bit: it is non-zero precisely on the Radial set $\{B^2\neq0\}=\Sigma_{11}\sqcup\Sigma_{01}$.

**The two conditions are independent.** The witnesses of *Introduction to the Four Strata of Regularity and Radiality* are

$$
\tilde Q=e_t+i\vec e_x:\quad N=0,\quad B^2=-1,
\qquad
\tilde Q=e_t+\vec e_x+i\vec e_y:\quad N=1,\quad B^2=0 .
$$

The first is in $\Sigma_{01}$ (non-regular, radial), the second in $\Sigma_{10}$ (regular, non-radial). Thus neither condition implies the other, and all four combinations of the values of $N$ and $B^2$ occur.

**The four degeneration patterns.** The pair of bits (constant term zero or not, discriminant zero or not) has four values, and these four values are the four strata. The roots are $\lambda_\pm=Q_t\pm iB$, so the two bits also determine their values and their pattern. The table records the roots of each stratum; the potency column is justified after the table.

| stratum | conditions | roots of $p_{\tilde Q}(X)=(X-Q_t)^2+B^2$ | root pattern | potency |
|---|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $B^2\neq0$ | $Q_t+iB$, $Q_t-iB$ | two distinct non-zero roots ($\lambda_+\neq\lambda_-$) | apotent |
| $\Sigma_{10}$ | $N\neq0$, $B^2=0$ | $Q_t$ (double) | one double non-zero root | scaled unipotent |
| $\Sigma_{01}$ | $N=0$, $B^2\neq0$ | $0$, $2Q_t$ | two distinct roots, exactly one of them $0$ | scaled idempotent |
| $\Sigma_{00}$ | $N=0$, $B^2=0$ | $0$ (double) | one double root at $0$ | nilpotent |

The four patterns are exactly the four degeneration patterns of a monic quadratic over $\mathbb{C}$: two distinct roots, neither zero; a double non-zero root; two distinct roots with one zero; and a double root at zero. There is no fifth pattern. Consequently the characteristic quadratic separates the four strata, and each stratum occurs as its own pattern.

**Why the potency names.** The four names are the potency classes of *The Potencies of the Four Strata*, and the characteristic quadratic determines which one occurs. The four cases are read from the polynomial together with the Cayley--Hamilton identity $\tilde Q^2-2Q_t\tilde Q+Ne_t=0$, which is the characteristic quadratic evaluated at $\tilde Q$.

- On $\Sigma_{00}$, the conditions $N=0$ and $B^2=0$ give $Q_t^2=N-B^2=0$, hence $Q_t=0$ and $p_{\tilde Q}=X^2$. The Cayley--Hamilton identity then gives $\tilde Q^2=0$, so $\tilde Q$ is nilpotent.
- On $\Sigma_{01}$, the polynomial is $p_{\tilde Q}(X)=X(X-2Q_t)$, with $2Q_t\neq0$ because $Q_t^2=-B^2\neq0$, and its roots are $0$ and $2Q_t$. Cayley--Hamilton gives $\tilde Q^2=2Q_t\tilde Q$, so $\tilde Q_{\mathrm{id}}=\tilde Q/(2Q_t)$ satisfies $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$; and $\tilde Q_{\mathrm{id}}$ is neither $0$ nor $e_t$, because $\vec Q\neq0$ (from $B^2\neq0$). Thus $\tilde Q$ is a scaled idempotent.
- On $\Sigma_{10}$, the polynomial is $p_{\tilde Q}(X)=(X-Q_t)^2$, with $Q_t\neq0$ because $Q_t^2=N\neq0$. Cayley--Hamilton reads $(\tilde Q-Q_te_t)^2=0$, so $\tilde Q/Q_t=e_t+(\tilde Q-Q_te_t)/Q_t$ is unipotent and $\tilde Q$ is a scaled unipotent.
- On $\Sigma_{11}$, the polynomial is squarefree with non-zero constant term, so its two roots are distinct and non-zero. Multiplication of $\tilde Q$ by a non-zero scalar $\alpha$ multiplies both $N$ and $B^2$ by $\alpha^2$ and therefore preserves both predicates; a non-zero scalar multiple of an element of $\Sigma_{11}$ stays in $\Sigma_{11}$. The three other strata are exactly the nilpotents, the scaled idempotents and the scaled unipotents, so no non-zero scalar multiple of $\tilde Q$ is nilpotent, idempotent or unipotent: $\tilde Q$ is apotent.

The converse statements — that every nilpotent, every scaled idempotent and every scaled unipotent lies in $\Sigma_{00}$, $\Sigma_{01}$ and $\Sigma_{10}$ respectively — together with the full definitions, are in *The Potencies of the Four Strata*, §*The Potency of Each Stratum*.

**Corollary (the characteristic quadratic classifies the potencies).** The potency class of $\tilde Q$ is determined by the pair

$$
\bigl([p_{\tilde Q}(0)=0],\ [\operatorname{disc}p_{\tilde Q}=0]\bigr)
=
\bigl([N=0],\ [B^2=0]\bigr),
$$

that is, by the degeneration pattern of its characteristic quadratic. The four patterns are $\Sigma_{11}$: apotent; $\Sigma_{10}$: scaled unipotent; $\Sigma_{01}$: scaled idempotent; $\Sigma_{00}$: nilpotent.

*Proof.* The four cases are the four rows of the table and the calculations above. ∎

## What the Characteristic Quadratic Does Not See

The characteristic quadratic separates the four strata and stops there. On $\Sigma_{10}$ the polynomial is $(X-Q_t)^2$ both on the scalar line $\Sigma_{10}^{\mathrm{s}}$ and on the Jordan part $\Sigma_{10}^{\mathrm{J}}$; on $\Sigma_{00}$ it is $X^2$ both at the origin and on the non-zero nilpotents. The missing distinctions are read from the minimal polynomial: $X-Q_t$ on $\Sigma_{10}^{\mathrm{s}}$ against $(X-Q_t)^2$ on $\Sigma_{10}^{\mathrm{J}}$, and $X$ at the origin against $X^2$ on $\Sigma_{00}\setminus\{0\}$. This is the refinement of the chain of invariants of *Introduction to the Four Strata of Regularity and Radiality*, §*The Chain of Invariants*: the norm has two degeneration types, the characteristic polynomial has four (the sectors, that is the strata), and the minimal polynomial has six (the strata with the scalar/Jordan split of $\Sigma_{10}$ and the origin/nilpotent split of $\Sigma_{00}$). The four minimal polynomials are recorded in *The Spectrum of a Biquaternion*, §*The Four Minimal Polynomials*.

In particular the characteristic quadratic is blind to the vector part of the element beyond the value of $B^2$: the scalar $Q_te_t$ and the Jordan element $Q_te_t+\vec Q_{\mathrm{nil}}$, with $\vec Q_{\mathrm{nil}}^2=0$, have the same $Q_t$ and the same $B^2=0$, hence the same $p_{\tilde Q}=(X-Q_t)^2$, and differ only in the minimal polynomial. This is the sense in which the characteristic quadratic is the invariant of the four strata rather than of the finer partition.

## The Characteristic Quadratic of the Square

The invariants of the square follow from the square formula $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$ of *The Squaring Map of the Biquaternion Algebra*: the scalar part of $\tilde Q^2$ is $Q_t^2-B^2$, and its vector part is $2Q_t\vec Q$, whose vector square is $4Q_t^2B^2$. Therefore

$$
N(\tilde Q^2)=N^2,\qquad B^2(\tilde Q^2)=4Q_t^2B^2,
$$

and the characteristic quadratic of the square is

$$
p_{\tilde Q^2}(Y)
=Y^2-2(Q_t^2-B^2)Y+N^2
=(Y-\lambda_+^2)(Y-\lambda_-^2),
$$

with discriminant $-16Q_t^2B^2$. Squaring preserves the vanishing of the constant term, since $N^2=0$ exactly when $N=0$, but not the vanishing of the discriminant: the discriminant of the square acquires the factor $4Q_t^2$. A pure radial element has $Q_t=0$ and $B^2\neq0$, hence $\lambda_\pm=\pm iB$ and $\lambda_+^2=\lambda_-^2=-B^2$; its square is the non-zero scalar $-B^2e_t$, which lies in $\Sigma_{10}^{\mathrm{s}}$. So the squaring map is not stratum-preserving on the whole algebra, even though every non-scalar root of a non-scalar radicand lies in the stratum of its square, which is the stratum-preservation theorem of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*.

## Summary

For $\tilde Q=Q_te_t+\vec Q$ with $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ and $B^2=Q_x^2+Q_y^2+Q_z^2$:

- the characteristic quadratic is $p_{\tilde Q}(X)=(X-Q_t)^2+B^2=X^2-2Q_tX+N$, with roots $\lambda_\pm=Q_t\pm iB$;
- its constant term is $N$ and its discriminant is $-4B^2$;
- the constant term vanishes exactly when one eigenvalue is zero, that is exactly on the null cone $\mathcal N=\{N=0\}$: this is the condition of Non-Regularity;
- the discriminant vanishes exactly when the two eigenvalues coincide, that is exactly on the non-radial cone $\mathcal S=\{B^2=0\}$: this is the condition of Non-Radiality;
- the four strata are the four degeneration patterns of $p_{\tilde Q}$: $\Sigma_{11}$ two distinct non-zero roots (apotent), $\Sigma_{10}$ a double non-zero root (scaled unipotent), $\Sigma_{01}$ two distinct roots with one zero (scaled idempotent), $\Sigma_{00}$ a double root at zero (nilpotent);
- the characteristic quadratic determines the potency class and no finer distinction: the scalar/Jordan split of $\Sigma_{10}$ and the origin/nilpotent split of $\Sigma_{00}$ are read from the minimal polynomial.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | A general element |
| $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | Quaternionic norm; constant term of $p_{\tilde Q}$ |
| $B^2=Q_x^2+Q_y^2+Q_z^2=(\vec Q,\vec Q)$ | Square of the vector part; $\operatorname{disc}p_{\tilde Q}=-4B^2$ |
| $p_{\tilde Q}(X)=X^2-2Q_tX+N=(X-Q_t)^2+B^2$ | The characteristic quadratic |
| $\lambda_\pm=Q_t\pm iB$ | Its roots, the eigenvalues of $\tilde Q$ |
| $\mathcal N=\{N=0\}$ | The null cone, the Non-Regular locus |
| $\mathcal S=\{B^2=0\}$ | The non-radial cone, the Non-Radial locus |
| $\Sigma_{ij}$ | The stratum with $N\neq0$ for $i=1$, $N=0$ for $i=0$, and $B^2\neq0$ for $j=1$, $B^2=0$ for $j=0$ |
| $\Sigma_{10}^{\mathrm{s}},\ \Sigma_{10}^{\mathrm{J}}$ | The scalar line and the Jordan part of $\Sigma_{10}$ |

## Further Reading

- [The Spectrum of a Biquaternion](the-spectrum-of-a-biquaternion.html), for the full spectral theory: the spectral criterion, the spectral idempotents, the spectral theorem and the minimal polynomials.
- [The Root Quadratic of the Squaring Map of the Biquaternion Algebra](the-root-quadratic-of-the-squaring-map-of-the-biquaternion-algebra.html), for the quadratic of the square-root equation and the degeneration of the fibre.
- [The Squaring Map of the Biquaternion Algebra](the-squaring-map-of-the-biquaternion-algebra.html), for the map, the square formula and the image.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the fibres over the four strata and the scalar-line exception.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the two cones, the four strata and the chain of invariants.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html), for the potency vocabulary and the theorem identifying each potency with a stratum.
- [Potency and Fibre Type in the Biquaternion Algebra](potency-and-fibre-type-in-the-biquaternion-algebra.html), for the comparison of the characteristic and root quadratics and the match with the fibre types.
- [The Regular Radial Stratum: Apotent Elements](the-regular-radial-stratum-apotent-elements.html) and [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for the two strata on the Regular side.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html) and [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the two strata on the Non-Regular side.
