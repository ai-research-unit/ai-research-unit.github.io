# __The Characteristic Quadratic of the Biquaternion Algebra__

## Introduction

The eigenvalues of an element $\tilde Q$ are the scalars $\lambda$ for which $\tilde Q-\lambda e_t$ is not invertible, and they are the roots of one degree-two polynomial, the **characteristic quadratic**. This article isolates that polynomial and reads from its discriminant the radiality of the element. The quadratic of the square-root equation $\tilde{Ζ}^2=\tilde Q$ is a different polynomial, in a different variable; it belongs to *The Root Quadratic of the Squaring Map of the Biquaternion Algebra*. The comparison of the two polynomials is the subject of *Potency and Fibre Type in the Biquaternion Algebra*.

For $\tilde Q=Q_te_t+\vec Q$ the characteristic quadratic is

$$
p_{\tilde Q}(X)=X^2-2Q_tX+N,\qquad N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2,
$$

where $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q$ is the quaternionic norm and $B^2=Q_x^2+Q_y^2+Q_z^2$ is the square of the vector part. The constant term and the discriminant of $p_{\tilde Q}$ are the two invariants of the algebra. The constant term is $N$: it equals the product $\lambda_+\lambda_-$ of the eigenvalues, so it vanishes exactly when $0$ is an eigenvalue. The discriminant is $-4B^2$: it vanishes exactly when the two eigenvalues coincide, and therefore exactly on the non-radial cone $\mathcal S=\{B^2=0\}$. The spectral theory is organised by radiality alone: off the non-radial cone the two roots are distinct, and on it they coalesce.

The full spectral theory — eigenvalue vectors, spectral idempotents, the spectral theorem — is *The Spectrum of a Biquaternion*. The fibre side is *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_x\vec e_y=\vec e_z$ and $\vec e_k^2=-e_t$; $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ and all coordinates in $\mathbb{C}$; the quaternion conjugation is ${}^{\natural}$, $\tilde Q^{\natural}=Q_te_t-\vec Q$, and $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q=Q_t^2+B^2$. Put $(\vec Q,\vec Q)=Q_x^2+Q_y^2+Q_z^2=B^2$ and $\vec Q^2=-B^2e_t$. The non-radial cone is $\mathcal S=\{B^2=0\}$; its complement $\{B^2\neq0\}$ is the Radial set. An element with $B^2\neq0$ is **Radial** and one with $B^2=0$ is **Non-Radial**.

## The Spectral Criterion and the Quadratic

Recall the eigenvalue problem of *The Spectrum of a Biquaternion*. A scalar $\lambda\in\mathbb{C}$ is an **eigenvalue** of $\tilde Q$ when $\tilde Q-\lambda e_t$ is not invertible in the plain product. The quaternionic norm decides that invertibility. Conjugating $\tilde Q-\lambda e_t=(Q_t-\lambda)e_t+\vec Q$ gives $(Q_t-\lambda)e_t-\vec Q$ because the conjugation is $\mathbb{C}$-linear, and therefore

$$
(\tilde Q-\lambda e_t)^{\natural}(\tilde Q-\lambda e_t)
=\bigl((Q_t-\lambda)^2+B^2\bigr)e_t
=\bigl((\lambda-Q_t)^2+B^2\bigr)e_t .
$$

An element is invertible exactly when its quaternionic norm is non-zero: $a a^{\natural}=\langle a\rangle_{\natural}e_t$, with inverse $a^{\natural}/\langle a\rangle_{\natural}$ when the norm is non-zero. Hence $\tilde Q-\lambda e_t$ is invertible exactly when the scalar $(\lambda-Q_t)^2+B^2$ is non-zero, and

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

## The Two Coefficients and Radiality

The two coefficients of $p_{\tilde Q}$ are the constant term and the discriminant. The linear coefficient $-2Q_t$ is the trace and does not enter the radiality condition.

**The constant term is the product of the eigenvalues.** Since $p_{\tilde Q}(0)=N$ and $N=\lambda_+\lambda_-$, the constant term vanishes exactly when $0$ is a root of $p_{\tilde Q}$, that is exactly when $0$ is an eigenvalue of $\tilde Q$:

$$
N=0
\iff
p_{\tilde Q}(0)=0
\iff
0\text{ is a root of }p_{\tilde Q}
\iff
\tilde Q\text{ is not invertible}
\iff
\tilde Q\in\mathcal N .
$$

This is a value of the spectrum, not a separate spectral regime: it does not change the number or the distinctness of the roots.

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

So the discriminant of the characteristic quadratic is the radiality: it is non-zero precisely on the Radial set $\{B^2\neq0\}$.

**The radiality condition is the only spectral dichotomy.** The roots are $\lambda_\pm=Q_t\pm iB$, and their pattern is decided by $B^2$: two distinct roots when $B^2\neq0$, one double root when $B^2=0$. The table records the roots.

| condition | roots of $p_{\tilde Q}(X)=(X-Q_t)^2+B^2$ | root pattern |
|---|---|---|
| $B^2\neq0$ (Radial) | $Q_t+iB$, $Q_t-iB$ | two distinct roots ($\lambda_+\neq\lambda_-$) |
| $B^2=0$ (Non-Radial) | $Q_t$ (double) | one double root |

The root $0$ occurs exactly when $N=0$: on the Radial set it is one of the two distinct roots; on the Non-Radial cone it is the double root $Q_t=0$.

**The two radial cases.** The Cayley--Hamilton identity $\tilde Q^2-2Q_t\tilde Q+Ne_t=0$ is the characteristic quadratic evaluated at $\tilde Q$. When $B^2\neq0$ it is squarefree, so $\tilde Q$ is semisimple and the two eigenvalues are distinct. When $B^2=0$ it is $(X-Q_t)^2$: the element is $Q_te_t+\vec Q$ with $\vec Q^2=0$, and the minimal polynomial is $X-Q_t$ when $\vec Q=0$ and $(X-Q_t)^2$ when $\vec Q\neq0$.

## What the Characteristic Quadratic Does Not See

The characteristic quadratic separates the Radial set from the Non-Radial cone and stops there. On the Non-Radial cone the polynomial is $(X-Q_t)^2$: it does not distinguish the central element $Q_te_t$ ($\vec Q=0$) from the non-central elements with the same $Q_t$ and $\vec Q\neq0$. That distinction is read from the minimal polynomial, not from the characteristic quadratic. The radial and non-radial minimal polynomials are recorded in *The Spectrum of a Biquaternion*, §*The Minimal Polynomials*.

The quadratic is blind to the vector part of the element beyond the value of $B^2$: the scalar $Q_te_t$ and an element $Q_te_t+\vec Q_{\mathrm{nil}}$ with $\vec Q_{\mathrm{nil}}^2=0$ and $\vec Q_{\mathrm{nil}}\neq0$ have the same $Q_t$ and the same $B^2=0$, hence the same $p_{\tilde Q}=(X-Q_t)^2$, and differ only in the minimal polynomial. This is the sense in which the characteristic quadratic is the invariant of radiality.

## Summary

For $\tilde Q=Q_te_t+\vec Q$ with $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ and $B^2=Q_x^2+Q_y^2+Q_z^2$:

- the characteristic quadratic is $p_{\tilde Q}(X)=(X-Q_t)^2+B^2=X^2-2Q_tX+N$, with roots $\lambda_\pm=Q_t\pm iB$;
- its constant term is $N$, the product of the eigenvalues; it vanishes exactly when $0$ is an eigenvalue;
- its discriminant is $-4B^2$ and vanishes exactly when the two eigenvalues coincide, that is exactly on the non-radial cone $\mathcal S=\{B^2=0\}$: this is the condition of Non-Radiality;
- the two spectral cases are $B^2\neq0$, two distinct roots, and $B^2=0$, one double root $Q_t$;
- the characteristic quadratic determines radiality and no finer distinction: the split of the Non-Radial cone into the central elements ($\vec Q=0$) and the non-central ones ($\vec Q\neq0$) is read from the minimal polynomial.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | A general element |
| $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | Quaternionic norm; constant term of $p_{\tilde Q}$ |
| $B^2=Q_x^2+Q_y^2+Q_z^2=(\vec Q,\vec Q)$ | Square of the vector part; $\operatorname{disc}p_{\tilde Q}=-4B^2$ |
| $p_{\tilde Q}(X)=X^2-2Q_tX+N=(X-Q_t)^2+B^2$ | The characteristic quadratic |
| $\lambda_\pm=Q_t\pm iB$ | Its roots, the eigenvalues of $\tilde Q$ |
| $\mathcal N=\{N=0\}$ | The null cone, the locus of non-invertible elements |
| $\mathcal S=\{B^2=0\}$ | The non-radial cone, the Non-Radial locus |
| scalar line | The elements $Q_te_t$ with $\vec Q=0$ |

## Further Reading

- [The Spectrum of a Biquaternion](the-spectrum-of-a-biquaternion.html), for the full spectral theory: the spectral criterion, the spectral idempotents, the spectral theorem and the minimal polynomials.
- [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html), for the square formula, the root quadratic, the fibre table and the exchange of constant term and discriminant with the characteristic quadratic.
- [The Non-Scalar Fibres of the Squaring Map in the Biquaternion Algebra](the-non-scalar-fibres-of-the-squaring-map-in-the-biquaternion-algebra.html), for the four non-scalar fibres and the preservation of the fibres.
- [The Square Roots of a Complex Scalar in the Biquaternion Algebra](the-square-roots-of-a-complex-scalar-in-the-biquaternion-algebra.html), for the scalar-line exception.
