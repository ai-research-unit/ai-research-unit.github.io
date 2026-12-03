# __Maximal Curves and the Simplicity Hypothesis over Function Fields__

## Introduction

Over the rationals the Riemann hypothesis is open, and the statement that the zeros of the zeta function are **simple** is open and stronger: it is the first half of the Grand Simplicity Hypothesis of Rubinstein and Sarnak, which adds that the ordinates of the zeros are linearly independent over $\mathbb{Q}$. Over a function field the first of the two problems disappears: the Riemann hypothesis for a curve over a finite field is a theorem of Weil, proved by the positivity of the Rosati involution on the endomorphism algebra of the Jacobian. What remains is simplicity, and the question is whether the analogue of the Grand Simplicity Hypothesis is true for the zeta function of a curve.

This article answers the question in the negative, by an example that is as extreme as possible. A curve over $\mathbb{F}_{q^{2}}$ is **maximal** when it has the largest number of points that the Weil bound allows, and then all $2g$ eigenvalues of Frobenius are equal to $-q$. The $L$-function of the curve is $(1+qT)^{2g}$, so its single zero has multiplicity $2g$: the analogue of the Grand Simplicity Hypothesis fails in the strongest possible way, on a curve whose genus $g$ is bounded only by Ihara's inequality $g\le q(q-1)/2$. The Hermitian curve attains the bound, and over $\mathbb{F}_4$ it is the elliptic curve $y^{2}+y=x^{3}$, whose zeta function $(1+2T)^{2}/((1-T)(1-4T))$ has a double zero at $T=-\tfrac12$.

The lesson for the trace-formula programme is the one the manuscript of Masullo, *The Music of the Primes*, records at §14.2: the arithmetic of a number field and the arithmetic of a function field agree on the Riemann hypothesis but not on the finer structure of the zeros, and a statement about multiplicities that is true over $\mathbb{Q}$ can fail identically over $\mathbb{F}_{q}(X)$. The manuscript attributes the failure there to the existence of maximal curves, which give counterexamples to the direct analogue of the Simplicity Hypothesis in positive characteristic, and it records at the place where its polar-multiplicity theorem is stated that Theorem 7.1.3.2 likewise has no analogue for a global function field.

## Curves and Their Zeta Functions

**Definition.** Let $X$ be a smooth projective geometrically connected curve of genus $g$ over $\mathbb{F}_{Q}$, $Q=p^{f}$. For $n\ge1$ let $N_n=\lvert X(\mathbb{F}_{Q^{n}})\rvert$, the number of points of $X$ with coordinates in the field with $Q^{n}$ elements. The **zeta function** of $X$ is
$$
Z(X,T)=\exp\Bigl(\sum_{n\ge1}N_n\frac{T^{n}}{n}\Bigr)\in\mathbb{Z}[[T]] .
$$

**Theorem (the rationality and the shape).** There is a polynomial $P(T)\in\mathbb{Z}[T]$ of degree $2g$ with $P(0)=1$ such that
$$
\boxed{\;Z(X,T)=\frac{P(T)}{(1-T)(1-QT)},\qquad P(T)=\prod_{i=1}^{2g}\bigl(1-\alpha_iT\bigr)\;}
$$
and the $\alpha_i$ are the eigenvalues of the Frobenius endomorphism on the first cohomology of $X$. The functional equation is $Z\bigl(X,1/(QT)\bigr)=Z(X,T)$.

**Proof.** The rationality is the cohomological formula $Z(X,T)=\prod_{i=0}^{2}\det\bigl(1-\mathrm{Fr}\,T\mid H^{i}_{\text{ét}}\bigr)^{(-1)^{i+1}}$, in which $H^{0}$ and $H^{2}$ contribute the factors $(1-T)$ and $(1-QT)$ and $H^{1}$ contributes $P$ of degree $2g$. The functional equation is Poincaré duality combined with the fact that Frobenius acts on $H^{2}$ by $Q$.

**Definition.** The **$L$-function of the curve** is $L(X,T)=P(T)=\prod_i(1-\alpha_iT)$, and the **zeta function in $s$** is $\zeta(X,s)=Z(X,Q^{-s})$.

**Proposition (the zeros in the $s$ variable).** The zeros of $\zeta(X,s)$ are the points $s$ with $Q^{s}=\alpha_i$; if $\lvert\alpha_i\rvert=Q^{1/2}$ then they lie on the line $\Re s=\tfrac12$.

**Proof.** $Q^{-s}=\alpha_i^{-1}$ is the vanishing condition, that is $Q^{s}=\alpha_i$; writing $s=\sigma+it$ gives $Q^{\sigma}=\lvert\alpha_i\rvert$, hence $\sigma=\tfrac12$ when the modulus is $Q^{1/2}$.

## Weil's Theorem

**Theorem (Weil).** For every $i$ one has $\lvert\alpha_i\rvert=Q^{1/2}$. Consequently
$$
\bigl\lvert N_1-Q-1\bigr\rvert\le2g\sqrt{Q},
$$
and the zeros of $\zeta(X,s)$ lie on the line $\Re s=\tfrac12$.

**Proof.** The statement is the Riemann hypothesis for the curve, proved by Weil by transporting the positivity of the Rosati involution on $\operatorname{End}(J)$ — the Rosati involution is positive definite, and the Frobenius endomorphism $\mathrm{Fr}$ satisfies $\mathrm{Fr}\,\mathrm{Fr}^{\dagger}=Q$ — to the eigenvalues of $\mathrm{Fr}$ on $H^{1}$. The numerical inequality is the case $n=1$ of the trace formula $N_1=Q+1-\sum_i\alpha_i$ together with the triangle inequality and the bound on the moduli.

**Remark (what is left).** Weil's theorem makes the Riemann hypothesis a theorem over every function field. What it does not decide is the multiplicity of the $\alpha_i$: the bound $\lvert\alpha_i\rvert=Q^{1/2}$ is compatible with all the $\alpha_i$ being equal, and the next section shows that they sometimes are.

## Maximal Curves

**Definition.** A curve $X$ over $\mathbb{F}_{q^{2}}$ is **maximal** when $N_1=q^{2}+1+2gq$, the largest value permitted by Weil's bound.

**Theorem (the characterisation).** The following are equivalent:
$$
\text{(i) } X \text{ is maximal};\qquad \text{(ii) } \alpha_i=-q \text{ for every } i;\qquad \text{(iii) } L(X,T)=(1+qT)^{2g}.
$$

**Proof.** By the trace formula $N_1=q^{2}+1-\sum_i\alpha_i$, so maximality is $\sum_i\alpha_i=-2gq$. Each $\alpha_i$ has modulus $q$, hence $\operatorname{Re}\alpha_i\ge-q$, and the sum of $2g$ real parts is $-2gq$ only if every real part equals $-q$; a complex number of modulus $q$ and real part $-q$ is $-q$. This gives (i)$\Leftrightarrow$(ii), and (ii)$\Leftrightarrow$(iii) is the definition of $L$.

**Corollary (the necessary condition on the field).** If $X$ is maximal and $g>0$ then $Q$ is a square.

**Proof.** Maximality gives $N_1-q^{2}-1=2gq$, an integer; if $Q$ were not a square then $\sqrt{Q}$ would be irrational and $2g\sqrt{Q}$ could not be an integer.

**Corollary (a curve over a prime field is never maximal).** For $Q=p$ prime there is no maximal curve of positive genus.

**Proof.** Immediate from the preceding corollary.

## The Zeros of a Maximal Curve

**Theorem (one zero, of multiplicity $2g$).** Let $X$ be maximal over $\mathbb{F}_{q^{2}}$. Then the $L$-function of $X$ has a single zero, at $T=-q^{-1}$, of multiplicity $2g$, and $\zeta(X,s)$ has a single zero on the critical line, at
$$
\boxed{\;s=\tfrac12+\frac{i\pi}{2\log q}\pmod{\frac{2\pi i}{\log q}}\;}
$$
with multiplicity $2g$.

**Proof.** $L(X,T)=(1+qT)^{2g}$ by the characterisation, so the only zero of $L$ is $T=-q^{-1}$ with multiplicity $2g$. In the variable $s$ the equation is $q^{2s}=-q$, that is $2s=1+\frac{(2k+1)i\pi}{\log q}$, which is the displayed congruence.

**Remark (the concentration of the spectrum).** The spectral side of the explicit formula for a maximal curve is a single term, repeated $2g$ times: the trace of Frobenius has one eigenvalue and the whole $L$-function is the $2g$-th power of a linear factor. This is the exact opposite of the generic behaviour, and it is the reason the maximal curves are the standard test case for any statement about multiplicities of zeros.

## Existence: Ihara's Bound and the Hermitian Curve

**Theorem (Ihara).** If $X$ is maximal over $\mathbb{F}_{q^{2}}$ then
$$
\boxed{\;g\le\frac{q(q-1)}{2}\;}
$$

**Proof.** This is Ihara's theorem, and the proof is not reproduced here: it counts the points of $X$ over $\mathbb{F}_{q^{4}}$ in two ways, once from the Frobenius eigenvalues, all equal to $-q$, and once from a Castelnuovo-type bound applied to a linear system of large degree, and the comparison of the two counts gives the inequality. The bound is sharp, as the next theorem shows.

**Theorem (the Hermitian curve).** The curve
$$
X:\ y^{q}+y=x^{q+1}
$$
over $\mathbb{F}_{q^{2}}$ is smooth, projective, of genus $g=q(q-1)/2$, and maximal, with $N_1=q^{3}+1$.

**Proof.** Consider the map $(x,y)\mapsto x$, a cover of $\mathbb{P}^{1}$ of degree $q$. For an Artin–Schreier extension $y^{q}+y=f(x)$ the ramification is at the poles of $f$ whose order is prime to $p$; here $f=x^{q+1}$ has its only pole at infinity, of order $q+1$, which is prime to $p$, so the cover is unramified away from infinity and totally ramified there, with ramification index $q$ and different exponent $(q-1)(q+2)$ by the Artin–Schreier formula $d=(q-1)(m+1)$ with $m=q+1$. Riemann–Hurwitz in its different form, $2g-2=q(0-2)+d$, gives
$$
2g-2=-2q+(q-1)(q+2)=q^{2}-q-2 ,
$$
that is $g=q(q-1)/2$. Note that the naive Riemann–Hurwitz count $\sum(e_P-1)=q-1$ would give a negative genus: the extension is wildly ramified and the different is strictly larger than $\sum(e_P-1)$. For the point count, the map $y\mapsto y^{q}+y$ on $\mathbb{F}_{q^{2}}$ is $\mathbb{F}_{q}$-linear with kernel $\mathbb{F}_{q}$ and image contained in $\mathbb{F}_{q}$, hence of image exactly $\mathbb{F}_{q}$; since $x^{q+1}\in\mathbb{F}_{q}$ for every $x\in\mathbb{F}_{q^{2}}$, every one of the $q^{2}$ values of $x$ gives exactly $q$ values of $y$, so there are $q^{3}$ affine points, and one point at infinity. Finally $q^{3}+1=q^{2}+1+2gq$ by the value of $g$.

**Remark (attainment).** The Hermitian curve attains Ihara's bound, so the bound is sharp. It is not known in general which genera in the range $0\le g\le q(q-1)/2$ are attained by maximal curves; the known families are the Hermitian curve and its quotients, and the classification is open.

## Worked Example: The Hermitian Curve over $\mathbb{F}_{4}$

**Example ($q=2$, $X:y^{2}+y=x^{3}$ over $\mathbb{F}_{4}$).** Here $g=1$, $N_1=9=2^{3}+1$, and $Z(X,T)=(1+2T)^{2}/((1-T)(1-4T))$.

The point counts were computed by brute force over $\mathbb{F}_{4}$, $\mathbb{F}_{16}$ and $\mathbb{F}_{64}$: the counts are $9$, $9$ and $81$, and they agree with the formula $N_n=4^{n}+1-2(-2)^{n}$, which gives $9,9,81,225,1089,3969$ for $n=1,\dots,6$. The values $N_1=N_2=9$ are a curiosity of the maximal elliptic curve: it has as many points over $\mathbb{F}_{16}$ as over $\mathbb{F}_{4}$.

| $n$ | $N_n$ counted | $N_n$ from the formula | from $\log Z$ |
|---|---|---|---|
| $1$ | $9$ | $9$ | $9$ |
| $2$ | $9$ | $9$ | $9$ |
| $3$ | $81$ | $81$ | $81$ |
| $4$ | — | $225$ | $225$ |
| $5$ | — | $1089$ | $1089$ |
| $6$ | — | $3969$ | $3969$ |

The last column is the coefficient of $T^{n}$ in $\log Z$ multiplied by $n$, computed from the rational function $(1+2T)^{2}/((1-T)(1-4T))$; it reproduces the counts, which is the numerical form of the identity $\log Z=\sum N_nT^{n}/n$.

**Example ($q=3$, the Hermitian curve $y^{3}+y=x^{4}$).** Here $g=3$, $N_1=28=3^{3}+1$, and the counts over $\mathbb{F}_{9}$, $\mathbb{F}_{81}$ and $\mathbb{F}_{729}$ are $28$, $28$ and $892$, in agreement with $N_n=9^{n}+1-6(-3)^{n}$.

## The Analogue of the Grand Simplicity Hypothesis

**Definition (over $\mathbb{Q}$).** The **Grand Simplicity Hypothesis** of Rubinstein and Sarnak asserts that the zeros of every Dirichlet $L$-function are simple, and that the nonnegative ordinates of the zeros of all of them together are linearly independent over $\mathbb{Q}$.

**Definition (over a function field).** For a curve $X$ over $\mathbb{F}_{Q}$ the analogue asserts that the polynomial $L(X,T)$ has $2g$ distinct roots, and that the numbers $\alpha_i/\sqrt{Q}$ are multiplicatively independent in $\overline{\mathbb{Q}}^{\times}/\mu$.

**Theorem (the analogue fails).** For every $q\ge2$ there is a curve over $\mathbb{F}_{q^{2}}$ of genus $g=q(q-1)/2$ whose $L$-function has a single root of multiplicity $2g$; the analogue of the Grand Simplicity Hypothesis fails there in both clauses, and the multiplicity is unbounded as $q$ grows.

**Proof.** The Hermitian curve of the previous section has $L=(1+qT)^{2g}$, so the root $-q^{-1}$ has multiplicity $2g$, and the quotients $\alpha_i/\sqrt{Q}=-q/q=-1$ are all equal. The genus $q(q-1)/2$ is unbounded.

**Theorem (the violation is confined, not generic).** Fix $g\ge1$ and $Q$. There are only finitely many polynomials $P(T)=\prod_{i=1}^{2g}(1-\alpha_iT)$ with the $\alpha_i$ algebraic integers of modulus $\sqrt{Q}$, and among them the ones with a repeated root are cut out by the vanishing of the discriminant, a polynomial condition on the coefficients. For $g=1$ the polynomial is $1-aT+QT^{2}$ with $a=Q+1-N_1$ and $\lvert a\rvert\le2\sqrt{Q}$, and its discriminant is $a^{2}-4Q$: the double root occurs exactly at $\lvert a\rvert=2\sqrt{Q}$, that is at the maximal curve $a=-2\sqrt{Q}$ and at the anti-maximal one $a=+2\sqrt{Q}$.

**Proof.** The $\alpha_i$ are algebraic integers all of whose conjugates have modulus $\sqrt{Q}$, so they are roots of unity times $\sqrt{Q}$, and the polynomial $P$ has integer coefficients and is determined by the elementary symmetric functions of the $\alpha_i/\sqrt{Q}$, which are bounded algebraic integers; there are finitely many such polynomials. The discriminant is a polynomial in the coefficients, so its vanishing is a closed condition, and it is not identically zero because $P=(1-QT^{2})^{g-1}(1-aT+QT^{2})$ with $a^{2}\neq4Q$ has distinct roots. For $g=1$ the computation of the discriminant is direct.

**Corollary (the extreme case is not the generic one).** The curves violating the analogue of the Grand Simplicity Hypothesis are those whose Weil polynomial has a repeated root, and the maximal curves are the extreme case of that locus: all $2g$ roots equal to $-\sqrt{Q}$. The violation is therefore a closed condition on a finite set of polynomials, not a property of the generic curve — but it is not confined to the maximal curves, since a Weil polynomial can have a repeated root without all its roots being equal.

**Remark (the asymmetry between the two problems).** Over $\mathbb{Q}$ the Riemann hypothesis and the simplicity of the zeros are both open, and simplicity is the stronger. Over a function field the Riemann hypothesis is a theorem and simplicity is false, in the strongest sense, on a nonempty and unbounded family. The two problems are therefore not of the same kind: the first is a positivity statement about a cohomology theory, which the Rosati involution supplies, and the second is a statement about the Galois action on that cohomology which positivity does not see.

## Failure of the Degenerate Cases

The statements above degenerate in five configurations.

First, for $g=0$ the polynomial $P$ is $1$ and there are no zeros: $Z=1/((1-T)(1-QT))$, the curve is $\mathbb{P}^{1}$, and every statement about the roots is vacuous. The maximality condition reads $N_1=Q+1$, which holds for $\mathbb{P}^{1}$, and the "multiplicity $2g$" is the multiplicity $0$.

Second, for $g=1$ with $a\neq\pm2q$ the two roots are distinct and the analogue of simplicity holds; the elliptic curve is maximal exactly at $a=-2q$, and anti-maximal at $a=+2q$, where $L=(1-qT)^{2}$ and the zero has multiplicity $2$ at $T=q^{-1}$, off the centre of the critical line in the $s$ variable but on the line $\Re s=1/2$ as Weil requires.

Third, over $\mathbb{F}_{p}$ with $p$ prime there is no maximal curve of positive genus, so the construction has no analogue over a prime field; the phenomenon is specific to the square fields $\mathbb{F}_{q^{2}}$.

Fourth, the Hermitian curve is not the only maximal curve, and its quotients by subgroups of the automorphism group are maximal of smaller genus; the classification of the maximal curves of a given genus in the range of Ihara's bound is open, so "the" maximal curve of genus $g$ is not a well-defined object.

Fifth, the statement about the linear independence of the ordinates has no direct analogue, because the "ordinates" of the zeros of a function-field zeta function are defined modulo the period $2\pi/\log Q$: the zero of the maximal curve sits at $s=\tfrac12+i\pi/(2\log q)$ modulo $2\pi i/\log q$, and the notion of $\mathbb{Q}$-linear independence of the ordinates has to be replaced by the multiplicative independence of the $\alpha_i$ modulo $\sqrt{Q}$.

## Summary

Weil's theorem puts the zeros of the zeta function of a curve over $\mathbb{F}_{Q}$ on the line $\Re s=\tfrac12$, and the trace formula $N_1=Q+1-\sum\alpha_i$ makes maximality equivalent to $\alpha_i=-\sqrt{Q}$ for all $i$, hence to $L(X,T)=(1+\sqrt{Q}T)^{2g}$ and to a single zero of multiplicity $2g$ at $s=\tfrac12+i\pi/(2\log\sqrt{Q})$. Maximal curves require $Q$ to be a square, satisfy Ihara's bound $g\le q(q-1)/2$, and the Hermitian curve $y^{q}+y=x^{q+1}$ attains the bound with $g=q(q-1)/2$ and $N_1=q^{3}+1$. Over $\mathbb{F}_{4}$ the Hermitian curve is $y^{2}+y=x^{3}$, with $N_1=N_2=9$ and $N_3=81$, checked by brute force and reproduced by $\log Z$ from $(1+2T)^{2}/((1-T)(1-4T))$. The analogue of the Grand Simplicity Hypothesis therefore fails on an unbounded family of curves, while the repeated-root condition is a proper closed condition on the finite set of Weil polynomials; the failure is the reason a statement about multiplicities of zeros that is true over $\mathbb{Q}$ has no automatic analogue in positive characteristic.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $X$ | Smooth projective geometrically connected curve over $\mathbb{F}_{Q}$ |
| $N_n$ | The number of points of $X$ over $\mathbb{F}_{Q^{n}}$ |
| $Z(X,T)$, $L(X,T)$ | The zeta function and the $L$-function of $X$ |
| $\alpha_i$ | The $2g$ eigenvalues of Frobenius, roots of $L$ |
| Maximal | $N_1=Q+1+2g\sqrt{Q}$, equivalently $\alpha_i=-\sqrt{Q}$ |
| $q$ | The square root of $Q$ over which the maximal curves live |
| Ihara's bound | $g\le q(q-1)/2$ for a maximal curve over $\mathbb{F}_{q^{2}}$ |
| Hermitian curve | $y^{q}+y=x^{q+1}$, of genus $q(q-1)/2$ |
| GSH | Grand Simplicity Hypothesis: simple zeros, independent ordinates |

## Further Reading

- André Weil, *Sur les courbes algébriques et les variétés qui s'en déduisent* (Hermann, 1948), and *Variétés abéliennes et courbes algébriques* (Hermann, 1948), for the Riemann hypothesis for curves.
- Yasutaka Ihara, *Some remarks on the number of rational points of algebraic curves over finite fields* (Journal of the Faculty of Science, University of Tokyo, 1981), for the bound $g\le q(q-1)/2$.
- Henning Stichtenoth, *Algebraic Function Fields and Codes* (Springer, 2009), for the Hermitian curve, its genus, and the theory of maximal function fields.
- Jean-Pierre Serre, *Rational Points on Curves over Finite Fields* (Harvard, 1985), for the trace formula and the point counts.
- Michael Rubinstein and Peter Sarnak, *Chebyshev's Bias* (Experimental Mathematics, 1994), for the Grand Simplicity Hypothesis and its consequences.
- Alessandro Maria Masullo, *The Music of the Primes* (manuscript, 2026), §14.1–§14.2, for the multiplicity bound on the zeros of Hecke $L$-functions and for the failure of the analogue of the simplicity hypothesis in positive characteristic, attributed there to the existence of maximal curves.
