# __The ABC Conjecture: Radical, Szpiro and the Function-Field Theorem__

## Introduction

The abc conjecture is the statement that coprime integers $a,b,c$ with $a+b=c$ have a height controlled by the squarefree part of their product: the multiplicities in $abc$ cannot make the summands much larger than the product of the distinct primes dividing them. This article states the conjecture in its integer, height and quality forms, records the classical example and the elementary lower bound on the quality, describes the circle of ideas around the Szpiro conjecture for elliptic curves through the Frey curve, and states and proves the function-field analogue, the theorem of Mason–Stothers, with its characteristic-$p$ caveat and the number-field/function-field dictionary. The conjecture over $\mathbb Q$ is open; the function-field theorem is proved.

The prerequisites are [Heights on Projective Space and the Product Formula](heights-on-projective-space-and-the-product-formula.html) for the absolute logarithmic height and the product formula, [Algebraic Number Theory](algebraic-number-theory.html) for ideals and norms, [Elliptic Curves](elliptic-curves.html) for the Weierstrass equation and the discriminant, and [Global Fields](global-fields.html) for the function-field vocabulary. The arithmetic tensor geometry of Part IV uses the height of the radical and the discriminant of an elliptic curve as test quantities; the general two-error bound is in [Arithmetic Tensor Geometry: The Two-Error Bound for Shared Indices](arithmetic-tensor-geometry.html).

## Radical and Quality

**Definition (radical).** For a nonzero integer $n=\pm\prod_pp^{v_p(n)}$, the **radical** is
$$
\operatorname{rad}(n)=\prod_{p\mid n}p,\qquad \operatorname{rad}(\pm1)=1 .
$$
Thus $\operatorname{rad}(n)$ is the product of the distinct primes dividing $n$, with each prime counted once. More intrinsically, $\operatorname{rad}(n)$ generates the radical of the principal ideal $(n)$ in $\mathbb Z$, in the sense of [Commutative Rings](commutative-rings.html); the notation is the number-field instance of the reduced ideal below.

**Definition (abc triple and quality).** An **abc triple** is a triple of nonzero integers $a,b,c$, pairwise coprime, with $a+b=c$. Its **quality** is
$$
q(a,b,c)=\frac{\log\max\{\lvert a\rvert,\lvert b\rvert,\lvert c\rvert\}}{\log\operatorname{rad}(abc)}
$$
when $\operatorname{rad}(abc)>1$; triples with $\operatorname{rad}(abc)=1$ are the trivial cases $(a,b,c)$ with $a+b=c$ and $abc=\pm1$, and are excluded.

Since $a,b,c$ are pairwise coprime, a prime divides at most one of the three; the radical $\operatorname{rad}(abc)$ is the product of the distinct primes of the three. The definition is unchanged if the triple is multiplied by $-1$ and permuted.

**Examples.**

- $2+3^{10}\cdot109=23^5$: the radical is $2\cdot3\cdot109\cdot23=15042$, so
  $$
  q=\frac{\log(23^5)}{\log(15042)}\approx1.6299 .
  $$
- $1+(2^n-1)=2^n$: for $n\ge1$ the triple is pairwise coprime, and
  $$
  \operatorname{rad}(2^n(2^n-1))=2\operatorname{rad}(2^n-1)\le2^{n+1},
  $$
  so $q(2^n)\ge n/(n+1)\to1$. Thus $\limsup q\ge1$; the lower bound $1$ is elementary.
- $1+8=9$ has radical $2\cdot3=6$ and quality $\log9/\log6\approx1.226$; $1+3=4$ has radical $2\cdot3=6$ and quality $\log4/\log6\approx0.774$.

## The ABC Conjecture

**Conjecture (abc, $\varepsilon$-form).** For every $\varepsilon>0$ there exists a constant $C_\varepsilon>0$ such that for every abc triple $a,b,c$,
$$
\max\{\lvert a\rvert,\lvert b\rvert,\lvert c\rvert\}\le C_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}.
$$

**Equivalent form (quality).** The conjecture is equivalent to saying that for every $\varepsilon>0$ only finitely many abc triples have $q(a,b,c)\ge1+\varepsilon$; equivalently,
$$
\limsup_{\text{abc triples}}q(a,b,c)=1 .
$$
The implication from the $\varepsilon$-form to the limit is immediate. Conversely, if the limit is $1$, then for fixed $\varepsilon>0$ the triples with $q\ge1+\varepsilon$ are finite, and their finitely many values of $\max(\lvert a\rvert,\lvert b\rvert,\lvert c\rvert)/\operatorname{rad}(abc)^{1+\varepsilon}$ are absorbed into $C_\varepsilon$.

**Height form.** For pairwise coprime positive integers $a,b,c$ with $a+b=c$, the height of the point $[a:b:c]\in\mathbb P^2(\mathbb Q)$ is
$$
h(a,b,c)=\log\max\{\lvert a\rvert,\lvert b\rvert,\lvert c\rvert\}
$$
by [Heights on Projective Space and the Product Formula](heights-on-projective-space-and-the-product-formula.html); and the height of the positive integer $\operatorname{rad}(abc)$ is $\log\operatorname{rad}(abc)$. The conjecture reads
$$
h(a,b,c)\le(1+\varepsilon)\log\operatorname{rad}(abc)+C_\varepsilon .
$$
This is the form in which the statement generalises: over a number field, the radical is replaced by the reduced ideal or the reduced divisor of the support of the three elements, and $\log\operatorname{rad}$ by the height of that radical. The definitions over $\mathbb Q$ are the ones used in the rest of this article.

**Status.** The abc conjecture over $\mathbb Q$ is open. The function-field analogue is a theorem (Mason–Stothers, below). The conjecture has a long list of consequences, from the finiteness of solutions of the Fermat curve $x^n+y^n=z^n$ for large $n$ to bounds for the number of solutions of binary forms and to the uniformity of the Mordell conjecture; those consequences are stated in the articles on Diophantine geometry and are not reproved here. In the arithmetic tensor geometry of Part IV the radical height is one of the arithmetic quantities that a lower bound on the cost of a tensor must respect; the two-error bound itself is not a proof of abc, as [The Two-Error Bound on an Informational Sector](the-two-error-bound-on-an-informational-sector.html) states.

## The Frey Curve and Szpiro's Conjecture

**Elliptic curves and their arithmetic invariants.** For an elliptic curve $E/K$ over a number field $K$, the Weierstrass equation has a discriminant $\Delta_E$ and a **minimal discriminant** $\Delta_E^{\min}$ once the equation is chosen minimal at every prime; the **conductor** $N_E$ is the ideal whose prime support is the set of primes of bad reduction, with exponent $1$ at a multiplicative prime and at least $2$ at an additive prime (the precise exponents are those of the local field theory of [Elliptic Curves](elliptic-curves.html) and Part II). Over $\mathbb Q$ one writes $\lvert\Delta_E\rvert$ and $N_E$ for positive integers.

**Conjecture (Szpiro).** For every $\varepsilon>0$ there exists $C_\varepsilon>0$ such that for every elliptic curve $E/\mathbb Q$,
$$
\lvert\Delta_E^{\min}\rvert\le C_\varepsilon N_E^{6+\varepsilon}.
$$
Over a number field $K$ the inequality is stated with the norms of the minimal discriminant ideal and the conductor ideal, or equivalently in the height form
$$
\log N_{K/\mathbb Q}(\Delta_E^{\min})\le(6+\varepsilon)\log N_{K/\mathbb Q}(N_E)+C_{\varepsilon,K}.
$$

**The Frey curve.** Let $a,b,c$ be pairwise coprime positive integers with $a+b=c$. The **Frey curve** of the triple is
$$
E_{a,b,c}:\quad y^2=x(x-a)(x+b).
$$
Its discriminant is
$$
\Delta(E_{a,b,c})=16\,a^2b^2c^2=16(abc)^2 ,
$$
and its conductor is supported at the primes dividing $2abc$; away from $2$, the reduction is multiplicative at the primes dividing $abc$ and good otherwise, so that $N_{E_{a,b,c}}$ is, up to a power of $2$, the radical $\operatorname{rad}(abc)$. The exact powers of $2$ depend on the residues of $a,b,c$ modulo powers of $2$ and do not affect the exponents below.

**The dictionary at statement level.** Substituting the Frey curve into Szpiro's inequality gives
$$
(abc)^2\le C_\varepsilon' \operatorname{rad}(abc)^{6+\varepsilon},
$$
hence the **weak abc inequality**
$$
\max\{a,b,c\}\le C_\varepsilon''\operatorname{rad}(abc)^{3+\varepsilon}.
$$
The abc conjecture gives the stronger exponent $1$:
$$
(abc)^2\le C_\varepsilon\operatorname{rad}(abc)^{2+2\varepsilon},
$$
which is a special case of the Szpiro shape for the Frey curve (the exponent $2+2\varepsilon$ is far below $6+\varepsilon$). Thus the Frey construction shows that the abc conjecture controls the Szpiro ratio for these curves, while the Szpiro inequality with exponent $6$ yields only the weak exponent $3$; the two conjectures are distinct statements at this level, and no equivalence is used in this article. The reader should not infer from the common phrase "abc–Szpiro" that the elementary Frey substitution proves one from the other in both directions.

**The function-field circle.** Over a function field of one variable over an algebraically closed field of characteristic zero, the analogue of the abc conjecture is the theorem of Mason–Stothers stated below. The analogue of Szpiro's inequality for non-isotrivial elliptic curves over such a function field is also a theorem and is proved by Riemann–Hurwitz and the theory of elliptic surfaces; it is the reason the function-field case is a model for what a number-field proof would have to supply. The two statements are not the same statement; the polynomial abc theorem is the one used in this article.

## The Function-Field Theorem: Mason–Stothers

Let $k$ be a field of characteristic zero and let $A,B,C\in k[x]$ be nonzero polynomials, pairwise coprime, with
$$
A+B=C
$$
and not all constant. Write $\operatorname{rad}(ABC)$ for the product of the distinct monic irreducible polynomials dividing $ABC$, and $\deg$ for the degree in $x$.

**Theorem (Mason–Stothers).** Under these hypotheses,
$$
\max\{\deg A,\deg B,\deg C\}\le\deg\operatorname{rad}(ABC)-1 .
$$

**Proof.** Put
$$
W=A'B-AB'=A'C-AC' .
$$
Since $A/C$ is not constant and $\operatorname{char} k=0$, one has $W\ne0$; and $\deg W\le\deg A+\deg B-1$. Let $\alpha$ be a root of $A$ of multiplicity $m\ge1$. At $\alpha$ the polynomial $C=A+B$ does not vanish (the pair $A,B$ is coprime), so in $W=A'C-AC'$ the first term has order $m-1$ and the second order $m$; hence $W$ has order $m-1$ at $\alpha$. Similarly, at a root of $B$ of multiplicity $k$ the expression $W=A'B-AB'$ has order $k-1$, and at a root of $C$ of multiplicity $n$ the expression $W=C'B-CB'$ has order $n-1$ (using $C=A+B$). Therefore the product $\prod_{\mathfrak p}\mathfrak p^{e_{\mathfrak p}-1}=(ABC)/\operatorname{rad}(ABC)$ divides $W$ in $k[x]$. Comparing degrees,
$$
\deg A+\deg B+\deg C-\deg\operatorname{rad}(ABC)\le\deg W\le\deg A+\deg B-1,
$$
so $\deg C\le\deg\operatorname{rad}(ABC)-1$. Applying the same argument to the relations $A=C-B$ and $B=C-A$ bounds $\deg A$ and $\deg B$. $\square$

**Corollary (Fermat for polynomials).** Let $n\ge3$ and let $A,B,C\in k[x]$ be nonzero pairwise coprime polynomials with $A^n+B^n=C^n$. Then $A,B,C$ are constant.

*Proof.* If one is nonconstant, put $A_1=A^n$, $B_1=B^n$, $C_1=C^n$; these are pairwise coprime and satisfy $A_1+B_1=C_1$. Mason bounds $n\deg C\le\deg\operatorname{rad}(A_1B_1C_1)-1\le\deg A+\deg B+\deg C-1\le3\deg C-1$, impossible for $n\ge3$ and $\deg C>0$; permuting the three bounds the other cases. $\square$

**Theorem (function-field abc, geometric form).** Let $X$ be a smooth projective curve over an algebraically closed field $k$ of characteristic zero, of genus $g$, with function field $K=k(X)$. Let $a,b,c\in K^\times$ with $a+b=c$ and with no common zero or pole. Let $S$ be the union of the supports of the divisors of $a,b,c$, and let $h(a)=\deg(a)_\infty$ be the degree of the pole divisor of $a$. Then
$$
\max\{h(a),h(b),h(c)\}\le 2g-2+\lvert S\rvert .
$$
Here $\lvert S\rvert$ is the degree of the reduced divisor $\sum_{P\in S}P$, the function-field **radical** of the triple.

*Proof sketch.* The argument is the derivative argument above in the language of divisors. For the rational map $f=a/c:X\to\mathbb P^1$, the Wronskian $W=a'c-ac'$ is a section whose divisor is bounded below by the reduced divisor of the zeros and poles of $a,b,c$ (the local-order computation at a zero of multiplicity $m$ gives order $m-1$); the degree of $W$ is bounded by the Riemann–Hurwitz formula for $f$, and the difference is the genus term $2g-2$. This is the geometric form of the polynomial argument; on $X=\mathbb P^1$ a polynomial has its only pole at infinity, so $h$ is the degree and $\lvert S\rvert=\deg\operatorname{rad}(ABC)+1$ for coprime polynomials, and the inequality reduces to Mason–Stothers. $\square$

**Remark (characteristic $p$).** The derivative argument fails in characteristic $p$: the derivative of a $p$-th power is zero. Indeed in characteristic $p$ the triple
$$
A=x^p,\qquad B=1,\qquad C=(x+1)^p=x^p+1
$$
is pairwise coprime and satisfies $A+B=C$, but $\operatorname{rad}(ABC)=x(x+1)$ has degree $2$ while $\max\{\deg A,\deg B,\deg C\}=p$; the Mason–Stothers inequality fails for $p>3$. The hypothesis $\operatorname{char}k=0$ (or a replacement such as the nonvanishing of the Wronskian) is essential; over a function field of characteristic $p$ the abc statement requires the characteristic-$p$ correction.

## The Number-Field and Function-Field Dictionary

| number field | function field |
|---|---|
| $a,b,c\in\mathbb Z$ pairwise coprime, $a+b=c$ | $A,B,C\in k[x]$ pairwise coprime, $A+B=C$ |
| $\operatorname{rad}(abc)=\prod_{p\mid abc}p$ | $\operatorname{rad}(ABC)=\prod_{\mathfrak p\mid ABC}\mathfrak p$ (squarefree) |
| $\log\operatorname{rad}(abc)$ | $\deg\operatorname{rad}(ABC)$ |
| height $\log\max(\lvert a\rvert,\lvert b\rvert,\lvert c\rvert)$ | $\max(\deg A,\deg B,\deg C)$ |
| abc conjecture: exponent $1+\varepsilon$ | Mason–Stothers: exponent $1$, with $-1$ |
| open | theorem (characteristic zero) |
| the archimedean place contributes to the height | the place at infinity contributes the pole order |
| elliptic curve $E/\mathbb Q$, discriminant and conductor | elliptic surface over the curve, discriminant and conductor divisors |
| Szpiro conjecture: $6+\varepsilon$ | Szpiro inequality for non-isotrivial elliptic surfaces: theorem |

The table is a dictionary of statements, not a transfer of proofs: the number-field column has an archimedean place and an infinite places set with a product formula, whereas the function-field column is one-variable geometry; the genus term $2g-2$ in the geometric form is what the constant $-1$ of the polynomial case becomes.

## Summary

The radical of an abc triple is the product of its distinct primes, and the quality $q=\log\max(\lvert a\rvert,\lvert b\rvert,\lvert c\rvert)/\log\operatorname{rad}(abc)$ is conjectured to have upper limit $1$; equivalently $\max(\lvert a\rvert,\lvert b\rvert,\lvert c\rvert)\le C_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}$. The conjecture is open over $\mathbb Q$. The Frey curve $y^2=x(x-a)(x+b)$ has discriminant $16(abc)^2$ and conductor supported on $2abc$; Szpiro's inequality $\lvert\Delta\rvert\le C_\varepsilon N^{6+\varepsilon}$ gives only the exponent $3$ on the radical, whereas abc gives exponent $1$. The function-field theorem of Mason–Stothers states $\max(\deg A,\deg B,\deg C)\le\deg\operatorname{rad}(ABC)-1$ in characteristic zero, with the geometric form $\max h\le2g-2+\lvert S\rvert$ on a curve; it fails in characteristic $p$ for $x^p+1=(x+1)^p$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\operatorname{rad}(n)$ | product of the distinct primes dividing $n$ |
| $q(a,b,c)$ | quality $\log\max(\lvert a\rvert,\lvert b\rvert,\lvert c\rvert)/\log\operatorname{rad}(abc)$ |
| $h(a,b,c)$ | height of $[a:b:c]$ |
| $\Delta_E$, $\Delta_E^{\min}$ | discriminant and minimal discriminant |
| $N_E$ | conductor |
| $E_{a,b,c}$ | Frey curve $y^2=x(x-a)(x+b)$ |
| $\operatorname{rad}(ABC)$ | product of distinct monic irreducible factors |
| $g$ | genus in the function-field form |
| $S$ | union of supports of the divisors of $a,b,c$ |

## Further Reading

- [Heights on Projective Space and the Product Formula](heights-on-projective-space-and-the-product-formula.html), for the height notation used in the height form of abc.
- [Elliptic Curves](elliptic-curves.html), for Weierstrass equations, discriminants and reduction.
- [Global Fields](global-fields.html), for the number-field/function-field comparison.
- Joseph H. Silverman, *Arithmetic of Elliptic Curves* (Springer, 2nd ed. 2009), for the conductor, the minimal discriminant and the Frey curve.
- Serge Lang, *Algebra* (Springer, revised 3rd ed. 2002), and the surveys of the abc conjecture by Granville and Tucker, for the polynomial abc theorem and the function-field dictionary.
- Enrico Bombieri and Walter Gubler, *Heights in Diophantine Geometry* (Cambridge University Press, 2006), for the height form of abc and the abc–Szpiro circle.
