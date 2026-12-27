# __Heights on Projective Space and the Product Formula__

## Introduction

The height of a rational point measures its arithmetic size: the logarithm of the numerator and denominator of a rational number in lowest terms, or, for a point of projective space over a number field, the logarithm of the largest coordinate measured at every place of the field. The product formula makes the definition independent of the choice of homogeneous coordinates and of the field of definition. This article states the normalized absolute values of a number field, proves the product formula in the number-field form, defines the relative and absolute heights on projective space, records the basic height inequalities and Northcott's finiteness theorem, and gives the classic examples. The height of an elliptic curve, the discriminant height and the radical height used in the abc conjecture are built from these definitions; the Diophantine applications are in [The ABC Conjecture: Radical, Szpiro and the Function-Field Theorem](the-abc-conjecture-radical-szpiro-and-the-function-field-theorem.html).

The prerequisites are [Absolute Values, Valuations and Completions](absolute-values-valuations-and-completions.html) for absolute values and places, [Algebraic Number Theory](algebraic-number-theory.html) for embeddings, norms and discriminants, [Global Fields](global-fields.html) for the place vocabulary, and [Elliptic Curves](elliptic-curves.html) for the canonical height. The product formula for the rational field is proved in [Absolute Values, Valuations and Completions](absolute-values-valuations-and-completions.html); the number-field normalization below is the one used in the arithmetic geometry of Part IV and in the transfer across places of [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html).

## Places, Normalized Absolute Values and the Product Formula

Let $K$ be a number field of degree $n=[K:\mathbb Q]$, with ring of integers $\mathcal O_K$ and places $v$. For a place $v$, let $K_v$ be the completion, let $n_v=[K_v:\mathbb Q_v]$ be the local degree, and let $|\cdot|_v$ be the absolute value on $K_v$ extending the standard absolute value on $\mathbb Q$: at the finite place over $p$, $|p|_v=p^{-1}$; at a real place, the usual absolute value of the real embedding; at a complex place, the usual modulus of the complex embedding. The **normalized absolute value** is
$$
\|x\|_v=|x|_v^{n_v},\qquad x\in K_v .
$$
For each place $w$ of $\mathbb Q$, the local degrees satisfy $\sum_{v\mid w} n_v=n$; at a finite place $v$ over $p$, $n_v=e_vf_v$ is the local degree of $K_v/\mathbb Q_p$; at a real place $n_v=1$; at a complex place $n_v=2$.

**Theorem (product formula).** For every $x\in K^\times$,
$$
\prod_v \|x\|_v=\prod_v |x|_v^{n_v}=1 .
$$

*Proof sketch.* By [Algebraic Number Theory](algebraic-number-theory.html), the principal ideal $(x)$ factors as $\prod_{\mathfrak p}\mathfrak p^{v_{\mathfrak p}(x)}$ with $\sum_{\mathfrak p|p} v_{\mathfrak p}(x)f_{\mathfrak p}=v_p(N_{K/\mathbb Q}(x))$, where $f_{\mathfrak p}$ is the residue degree and $e_{\mathfrak p}$ the ramification index, $n_{\mathfrak p}=e_{\mathfrak p}f_{\mathfrak p}$. At the finite places,
$$
\prod_{\mathfrak p}|x|_{\mathfrak p}^{n_{\mathfrak p}}=\prod_p p^{-v_p(N_{K/\mathbb Q}(x))}=|N_{K/\mathbb Q}(x)|^{-1}.
$$
At the archimedean places, the product of $|x|_v^{n_v}$ over the real places and the complex places (with $n_v=2$ at a complex place) is the product of $|\iota(x)|$ over all embeddings $\iota:K\hookrightarrow\mathbb C$, which is $|N_{K/\mathbb Q}(x)|$. The two products multiply to $1$. $\square$

**Remark (the rational case).** For $K=\mathbb Q$ one has $n_v=1$ at every place, and the theorem is the product formula $\lvert x\rvert_\infty\prod_p\lvert x\rvert_p=1$ of [Absolute Values, Valuations and Completions](absolute-values-valuations-and-completions.html). For a general number field the factor $n_v$ is what makes the identity independent of the completion and of the place; it is the degree of the local field over the rational one, not the residue degree.

**Corollary (scaling invariance).** For $\lambda\in K^\times$ and $x\in K^{N+1}\setminus\{0\}$,
$$
\prod_v\max_{0\le i\le N}\|\lambda x_i\|_v
=\Bigl(\prod_v\|\lambda\|_v\Bigr)\prod_v\max_{0\le i\le N}\|x_i\|_v
=\prod_v\max_{0\le i\le N}\|x_i\|_v .
$$

## Heights on Projective Space

**Definition (relative height).** For a point $P=[x_0:\cdots:x_N]\in\mathbb P^N(K)$ with $x_i\in K$ not all zero, the **relative height** of $P$ with respect to $K$ is
$$
H_K(P)=\prod_v\max_{0\le i\le N}\|x_i\|_v
=\prod_v\max_{0\le i\le N}|x_i|_v^{n_v},
$$
and the **relative logarithmic height** is $\log H_K(P)=\sum_v n_v\log\max_i|x_i|_v$. The **absolute logarithmic height** is
$$
h(P)=\frac{1}{[K:\mathbb Q]}\log H_K(P)
=\frac1n\sum_v n_v\log\max_{0\le i\le N}|x_i|_v ,
$$
and the **absolute height** is $H(P)=e^{h(P)}=H_K(P)^{1/[K:\mathbb Q]}$.

**Proposition (well-definedness).** The number $H_K(P)$ is unchanged when the homogeneous coordinates are multiplied by a nonzero element of $K$, and $h(P)$ does not depend on the number field $K$ containing the coordinates of $P$.

*Proof.* The first statement is the scaling invariance above. For the second, let $L/K$ be a finite extension of number fields, with places $w\mid v$. The local degrees satisfy $n_w=n_v[L_w:K_v]$ and $\sum_{w\mid v}[L_w:K_v]=[L:K]$; applying the product formula at the places of $L$ and regrouping gives $H_L(P)=H_K(P)^{[L:K]}$, hence $h_L(P)=h_K(P)$. $\square$

**Proposition (nonnegativity and elementary symmetries).** For $P\in\mathbb P^N(\overline{\mathbb Q})$, one has $H(P)\ge1$ and $h(P)\ge0$. For $\alpha\in\overline{\mathbb Q}^\times$, $h(\alpha)=h(1/\alpha)$ and $h(\alpha^m)=\lvert m\rvert h(\alpha)$ for $m\in\mathbb Z$.

*Proof.* Choose a nonzero coordinate $x_i$; then $\prod_v\max_j\|x_j\|_v\ge\prod_v\|x_i\|_v=1$ by the product formula. Replacing $\alpha$ by $1/\alpha$ permutes the finite sets of places where the maximum is at the numerator or denominator, and the product formula makes the two heights equal; the power law follows from $\|x^m\|_v=\|x\|_v^m$ and the sign. $\square$

**Example (the projective line over $\mathbb Q$).** For $P=[a:b]\in\mathbb P^1(\mathbb Q)$ with $a,b\in\mathbb Z$ coprime and not both zero, one has
$$
H(P)=\max\{\lvert a\rvert,\lvert b\rvert\},\qquad h(P)=\log\max\{\lvert a\rvert,\lvert b\rvert\}.
$$
Indeed at the archimedean place the maximum is $\max(\lvert a\rvert,\lvert b\rvert)$; at a finite prime $p$ at most one of $a,b$ is divisible by $p$, so $\max(\lvert a\rvert_p,\lvert b\rvert_p)=1$. The number in the display is the **naïve height** of the rational number $a/b$ in the common sense.

**Example (affine algebraic numbers).** For $\alpha\in K$, the point $[1:\alpha]\in\mathbb P^1(K)$ has
$$
h(\alpha)=h([1:\alpha])=\frac1n\sum_v n_v\log\max\{1,\lvert\alpha\rvert_v\}.
$$
For $\alpha=\sqrt2$ in $K=\mathbb Q(\sqrt2)$, the two real places contribute $\tfrac12\log2$, and the finite place over $2$ contributes $0$ because $\lvert\sqrt2\rvert_v=2^{-1/2}<1$; hence $h(\sqrt2)=\tfrac12\log2$ and $H(\sqrt2)=\sqrt2$. For $\alpha=2\in\mathbb Q$, $h(2)=\log2$ and $H(2)=2$; for $\alpha=1/2$, $H(1/2)=2$.

**Example (Kronecker).** For $\alpha\in\overline{\mathbb Q}^\times$ one has $h(\alpha)=0$ if and only if $\alpha$ is a root of unity. The nontrivial direction is Kronecker's theorem: if $h(\alpha)=0$ and $K$ contains $\alpha$, then every conjugate $\iota(\alpha)$ has modulus at most $1$, and the product of the conjugates is a nonzero integer of modulus at least $1$, so all of them have modulus $1$; the minimal polynomial has all roots on the unit circle, and a monic integer polynomial with all roots on the unit circle has a root of unity.

## Height Inequalities and Northcott's Theorem

**Proposition (product and sum).** For $\alpha,\beta\in\overline{\mathbb Q}^\times$,
$$
h(\alpha\beta)\le h(\alpha)+h(\beta),\qquad
h(\alpha+\beta)\le h(\alpha)+h(\beta)+\log2 ,
$$
and for $\alpha\in\overline{\mathbb Q}$, $h(\alpha)=0$ if and only if $\alpha=0$ or $\alpha$ is a root of unity.

*Proof sketch.* For each place $v$, the non-Archimedean triangle inequality gives $\max(1,\lvert\alpha+\beta\rvert_v)\le\max(1,\lvert\alpha\rvert_v)\max(1,\lvert\beta\rvert_v)$ at a finite place; at an archimedean place the same inequality costs at most a factor $2$, and the product formula makes the average over the places give the stated bound. The product estimate is $\max(1,\lvert\alpha\beta\rvert_v)\le\max(1,\lvert\alpha\rvert_v)\max(1,\lvert\beta\rvert_v)$ at every place. $\square$

**Theorem (Northcott).** Let $N\ge0$, $D\ge1$ and $B\ge0$. The set
$$
\bigl\{P\in\mathbb P^N(\overline{\mathbb Q}):[\mathbb Q(P):\mathbb Q]\le D,\ h(P)\le B\bigr\}
$$
is finite. In particular, for a fixed number field $K$ and a fixed bound $B$, there are only finitely many points of $\mathbb P^N(K)$ of height at most $B$.

*Proof sketch.* The point $P$ is defined over a number field $K$ of degree at most $D$; after a scaling, choose a coordinate equal to $1$ and write the remaining coordinates as integral elements of $\mathcal O_K$ divided by a common denominator of bounded norm. The height bound bounds the norm of that denominator and the archimedean sizes of the conjugates of the coordinates; the coefficients of the minimal polynomials are bounded integers, so only finitely many minimal polynomials occur; the degrees and the coefficient bounds are finite, hence the set is finite. $\square$

**Corollary (discreteness of heights).** For a fixed number field $K$ and fixed $N$, the set of heights of points of $\mathbb P^N(K)$ is discrete: for every $B$ there are only finitely many points of height at most $B$.

## Heights on Elliptic Curves

Let $E/\overline{\mathbb Q}$ be an elliptic curve in short Weierstrass form $y^2=x^3+Ax+B$, and let $h(x(P))$ be the absolute logarithmic height of the $x$-coordinate of $P\in E(\overline{\mathbb Q})$, with $h(x(O))=0$. The **canonical height** (or Néron–Tate height) is
$$
\widehat h(P)=\frac12\lim_{m\to\infty}\frac{h(x([m]P))}{m^2}
=\frac12\lim_{n\to\infty}4^{-n}h(x([2^n]P)).
$$
It is well-defined, nonnegative, satisfies
$$
\widehat h([m]P)=m^2\widehat h(P),\qquad
\widehat h(P)=0\iff P\text{ is torsion},
$$
and differs from the naïve height by a bounded amount: $\lvert\widehat h(P)-\tfrac12 h(x(P))\rvert\le C_E$. The factor $\tfrac12$ is the normalization of the divisor $(2(O))$: the height machine attached to a divisor of degree $d$ has quadratic growth $d\,m^2$ in the canonical height, and for the theta divisor on a genus-one curve the degree is $2$.

**Remark (heights of curves and arithmetic invariants).** The height of a curve is the height of its projective coefficients; the **discriminant height** $h(\Delta_E)$ and the **conductor height** $h(N_E)$ are the heights of the corresponding integers or ideals. The inequality between them is Szpiro's conjecture, stated in [The ABC Conjecture: Radical, Szpiro and the Function-Field Theorem](the-abc-conjecture-radical-szpiro-and-the-function-field-theorem.html); the canonical height is the quadratic form on $E(\overline{\mathbb Q})$ that makes the Mordell–Weil theorem quantitative.

## Summary

| object | definition | role |
|---|---|---|
| $n_v$ | $[K_v:\mathbb Q_v]$ | local degree, $\sum_{v\mid w} n_v=[K:\mathbb Q]$ for each place $w$ of $\mathbb Q$ |
| $\|\cdot\|_v$ | $\lvert\cdot\rvert_v^{n_v}$ | normalized absolute value; $\prod_v\|x\|_v=1$ |
| $H_K(P)$ | $\prod_v\max_i\|x_i\|_v$ | relative height |
| $h(P)$ | $\frac1{[K:\mathbb Q]}\log H_K(P)$ | absolute logarithmic height |
| $h(\alpha)$ | $h([1:\alpha])$ | height of an algebraic number |
| $\widehat h$ | $\frac12\lim4^{-n}h(x([2^n]P))$ | canonical height on an elliptic curve |
| Northcott | finite points of bounded degree and height | finiteness |

The product formula is the identity that makes the height independent of the homogeneous coordinates; the height inequalities and Northcott's theorem are the elementary finiteness statements behind the Northcott theorem, the discreteness of the torsion in elliptic curves, and the Diophantine conjecture of [The ABC Conjecture: Radical, Szpiro and the Function-Field Theorem](the-abc-conjecture-radical-szpiro-and-the-function-field-theorem.html).

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $K$ | number field of degree $n$ |
| $v$ | place of $K$ |
| $K_v$ | completion of $K$ at $v$ |
| $n_v$ | local degree $[K_v:\mathbb Q_v]$ |
| $H_K$, $h$ | relative and absolute logarithmic height |
| $P$ | point of projective space |
| $E$ | elliptic curve |
| $\widehat h$ | canonical height |

## Further Reading

- [Absolute Values, Valuations and Completions](absolute-values-valuations-and-completions.html), for the product formula over $\mathbb Q$ and Ostrowski's theorem.
- [Algebraic Number Theory](algebraic-number-theory.html), for embeddings, norms, discriminants and ideal factorisation.
- [Global Fields](global-fields.html), for the common place language of number fields and function fields.
- [Elliptic Curves](elliptic-curves.html), for the Weierstrass equation, the group law and the reduction theory.
- Serge Lang, *Fundamentals of Diophantine Geometry* (Springer, 1983), for heights and the height machine.
- Marc Hindry and Joseph H. Silverman, *Diophantine Geometry: An Introduction* (Springer, 2000), for Northcott's theorem, canonical heights and the abc–Szpiro circle.
- Enrico Bombieri and Walter Gubler, *Heights in Diophantine Geometry* (Cambridge University Press, 2006), for the adelic normalization and the general height theory.
