# __The Exchange Between the Two Sectors__

## Introduction

An **exchange** is a real-linear isomorphism of the algebra that swaps the informational and material sectors and anticommutes with the involution. The canonical example is left multiplication by a central element $j$ with $j^{2}=-1$ and $\sigma(j)=-j$; in the biquaternion algebra it is $j=i\,e_t$. This article defines exchanges, proves that an exchange exists exactly when the two sectors have the same dimension, separates the linear exchange from the multiplicative one, computes the action on the forms and on the reduced polynomial, and records the coordinate dictionary. The central element construction alone is [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html); the orthogonality of the sectors is [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite. The exchange is written $J$; a central element is $j\in Z(A)$.

## Definition and General Properties

**Definition.** An **exchange** between the sectors is a real-linear isomorphism $J:A\to A$ with
$$
J(A^{-})=A^{+},\qquad J(A^{+})=A^{-},\qquad J\sigma=-\sigma J.
$$

**Proposition (the square of an exchange).** If $J$ is an exchange then $J^{2}$ commutes with $\sigma$ and preserves each sector. A pair of exchanges differs by a real-linear isomorphism commuting with $\sigma$ and preserving both sectors; the set of exchanges is a torsor for $\mathrm{GL}(A^{+})\times\mathrm{GL}(A^{-})$.

*Proof.* From $J\sigma=-\sigma J$ and $\sigma^{2}=\mathrm{id}$, multiplying on the left by $J^{-1}$ gives $\sigma=-J^{-1}\sigma J$, that is $J\sigma J^{-1}=-\sigma$. Squaring, $J^{2}\sigma J^{-2}=\sigma$, so $J^{2}$ commutes with $\sigma$; since $J$ swaps the sectors, $J^{2}$ preserves each. If $J_{1},J_{2}$ are exchanges, then $T=J_{2}^{-1}J_{1}$ preserves each sector and commutes with $\sigma$; conversely composing an exchange with any $\sigma$-commuting isomorphism preserving the sectors gives an exchange. $\square$

**Proposition (existence).** An exchange exists if and only if $\dim A^{+}=\dim A^{-}$. In that case it can be chosen with $J^{2}=-\mathrm{id}$.

*Proof.* Necessity: $J$ restricts to a linear bijection $A^{+}\to A^{-}$. Conversely, suppose $\dim A^{+}=\dim A^{-}=m$ and choose a real-linear isomorphism $\digamma_{\mathrm{map}}:A^{+}\to A^{-}$. Define $Jx=\digamma_{\mathrm{map}} x$ for $x\in A^{+}$ and $Jy=-\digamma_{\mathrm{map}}^{-1}y$ for $y\in A^{-}$. This is a linear isomorphism exchanging the sectors. For $x\in A^{+}$,
$$
J\sigma x=Jx=\digamma_{\mathrm{map}} x,\qquad -\sigma Jx=-\sigma(\digamma_{\mathrm{map}} x)=\digamma_{\mathrm{map}} x,
$$
because $\digamma_{\mathrm{map}} x\in A^{-}$; for $y\in A^{-}$,
$$
J\sigma y=J(-y)=\digamma_{\mathrm{map}}^{-1}y,\qquad -\sigma Jy=-\sigma(-\digamma_{\mathrm{map}}^{-1}y)=\digamma_{\mathrm{map}}^{-1}y,
$$
so $J\sigma=-\sigma J$. Finally $J(\digamma_{\mathrm{map}} x)=-\digamma_{\mathrm{map}}^{-1}(\digamma_{\mathrm{map}} x)=-x$ and $J(-\digamma_{\mathrm{map}}^{-1}y)=-\digamma_{\mathrm{map}}(\digamma_{\mathrm{map}}^{-1}y)=-y$, so $J^{2}=-\mathrm{id}$. $\square$

Thus the dimension equality is the only obstruction to a linear exchange. In particular the quaternion algebra with quaternion conjugation has $\dim A^{+}=1$ and $\dim A^{-}=3$, so it has no exchange; the matrix algebra $M_{n}(\mathbb R)$ with the transpose has $\dim A^{+}=n(n+1)/2$ and $\dim A^{-}=n(n-1)/2$, so it has no exchange for $n\ge2$.

**Corollary (complex structure).** An exchange with $J^{2}=-\mathrm{id}$ makes $A$ a complex vector space by $(a+ib)x=ax+bJx$. The complex structure need not be compatible with the multiplication: $J$ is multiplication by a central scalar exactly when it is of the form $L_{j}$ below.

*Proof.* Since $J$ is real-linear and $J^{2}=-\mathrm{id}$, the rule defines scalar multiplication by $a+ib$ with $i^{2}$ acting as $J^{2}=-\mathrm{id}$; distributivity and associativity follow from real-linearity, and $i(jx)=J(Jx)=-x$. Compatibility with the product would require $J(xy)=J(x)y=xJ(y)$ for all $x,y$, which is the condition that $J$ be left multiplication by the central element $J(1)$; a general linear exchange need not satisfy it. $\square$

## The Multiplicative Exchange

**Proposition (the central exchange).** Let $j\in Z(A)$ with $j^{2}=-1$ and $\sigma(j)=-j$. Then $J=L_{j}$, $J(x)=jx$, is an exchange, $J^{2}=-\mathrm{id}$, and $J=L_{j}$ preserves the centre and is $\mathbb C$-linear for the complex structure it defines. Conversely, if $L_{j}$ is an exchange for a central $j$, then $j\in A^{-}$, so $\sigma(j)=-j$; and $L_{j}^{2}=-\mathrm{id}$ holds exactly when $j^{2}=-1$.

*Proof.* For $x\in A^{+}$, $\sigma(jx)=\sigma(x)\sigma(j)=x(-j)=-jx$, so $jx\in A^{-}$; for $x\in A^{-}$, $\sigma(jx)=(-x)(-j)=jx$, so $jx\in A^{+}$. Since $j^{2}=-1$, $L_{j}$ is invertible with inverse $-L_{j}$, so $jA^{+}=A^{-}$ and $jA^{-}=A^{+}$. Also $\sigma(jx)=\sigma(x)\sigma(j)=-j\sigma(x)$, so $J\sigma=-\sigma J$. If $L_{j}$ is an exchange, then $j=L_{j}(1)$ with $1\in A^{+}$ forces $j\in A^{-}$; since $j$ is central, $L_{j}^{2}=L_{j^{2}}$ and $L_{j}^{2}(1)=j^{2}$, so $L_{j}^{2}=-\mathrm{id}$ is equivalent to $j^{2}=-1$. $\square$

A central $j$ with $j^{2}=-1$ and $\sigma(j)=j$ preserves the sectors rather than exchanging them: $\sigma(jx)=\sigma(x)j=j\sigma(x)$ and $jx$ has the same parity as $x$. This is the sign rule of [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html).

**Existence of the two kinds.** A central exchange with $J^{2}=-\mathrm{id}$ requires a central anti-fixed element with square $-1$; a linear exchange requires only $\dim A^{+}=\dim A^{-}$, and a central exchange without the normalisation $J^{2}=-\mathrm{id}$ requires a central anti-fixed invertible element $j$ (then $L_{j}$ swaps the sectors and $L_{j}^{2}=L_{j^{2}}$ is a fixed central scalar). The two conditions are independent. The matrix algebra $M_{n}(\mathbb C)$ with the conjugate transpose has $\dim A^{+}=\dim A^{-}=n^{2}$ and the central exchange $j=iI$, $\sigma(iI)=-iI$, $j^{2}=-I$. The quaternion algebra has no exchange at all. The product algebra $\mathbb R\times\mathbb R$ with the swap involution $\sigma(x,y)=(y,x)$ has $A^{+}=\{(t,t)\}$ and $A^{-}=\{(t,-t)\}$ of dimension one, so it has a linear exchange, while every element of its centre $\mathbb R\times\mathbb R$ has square with non-negative coordinates and no element has square $-1$; it has no central exchange with $J^{2}=-\mathrm{id}$. The biquaternion algebra has the central exchange $j=i\,e_t$; the exchange article of the instance is [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html).

*Proof of the examples.* In $M_n(\mathbb C)$ with conjugate transpose, $j=iI$ is central, $\sigma(j)=\bar iI=-iI$ and $j^{2}=-I$, so $L_j$ has $L_j^{2}=-\mathrm{id}$. In $\mathbb R\times\mathbb R$ with the swap involution, $A^{+}=\{(t,t)\}$ and $A^{-}=\{(t,-t)\}$ are both one-dimensional, so the criterion gives a linear exchange. The centre is $\mathbb R\times\mathbb R$; its elements satisfy $(x,y)^{2}=(x^{2},y^{2})$, whose coordinates are non-negative, so no square equals $(-1,-1)=-1$. Hence there is no central exchange with $J^{2}=-\mathrm{id}$. For $\mathbb H$, $\dim A^{+}=1$ and $\dim A^{-}=3$, so the dimension criterion excludes every exchange. $\square$

## The Action on the Forms

Let $J$ be an exchange. If $J$ is a similitude of $N$ with multiplier $c$, that is $N(Jx)=cN(x)$ for all $x\in A$, then $J$ maps the level set $\{x\in A^{+}:N(x)=a\}$ onto $\{y\in A^{-}:N(y)=ca\}$ and maps the null cone of one sector onto the null cone of the other when $c\ne0$. The analogous statement holds for $H$ and for each quadratic form on $A$.

**Proposition (the central exchange on $N$ and $H$).** Let $j\in Z(A)$ with $j^{2}=-1$, $\sigma(j)=-j$, and $J=L_{j}$.
- If (N-mult) and (N-iso) hold with $N(1)=1$, then $N(Jx)=\varepsilon_{j}N(x)$ with $\varepsilon_{j}=N(j)\in\{\pm1\}$; in particular $J$ maps the null cone of one sector onto the null cone of the other.
- If (H-compat) holds, then $H(Jx,Jy)=H(x,y)$ for all $x,y\in A$; thus $J$ is an $H$-isometry.

*Proof.* For $N$: $N(jx)=N(j)N(x)$, and $N(j)^{2}=N(j^{2})=N(-1)=1$ (from $N(1)=1$ and $N(-1)^{2}=N(1)$ in the real setting), so $N(j)=\pm1$. For $H$: using (H-compat) twice,
$$
H(jx,jy)=H(x,\sigma(j)jy)=H(x,(-j)jy)=H(x,-j^{2}y)=H(x,y). \qquad\square
$$
Without these hypotheses no statement about $N$ or $H$ under $J$ is available; a general linear exchange need not be a similitude of either form. The biquaternion exchange satisfies both: $H(J\tilde Q)=H(\tilde Q)$, $N(J\tilde Q)=-N(\tilde Q)$ with $N(j)=-1$, and $P(J\tilde Q)=-P(\tilde Q)$, $\mathrm{Kr}(J\tilde Q)=\mathrm{Kr}(\tilde Q)$ on the full algebra, as recorded in [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html).

## The Action on the Reduced Polynomial and on the Centre

**Proposition (the central exchange and the reduced polynomial).** Let $j\in Z(A)$ with $j^{2}=-1$, $\sigma(j)=-j$, and suppose $x\in A$ is a degree-two element with reduced polynomial $p_{x}(\eta)=\eta^{2}-\tau(x)\eta+\nu(x)$ and central coefficients. Then $Jx=jx$ is degree-two with reduced polynomial
$$
p_{Jx}(\eta)=\eta^{2}-j\,\tau(x)\,\eta-\nu(x),
$$
so
$$
\tau(Jx)=j\,\tau(x),\qquad \nu(Jx)=-\nu(x),\qquad \Delta(Jx)=-\Delta(x).
$$
In particular $J$ maps the non-radial set of one sector onto the non-radial set of the other.

*Proof.* Since $j$ is central and invertible, $y=jx$ generates with $j$ the same subalgebra as $x$, and $x=-jy$. Substituting $x=-jy$ in $x^{2}-\tau(x)x+\nu(x)=0$ gives
$$
(-jy)^{2}-\tau(x)(-jy)+\nu(x)=-y^{2}+j\tau(x)y+\nu(x)=0,
$$
so $y^{2}-j\tau(x)y-\nu(x)=0$. The coefficients are central, and the relation is minimal of degree two because $j$ is invertible and $x$ has degree two; hence it is the reduced polynomial of $y$. Reading the coefficients gives $\tau(Jx)=j\tau(x)$ and $\nu(Jx)=-\nu(x)$, and then
$$
\Delta(Jx)=\tau(Jx)^{2}-4\nu(Jx)=j^{2}\tau(x)^{2}+4\nu(x)=-\tau(x)^{2}+4\nu(x)=-\Delta(x). \qquad\square
$$
A general exchange that is not multiplicative has no such action on the reduced polynomial unless it is required to be a similitude of the polynomial data; the proposition is specific to the central exchange, where it is a calculation with the minimal relation and not an extra hypothesis. In the biquaternion instance, $\tau(J\tilde Q)=i\,(2\,\mathrm{Sc}\,\tilde Q)$ and $N(J\tilde Q)=-N(\tilde Q)$, so $\Delta(J\tilde Q)=-\Delta(\tilde Q)$ on the sectors: $4|\vec q'|^{2}$ and $-4|\vec q|^{2}$ are exchanged.

**The exchange on the centre.** For a central exchange $J=L_{j}$ the centre $Z(A)$ is preserved, and $J$ acts on it as multiplication by $j$; in particular $Z(A)$ is a complex vector space with $j$ acting as a complex unit, and $\sigma$ acts on it with $j$ anti-fixed. If $z\in Z(A)\cap A^{+}$ then $jz\in Z(A)\cap A^{-}$, and the decomposition of $Z(A)$ is exchanged: $Z(A)=Z^{+}\oplus Z^{-}$ with $Z^{\pm}=Z(A)\cap A^{\pm}$. A general linear exchange need not preserve the centre.

*Proof.* If $z\in Z(A)$ then $jz$ commutes with every $a\in A$ because both $j$ and $z$ do, so $J(Z(A))\subseteq Z(A)$; since $J^{-1}=-L_j$, equality holds. Also $J(L_ja)=j za$ and $j$ is central, so $J$ acts on $Z(A)$ as multiplication by $j$; since $j^{2}=-1$, $Z(A)$ becomes a complex vector space. If $z\in Z^{+}$ then $\sigma(jz)=\sigma(z)\sigma(j)=z(-j)=-jz$, so $jz\in Z^{-}$, and the inverse map sends $Z^{-}$ to $Z^{+}$; the direct sum decomposition is the general sector decomposition restricted to $Z(A)$. A linear exchange that is not central need not preserve $Z(A)$, since it is not tied to multiplication in $A$. $\square$

## The Coordinate Dictionary

Let $\dim A^{+}=\dim A^{-}=m$, let $(e_{1},\ldots,e_{m})$ be a real basis of $A^{+}$, and let $J$ be an exchange with $J^{2}=-\mathrm{id}$. Then $(f_{1},\ldots,f_{m})$ with $f_{i}=Je_{i}$ is a real basis of $A^{-}$. Writing
$$
x=\sum_{i=1}^{m}x_{i}e_{i}\in A^{+},\qquad y=\sum_{i=1}^{m}y_{i}f_{i}\in A^{-},
$$
the exchange is $Jx=\sum x_{i}f_{i}$ and $Jy=-\sum y_{i}e_{i}$; in the pair of bases $(e,f)$ its matrix is $\begin{pmatrix}0&-I\\ I&0\end{pmatrix}$, and the dictionary between the coordinates of $x$ and of $Jx$ is the identity in these bases. In the algebra's given coordinates the dictionary is the matrix of $J$.

*Proof.* Since $J$ maps $A^{+}$ bijectively onto $A^{-}$, the vectors $f_i=Je_i$ form a basis of $A^{-}$. For $x=\sum x_i e_i$, $Jx=\sum x_i f_i$; for $y=\sum y_i f_i=\sum y_i Je_i$, $Jy=J^{2}(\sum y_i e_i)=-\sum y_i e_i$. Hence the columns of the matrix of $J$ in the ordered basis $(e,f)$ are $(0,I)$ for the $e_i$ and $(-I,0)$ for the $f_i$, giving $\begin{pmatrix}0&-I\\ I&0\end{pmatrix}$. $\square$

**The biquaternion dictionary.** In $\mathbb B$ with basis $(ie_t,\vec e_x,\vec e_y,\vec e_z)$ of $\mathbb B_\Phi$ and $(e_t,i\vec e_x,i\vec e_y,i\vec e_z)$ of $\mathbb B_\Psi$, the central exchange $J=L_{i e_t}$ sends
$$
J(ie_t)=i^{2}e_t=-e_t,\qquad J(\vec e_k)=i\vec e_k,
$$
so the coordinates $(q'_t,\vec q)$ of $\tilde Q\in\mathbb B_\Phi$ and $(q_t,\vec q')$ of $J\tilde Q\in\mathbb B_\Psi$ are related by
$$
(q_t,\vec q')=(-q'_t,\vec q),\qquad \text{equivalently}\qquad (q'_t,\vec q)=(-q_t,\vec q').
$$
The dictionary is the instance of the general coordinate swap; it is not an identity of the two biquaternion sectors in their own coordinates, and it is the change of basis between the material basis $(ie_t,\vec e_x,\vec e_y,\vec e_z)$ and its exchange image in the informational sector.

*Proof.* Since $j=i e_t$ is central, $J=L_j$ satisfies
$$
J(ie_t)=(i e_t)(i e_t)=-e_t,\qquad J(\vec e_k)=i\vec e_k.
$$
Thus for $\tilde Q=q'_t(ie_t)+\sum q_k\vec e_k\in\mathbb B_\Phi$,
$$
J\tilde Q=-q'_t e_t+i\sum q_k\vec e_k\in\mathbb B_\Psi,
$$
whose coordinates in the basis $(e_t,i\vec e_x,i\vec e_y,i\vec e_z)$ are $(-q'_t,q_x,q_y,q_z)$. $\square$

## Summary

An exchange is a real-linear isomorphism $J$ with $J(A^{+})=A^{-}$, $J(A^{-})=A^{+}$ and $J\sigma=-\sigma J$. An exchange exists exactly when $\dim A^{+}=\dim A^{-}$ and can then be chosen with $J^{2}=-\mathrm{id}$; the central exchange $J=L_{j}$ requires a central anti-fixed $j$ (and $J^{2}=-\mathrm{id}$ requires $j^{2}=-1$). A central exchange scales $N$ by $N(j)=\pm1$ when $N$ is multiplicative and $\sigma$-invariant, preserves a compatible $H$, maps the reduced polynomial $\eta^{2}-\tau\eta+\nu$ to $\eta^{2}-j\tau\eta-\nu$ and the discriminant $\Delta$ to $-\Delta$, and acts on the centre as multiplication by $j$. In the biquaternion instance $J(\tilde Q)=i\tilde Q$ exchanges $\mathbb B_\Psi$ and $\mathbb B_\Phi$ with the dictionary $(q'_t,\vec q)\leftrightarrow(q_t,\vec q')=(-q'_t,\vec q)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $J$ | an exchange: linear isomorphism with $J(A^{+})=A^{-}$, $J(A^{-})=A^{+}$, $J\sigma=-\sigma J$ |
| $j$ | central element with $j^{2}=-1$, $\sigma(j)=-j$ |
| $L_{j}$ | left multiplication by $j$ |
| $\varepsilon_{j}=N(j)$ | sign of $N$ under the central exchange |
| $\digamma_{\mathrm{map}}$ | a chosen real-linear isomorphism $A^{+}\to A^{-}$ |

## Further Reading

- [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The central construction in the material theory.
- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The two sectors and the product split.
- [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html). The decomposition when $\sigma$ is an isometry.
- [The Spectrum and the Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html). The reduced polynomial and its coefficients.
- [The Discriminant on the Two Sectors](the-discriminant-on-the-two-sectors.html). The exchange on the non-radial sets.
- [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html). The biquaternion instance.
