# __The Two Sectors of a General Algebra and the Exchange__

## Introduction

Let $A$ be a finite-dimensional unital associative real algebra with an involution $\sigma$, and let
$$
A^{+}=\{a\in A:\sigma(a)=a\},\qquad
A^{-}=\{a\in A:\sigma(a)=-a\}
$$
be its informational and material sectors. The two sectors have the same vector-space status — $A=A^{+}\oplus A^{-}$ — but different products and different spectral behaviour. An **exchange** is a real-linear isomorphism $J:A\to A$ that swaps the sectors and anticommutes with the involution:
$$
J(A^{+})=A^{-},\qquad J(A^{-})=A^{+},\qquad J\sigma=-\sigma J.
$$
This article develops the general theory of the exchange: its existence criterion, the distinction between a linear and a multiplicative (= central) exchange, its action on the common forms, on the reduced polynomial and on the centre, and the coordinate dictionary between the sectors. The informational sector is [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html), the material sector is [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html), and the common object is [The Common Object of the Informational and Material Theories](the-common-object-of-the-informational-and-material-theories.html). The biquaternion instance is [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html).

## The Two Sectors

For every $a\in A$,
$$
a=a^{+}+a^{-},\qquad
a^{+}=\tfrac12(a+\sigma(a)),\qquad
a^{-}=\tfrac12(a-\sigma(a)).
$$
The decomposition is direct because $A^{+}\cap A^{-}=\{0\}$; it uses only $\operatorname{char}k\neq2$. In a complex $*$-algebra the involution is conjugate-linear and the decomposition is real-linear; in a real algebra it is real-linear. The two sectors carry the following product and bracket closures:
$$
[A^{-},A^{-}]\subseteq A^{-},\qquad
[A^{+},A^{+}]\subseteq A^{-},\qquad
[A^{+},A^{-}]\subseteq A^{+},
$$
and, for the symmetrised product $a\bullet b=\tfrac12(ab+ba)$,
$$
A^{-}\bullet A^{-}\subseteq A^{+},\qquad
A^{+}\bullet A^{+}\subseteq A^{+},\qquad
A^{+}\bullet A^{-}\subseteq A^{-}.
$$
Thus $A^{-}$ is a Lie algebra under the commutator and $A^{+}$ is a Jordan algebra under the symmetrised product. The plain product of two elements $x,y\in A^{-}$ splits as $xy=x\bullet y+\tfrac12[x,y]$ with $x\bullet y\in A^{+}$ and $[x,y]\in A^{-}$; in general it has components in both sectors. The square of a single material element lies in $A^{+}$.

*Proof of the closure table.* If $\sigma(x)=\epsilon x$ and $\sigma(y)=\eta y$ with $\epsilon,\eta\in\{\pm1\}$, then $\sigma(xy)=\eta\epsilon yx=\epsilon\eta yx$ and $\sigma(yx)=\epsilon\eta xy$. Hence
$$
\sigma([x,y])=\epsilon\eta(yx-xy)=-\epsilon\eta[x,y],\qquad
\sigma(x\bullet y)=\epsilon\eta(x\bullet y).
$$
For $(\epsilon,\eta)=(-1,-1),(1,1),(1,-1)$ these identities give respectively the three commutator inclusions and the three symmetrised inclusions. The bracket is antisymmetric and the Jacobi identity follows by expanding the associative product, so $A^{-}$ is a Lie algebra. $\square$

The sectors can have different dimensions. In a complex algebra the scalar $i$ gives $iA^{+}=A^{-}$ and $iA^{-}=A^{+}$, so the dimensions are equal in that case; in a real algebra this scalar is not available and the dimensions may differ. Two standard real examples illustrate the obstruction:

- For $A=\mathbb H$ with quaternion conjugation, $A^{+}=\mathbb R$ has dimension $1$ and $A^{-}=\mathbb R^3$ has dimension $3$; there is no exchange.
- For $A=M_n(\mathbb R)$ with the transpose, $A^{+}=\mathrm{Sym}_n(\mathbb R)$ has dimension $n(n+1)/2$ and $A^{-}=\mathfrak{so}(n)$ has dimension $n(n-1)/2$; the dimensions are equal only for $n=0$, so there is no exchange for every $n\ge1$.

*Proof.* In a complex algebra $\sigma(ix)=\bar i\,\sigma(x)=-i\,\sigma(x)$, so multiplication by $i$ reverses the sign of every element; since $i^{-1}=-i$, it is a bijection $A^{+}\to A^{-}$ with inverse $-i$, and the dimensions are equal. For the quaternions, writing $q=a+\vec v$ with $a\in\mathbb R$ and $\vec v\in\operatorname{Im}\mathbb H$ gives $\sigma(q)=a-\vec v$, so $A^{+}=\mathbb R$ has dimension $1$ and $A^{-}=\operatorname{Im}\mathbb H$ has dimension $3$. For $M_n(\mathbb R)$ with transpose, symmetric matrices have $n$ diagonal and $n(n-1)/2$ upper-off-diagonal entries, dimension $n(n+1)/2$, while skew-symmetric matrices have $n(n-1)/2$; equality would require $n=0$. $\square$

## Existence of a Linear Exchange

**Proposition.** An exchange exists if and only if $\dim_{\mathbb R}A^{+}=\dim_{\mathbb R}A^{-}$. In that case the exchange can be chosen with $J^{2}=-\mathrm{id}$.

*Proof.* Necessity: $J$ restricts to a real-linear bijection $A^{+}\to A^{-}$, so the dimensions are equal. Conversely, assume $\dim A^{+}=\dim A^{-}=m$ and choose a real-linear isomorphism $\digamma:A^{+}\to A^{-}$. Define
$$
Jx=\digamma x\quad(x\in A^{+}),\qquad
Jy=-\digamma^{-1}y\quad(y\in A^{-}).
$$
For $x\in A^{+}$, $J\sigma x=Jx=\digamma x$ and $-\sigma Jx=-\sigma(\digamma x)=\digamma x$ because $\digamma x\in A^{-}$; for $y\in A^{-}$, $J\sigma y=J(-y)=\digamma^{-1}y$ and $-\sigma Jy=-\sigma(-\digamma^{-1}y)=\digamma^{-1}y$ because $\digamma^{-1}y\in A^{+}$. Hence $J\sigma=-\sigma J$. Moreover $J(\digamma x)=-\digamma^{-1}(\digamma x)=-x$ and $J(-\digamma^{-1}y)=-\digamma(\digamma^{-1}y)=-y$, so $J^{2}=-\mathrm{id}$. $\square$

The construction is not canonical: a different choice of $\digamma$ gives a different exchange. The set of exchanges is a torsor for $\mathrm{GL}(A^{+})\times\mathrm{GL}(A^{-})$: if $J_{1},J_{2}$ are exchanges, then $J_{2}^{-1}J_{1}$ preserves each sector and commutes with $\sigma$; conversely, composing an exchange with any such isomorphism gives another exchange. A pair of exchanges differs by a linear automorphism commuting with $\sigma$ and preserving both sectors.

The condition $\dim A^{+}=\dim A^{-}$ is only a linear condition. It does not require the exchange to preserve the product, the trace, the norm or the inner product. If $J$ is required to be multiplicative, or to be a similitude of a form, additional conditions appear.

## The Multiplicative Exchange

**Proposition (central exchange).** Let $j\in Z(A)$ be a central element with $j^{2}=-1$ and $\sigma(j)=-j$. Then $J=L_{j}$, where $L_{j}(x)=jx$, is an exchange with $J^{2}=-\mathrm{id}$. Conversely, if $L_{j}$ is an exchange for a central $j$, then $j\in A^{-}$, equivalently $\sigma(j)=-j$, and $L_{j}^{2}=-\mathrm{id}$ if and only if $j^{2}=-1$.

*Proof.* For $x\in A^{+}$, $\sigma(jx)=\sigma(x)\sigma(j)=x(-j)=-jx$, so $jx\in A^{-}$; for $x\in A^{-}$, $\sigma(jx)=(-x)(-j)=jx$, so $jx\in A^{+}$. Since $j^{2}=-1$, $L_{j}$ is invertible with inverse $-L_{j}$, hence $jA^{+}=A^{-}$ and $jA^{-}=A^{+}$. Also $\sigma(jx)=\sigma(x)\sigma(j)=-j\sigma(x)$, so $J\sigma=-\sigma J$. Conversely, if $L_{j}$ is an exchange, then $j=L_{j}(1)$ with $1\in A^{+}$ forces $j\in A^{-}$; since $j$ is central, $L_{j}^{2}=L_{j^{2}}$ and $L_{j}^{2}(1)=j^{2}$, so $J^{2}=-\mathrm{id}$ is equivalent to $j^{2}=-1$. $\square$

A central element $j$ with $j^{2}=-1$ and $\sigma(j)=j$ preserves the sectors rather than exchanging them: $\sigma(jx)=\sigma(x)j=j\sigma(x)$, and $jx$ has the same parity as $x$. The sign of $j$ under $\sigma$ is therefore the switch between exchange and preservation.

**The three conditions.** It is important to separate:

- a **linear exchange**: only $\dim A^{+}=\dim A^{-}$ is needed;
- a **central exchange** (without normalising its square): a central anti-fixed invertible element $j$ is needed;
- a **central exchange with $J^{2}=-\mathrm{id}$**: a central anti-fixed element $j$ with $j^{2}=-1$ is needed.

The three conditions are independent. The matrix algebra $M_n(\mathbb C)$ with the conjugate transpose has $\dim A^{+}=\dim A^{-}=n^{2}$ and the central exchange $j=iI$, with $\sigma(iI)=-iI$ and $j^{2}=-I$. The product algebra $\mathbb R\times\mathbb R$ with the swap involution $\sigma(x,y)=(y,x)$ has $A^{+}=\{(t,t)\}$ and $A^{-}=\{(t,-t)\}$, both one-dimensional, so a linear exchange exists; but every element of its centre $\mathbb R\times\mathbb R$ has square with non-negative coordinates and no element has square $-1$, so it has no central exchange with $J^{2}=-\mathrm{id}$. The quaternion algebra $\mathbb H$ has $\dim A^{+}=1$ and $\dim A^{-}=3$, so it has no exchange at all. The biquaternion algebra $\mathbb B$ has the central exchange $j=i e_t$.

*Proof of these examples.* In $M_n(\mathbb C)$, $j=iI$ is central, $\sigma(j)=\bar iI=-iI$ and $j^{2}=-I$, so $L_j$ is a central exchange with square $-\mathrm{id}$. In $\mathbb R\times\mathbb R$ with swap, $A^{+}=\{(t,t)\}$ and $A^{-}=\{(t,-t)\}$ both have dimension one, so a linear exchange exists; every central element has square $(x^{2},y^{2})$ with non-negative coordinates, so $j^{2}=(-1,-1)$ has no solution. Thus there is no central exchange with square $-\mathrm{id}$, although a linear exchange exists. For $\mathbb H$ the dimension inequality excludes every exchange. $\square$

## The Action on the Forms

Let $N$ be a non-degenerate quadratic form on $A$ and $H$ a positive-definite inner product. If $J$ is a similitude of $N$ with multiplier $c$, that is $N(Jx)=cN(x)$ for all $x\in A$, then $J$ maps the level set $\{x\in A^{+}:N(x)=a\}$ onto $\{y\in A^{-}:N(y)=ca\}$ and maps the null cone of one sector onto the null cone of the other when $c\neq0$. Similarly, if $J$ is an isometry of $H$, it maps the metric structure of one sector to that of the other.

For a central exchange $J=L_{j}$:

- If $N$ is multiplicative and $\sigma$-invariant with $N(1)=1$, then $N(Jx)=N(j)N(x)$ with $N(j)=\varepsilon_{j}\in\{\pm1\}$. Hence $J$ sends the null cone of one sector onto the null cone of the other, and preserves or reverses the sign of $N$ according to $\varepsilon_{j}$.
- If $H$ is compatible with the involution, $H(ax,b)=H(x,\sigma(a)b)$, then
$$
H(jx,jy)=H(x,\sigma(j)jy)=H(x,(-j)jy)=H(x,-j^{2}y)=H(x,y),
$$
so $J$ is an $H$-isometry.

Without these hypotheses no statement about $N$ or $H$ under a general linear exchange is available: a general linear exchange need not be a similitude of either form. The biquaternion exchange satisfies both: $H(J\tilde Q)=H(\tilde Q)$, $N(J\tilde Q)=-N(\tilde Q)$ with $N(j)=-1$, and $P(J\tilde Q)=-P(\tilde Q)$ on the full algebra, as recorded in [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html).

## The Action on the Reduced Polynomial

Let $x\in A$ be a degree-two element with reduced polynomial
$$
p_{x}(\eta)=\eta^{2}-\tau(x)\eta+\nu(x),
$$
with central coefficients. For a central exchange $J=L_{j}$ with $j^{2}=-1$ and $\sigma(j)=-j$, the element $Jx=jx$ has reduced polynomial
$$
p_{Jx}(\eta)=\eta^{2}-j\,\tau(x)\,\eta-\nu(x).
$$
Hence
$$
\tau(Jx)=j\,\tau(x),\qquad
\nu(Jx)=-\nu(x),\qquad
\Delta(Jx)=-\Delta(x),
$$
where $\Delta=\tau^{2}-4\nu$ is the discriminant. In particular $J$ maps the non-radial set of one sector onto the non-radial set of the other.

*Proof.* Since $j$ is central and invertible, $Jx=jx$ generates with $j$ the same subalgebra as $x$, and $x=-j(Jx)$. Substituting $x=-jy$ in $x^{2}-\tau(x)x+\nu(x)=0$ gives
$$
(-jy)^{2}-\tau(x)(-jy)+\nu(x)=-y^{2}+j\tau(x)y+\nu(x)=0,
$$
so $y^{2}-j\tau(x)y-\nu(x)=0$. The relation is minimal of degree two because $j$ is invertible and $x$ has degree two; it is therefore the reduced polynomial of $y=Jx$. Reading the coefficients gives the formulas for $\tau$ and $\nu$, and
$$
\Delta(Jx)=\tau(Jx)^{2}-4\nu(Jx)=j^{2}\tau(x)^{2}+4\nu(x)=-\tau(x)^{2}+4\nu(x)=-\Delta(x).\qquad\square
$$

A general exchange that is not multiplicative has no such action on the reduced polynomial unless it is separately required to be a similitude of the polynomial data; the proposition is a calculation with the minimal relation and is specific to the central exchange.

## The Centre and the Coordinate Dictionary

A central exchange $J=L_{j}$ preserves the centre $Z(A)$ and acts on it as multiplication by $j$. The centre becomes a complex vector space with $j$ acting as a complex unit, and $\sigma$ acts on it with $j$ anti-fixed. If $z\in Z(A)\cap A^{+}$ then $jz\in Z(A)\cap A^{-}$, and the decomposition $Z(A)=Z^{+}\oplus Z^{-}$ is exchanged. A general linear exchange need not preserve the centre.

For the coordinate dictionary, suppose $\dim A^{+}=\dim A^{-}=m$. Let $(e_1,\ldots,e_m)$ be a real basis of $A^{+}$ and let $J$ be an exchange with $J^{2}=-\mathrm{id}$. Then $(f_1,\ldots,f_m)$ with $f_i=Je_i$ is a real basis of $A^{-}$. Writing
$$
x=\sum_{i=1}^{m}x_i e_i\in A^{+},\qquad
y=\sum_{i=1}^{m}y_i f_i\in A^{-},
$$
the exchange is
$$
Jx=\sum_{i=1}^{m}x_i f_i,\qquad
Jy=-\sum_{i=1}^{m}y_i e_i.
$$
In the pair of bases $(e,f)$ the matrix of the exchange is $\begin{pmatrix}0&-I\\ I&0\end{pmatrix}$; the dictionary between the coordinates of $x$ and of $Jx$ is the identity in these adapted bases. In the algebra's given coordinates the dictionary is the matrix of $J$.

*Proof.* For the centre, if $z\in Z(A)$ then $jz$ commutes with every element because $j$ and $z$ do; $J^{-1}=-L_j$ gives equality, and $J$ acts on $Z(A)$ as multiplication by $j$. If $z\in Z(A)\cap A^{+}$, then $\sigma(jz)=z(-j)=-jz$, so $jz\in Z(A)\cap A^{-}$; applying the inverse gives the exchanged decomposition $Z(A)=Z^{+}\oplus Z^{-}$. For the dictionary, $f_i=Je_i$ is a basis of $A^{-}$ because $J$ maps $A^{+}$ bijectively to $A^{-}$; $Jx=\sum x_i f_i$ and $J(\sum y_i f_i)=-\sum y_i e_i$ because $J^{2}=-\mathrm{id}$. The resulting matrix in the ordered basis $(e,f)$ has columns $(0,I)$ and $(-I,0)$, namely $\begin{pmatrix}0&-I\\ I&0\end{pmatrix}$. $\square$

## Examples

| algebra $A$ | involution | $\dim A^{+}$ | $\dim A^{-}$ | exchange |
| --- | --- | ---: | ---: | --- |
| $\mathbb C$ | conjugation | $1$ | $1$ | central $j=i$ |
| $\mathbb C\oplus\mathbb C$ | conjugation | $2$ | $2$ | central $j=(i,i)$ |
| $M_n(\mathbb C)$ | conjugate transpose | $n^2$ | $n^2$ | central $j=iI$ |
| $\mathbb H$ | quaternion conjugation | $1$ | $3$ | none |
| $M_n(\mathbb R)$ | transpose | $n(n+1)/2$ | $n(n-1)/2$ | none for $n\ge1$ |
| $\mathbb R\times\mathbb R$ | swap | $1$ | $1$ | linear, no central with $j^2=-1$ |
| $\mathbb B=\mathbb C\otimes\mathbb H$ | Hermitian conjugation | $4$ | $4$ | central $j=i e_t$ |

The table shows that dimension equality is a linear condition and that multiplicativity is a separate problem: the product algebra $\mathbb R\times\mathbb R$ has a linear exchange but no central exchange with $J^2=-1$, while $M_n(\mathbb C)$ has both. The biquaternion algebra is the minimal complex instance in which both sectors are four-dimensional, both forms are non-degenerate and the central exchange is the scalar $i e_t$.

## Limits

The exchange is a real-linear isomorphism of a finite-dimensional real algebra. It does not presuppose a topology, a positive cone, a norm, a state or a physical interpretation. The central exchange uses the centre of the algebra and the scalar $i$ of the coefficient field; a general linear exchange need not be compatible with the product, the trace, the norm or the inner product. The dimension criterion and the form identities are algebraic statements. In infinite dimension the dimension equality is replaced by an isomorphism hypothesis and the existence of a bounded or unbounded exchange is a separate analytic question.

## Summary

The two sectors $A^{+}$ and $A^{-}$ are the fixed and anti-fixed spaces of an involution and satisfy $A=A^{+}\oplus A^{-}$. An exchange is a real-linear isomorphism $J$ with $J(A^{+})=A^{-}$, $J(A^{-})=A^{+}$ and $J\sigma=-\sigma J$. A linear exchange exists exactly when $\dim A^{+}=\dim A^{-}$, and can be chosen with $J^{2}=-\mathrm{id}$. A central exchange is $J=L_{j}$ for a central $j$ with $\sigma(j)=-j$; it has $J^{2}=-\mathrm{id}$ exactly when $j^{2}=-1$. A central exchange scales a multiplicative norm by $N(j)=\pm1$, preserves a compatible positive-definite inner product, maps the reduced polynomial $\eta^{2}-\tau\eta+\nu$ to $\eta^{2}-j\tau\eta-\nu$, sends the discriminant $\Delta$ to $-\Delta$, and acts on the centre by multiplication by $j$. The coordinate dictionary in adapted bases is $(x_i)\mapsto(x_i)$ on $A^{+}$ and $(y_i)\mapsto(-y_i)$ on $A^{-}$. In the biquaternion algebra $J(\tilde Q)=i\tilde Q$ exchanges $\mathbb B_\Psi$ and $\mathbb B_\Phi$ with the coordinate dictionary $(q_t,\vec q')=(-q'_t,\vec q)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A^{+},A^{-}$ | informational and material sectors |
| $J$ | exchange: $J(A^{+})=A^{-}$, $J(A^{-})=A^{+}$, $J\sigma=-\sigma J$ |
| $j$ | central element with $j^{2}=-1$, $\sigma(j)=-j$ |
| $L_{j}$ | left multiplication by $j$ |
| $\tau$ | trace on $A$ |
| $\nu$ | the norm coefficient of the reduced polynomial |
| $\Delta$ | discriminant $\tau^{2}-4\nu$ |
| $\digamma$ | a chosen real-linear isomorphism $A^{+}\to A^{-}$ |

## Further Reading

- [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html). The detailed exchange theory and the form calculations.
- [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The central element construction.
- [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The sector $A^{+}$.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general material sector.
- [The Common Object of the Informational and Material Theories](the-common-object-of-the-informational-and-material-theories.html). The common data and the sector asymmetry.
- [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html). The decomposition when $\sigma$ is an isometry.
- [The Spectrum and the Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html). The reduced polynomial.
- [The Discriminant on the Two Sectors](the-discriminant-on-the-two-sectors.html). The discriminant and the exchange.
- [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html). The biquaternion instance.
