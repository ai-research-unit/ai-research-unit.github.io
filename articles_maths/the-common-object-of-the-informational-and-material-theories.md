# __The Common Object of the Informational and Material Theories__

## Introduction

Informational theory and material theory are two readings of one algebraic object: a unital associative algebra $A$ over a field of characteristic not two, equipped with an involution $\sigma$. The fixed space
$$
A^{+}=\{a\in A:\sigma(a)=a\}
$$
is the informational sector, and the anti-fixed space
$$
A^{-}=\{a\in A:\sigma(a)=-a\}
$$
is the material sector. The decomposition $A=A^{+}\oplus A^{-}$ is the common starting point. The two theories differ in how much structure they can put on their sectors: $A^{+}$ carries a positive cone, an order unit, a trace, states and entropy when $A$ is a finite-dimensional $\mathrm{C}^{*}$-algebra, while $A^{-}$ carries a Lie bracket, a product split and a borrowed spectrum, but no positive cone, no order unit and no non-zero idempotent.

This article states the common object: the algebra with involution, the two sectors, the trace, the quadratic norm and the inner product when present, the positive cone of the informational sector, the closure table of products, the central or scalar exchange, and the invariance identity of the trace and the norm under $*$-unitary similarity. It is the general companion of [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). The sector definitions are [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html) and [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html); the general material wing is [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html); the general exchange is [The Two Sectors of a General Algebra and the Exchange](the-two-sectors-of-a-general-algebra-and-the-exchange.html); and the finite-dimensional classification is [Classification of the Finite-Dimensional Cases](classification-of-the-finite-dimensional-cases.html). The biquaternion instance is [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html).

## The Algebraic Datum

Let $k$ be a field with $\operatorname{char}k\neq2$, let $A$ be a unital associative $k$-algebra, and let $\sigma:A\to A$ be an involution: a $k$-linear anti-automorphism with $\sigma^{2}=\mathrm{id}_A$. In a complex $*$-algebra the involution is conjugate-linear; in a real $*$-algebra it is real-linear. The decomposition is
$$
a=a^{+}+a^{-},\qquad
a^{+}=\tfrac12\bigl(a+\sigma(a)\bigr),\qquad
a^{-}=\tfrac12\bigl(a-\sigma(a)\bigr).
$$
The projections are linear, their sum is the identity, and $A^{+}\cap A^{-}=\{0\}$ because $a=-a$ implies $a=0$. The only hypothesis used is that $2$ is invertible. In characteristic two the projection formula is unavailable and the decomposition can fail.

When $A$ is a finite-dimensional complex $\mathrm{C}^{*}$-algebra, the finite-dimensional Wedderburn–Artin theorem gives
$$
A\cong\bigoplus_i M_{n_i}(\mathbb C),
$$
and in each block $\sigma$ is the conjugate transpose. The canonical trace is
$$
\tau:A\to\mathbb C,\qquad \tau(ab)=\tau(ba),\qquad \tau(a^{*}a)>0\ \ (a\neq0),
$$
the matrix trace in the block instances. The common object uses this trace on both sectors: on $A^{+}$ it pairs with the positive cone, and on $A^{-}$ it is the additive scalar function whose products and squares are read. The normalisation is part of the datum: in the biquaternion instance $A=\mathbb B\cong M_2(\mathbb C)$ the trace is $\tau(\tilde Q)=2\,\mathrm{Sc}(\tilde Q)$ and $\tau(e_t)=2$, not $1$.

## The Common Functions and Forms

The common object has two kinds of scalar data.

**The additive scalar.** The trace $\tau$ is linear and cyclic, $\tau(ab)=\tau(ba)$. On $A^{+}$ it is real-valued, and on $A^{-}$ it is purely imaginary in the complex case because $\sigma(a)=-a$ implies $\overline{\tau(a)}=\tau(\sigma(a))=-\tau(a)$. In the biquaternion instance this is the scalar coordinate $Q_t$: $Q_t=q_t$ on $\mathbb B_\Psi$ and $Q_t=iq'_t$ on $\mathbb B_\Phi$.

*Proof.* In each matrix block $\tau$ is the matrix trace, and cyclicity is $\operatorname{tr}(XY)=\operatorname{tr}(YX)$. For the conjugate-transpose involution, $\tau(a^{*})=\overline{\tau(a)}$. If $a\in A^{+}$ then $a^{*}=a$, so $\tau(a)=\tau(a^{*})=\overline{\tau(a)}$ and $\tau(a)\in\mathbb R$. If $a\in A^{-}$ then $a^{*}=-a$, so $\tau(a)=\tau(-a^{*})=-\overline{\tau(a)}$ and $\tau(a)\in i\mathbb R$. $\square$

**The multiplicative norm.** When $A$ is a degree-two algebra, in particular when $A$ is the biquaternion algebra or a matrix algebra $M_2(\mathbb C)$, there is a quadratic norm $N$ with
$$
N(ab)=N(a)N(b),\qquad N(\sigma(a))=\overline{N(a)}.
$$
On $A^{+}$ and $A^{-}$ the norm has opposite inertia in the biquaternion case: $N=q_t^2-|\vec q'|^2$ on $\mathbb B_\Psi$ and $N=-q'_t{}^2+|\vec q|^2$ on $\mathbb B_\Phi$. In a general finite-dimensional algebra the multiplicative norm is not automatic; the common object records it only when the algebra carries it, and treats the general quadratic form separately. The general degree-two polynomial is the characteristic quadratic $\eta^2-\tau(a)\eta+N(a)=0$ of [The Spectrum and the Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html).

*Proof.* In $M_2(\mathbb C)$ the norm is the determinant: $\det(ab)=\det(a)\det(b)$ and $\det(a^{*})=\det(\bar a^{\mathsf T})=\overline{\det(a)}$. In $\mathbb B$ the natural conjugation ${}^{\natural}$ is an anti-automorphism and $Q^{\natural}Q=N(Q)e_t$ is central; therefore
$$
(QR)^{\natural}(QR)=R^{\natural}(Q^{\natural}Q)R=N(Q)\,R^{\natural}R=N(Q)N(R)e_t,
$$
so $N(QR)=N(Q)N(R)$. Conjugating the coefficients gives $N(Q^{*})=\overline{N(Q)}$. The two inertia statements follow by reading $N$ in the coordinates of $\mathbb B_\Psi$ and $\mathbb B_\Phi$: $N=q_t^{2}-|\vec q'|^{2}$ on $\mathbb B_\Psi$ and $N=-(q'_t)^{2}+|\vec q|^{2}$ on $\mathbb B_\Phi$. $\square$

**The inner product.** If $A$ is a real or complex $*$-algebra with a positive-definite inner product $H$ satisfying
$$
H(ab,c)=H(b,\sigma(a)c),\qquad H(a,b)=H(b,a)
$$
(or the corresponding Hermitian convention in the complex case), then $H$ is compatible with the involution. In the canonical case $H(a,b)=\tau(a^{*}b)$ it is also preserved by every unitary similarity $a\mapsto u a\sigma(u)$ with $u\sigma(u)=1$; for a general compatible $H$ this preservation is an additional condition. For example, on $M_2(\mathbb C)$ the form $H_D(a,b)=\operatorname{tr}(D a^{*}b)$ with $D$ positive and non-scalar satisfies the compatibility identity but is not preserved by all unitary similarities. A general congruence $C_g(a)=g a\sigma(g)$ preserves $N$ (when $N$ is multiplicative) rather than $H$. The positive definite form $H$ and the indefinite quadratic form $N$ are distinct; in the biquaternion instance $H(\tilde Q)=\mathrm{Sc}(\tilde Q^{*}\tilde Q)$ and $N(\tilde Q)=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)$ have the same formula read on different conjugations. On the material slice $N$ has inertia $(3,1)$ and on the informational slice $(1,3)$, while $H$ is positive definite on both.

*Proof.* The identity $H(ab,c)=H(b,\sigma(a)c)$ is the compatibility with the involution. For the canonical trace form, using $u^{*}u=1$ (which follows from $uu^{*}=1$ in finite dimension) and cyclicity,
$$
H(ua u^{*},ub u^{*})=\tau(u a^{*}u^{*}u b u^{*})=\tau(u a^{*}b u^{*})=\tau(a^{*}b)=H(a,b).
$$
The non-scalar counterexample follows by taking $D=\operatorname{diag}(2,1)$ and $u$ the real unitary involution with matrix $\tfrac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$: $H_D(Ad_uE_{11},Ad_uE_{12})=\tfrac12\ne0=H_D(E_{11},E_{12})$. For a general congruence, $C_g$ multiplies an inner product by $|N(g)|^{2}$ and not by a fixed datum of $H$; the biquaternion formulas for $N$ and $H$ are read in the two sectors by substituting the coordinates above. $\square$

**The invariance identity.** Let $U\in A$ satisfy $U U^{*}=1$. In finite dimension $U^{*}U=1$ as well, and
$$
\tau(U a U^{*})=\tau(a),\qquad N(U a U^{*})=N(a)
$$
for every $a\in A$. The first is cyclicity of the trace; the second is multiplicativity of $N$ and $N(U^{*})=\overline{N(U)}$. The map $\mathrm{Ad}_{U}(a)=U a U^{*}$ is a $*$-automorphism and preserves both functions. On the two sectors this gives four invariant readings: the scalar and the norm on $A^{+}$, and the scalar and the norm on $A^{-}$. In the biquaternion instance these are the four readings of [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html).

*Proof.* In finite dimension $U U^{*}=1$ implies $U^{*}U=1$. Then $\tau(UaU^{*})=\tau(aU^{*}U)=\tau(a)$ by cyclicity. For the norm, $N(1)=1$ and multiplicativity give $N(U)N(U^{*})=N(1)=1$; since $N(U^{*})=\overline{N(U)}$, this is $|N(U)|^{2}=1$, and $N(UaU^{*})=N(U)N(a)N(U^{*})=N(a)$. The map $\mathrm{Ad}_{U}$ is an algebra automorphism because the two middle factors $U^{*}U$ cancel, and it commutes with the involution because $(UaU^{*})^{*}=U a^{*}U^{*}$; it therefore preserves $A^{+}$ and $A^{-}$ separately, and restricting the two identities gives the four readings. $\square$

## What the Informational Sector Has

On $A^{+}$ the common object carries strictly more structure than on $A^{-}$:

1. **A positive cone.** $C_+=\{\sum_j a_j^{*}a_j:a_j\in A\}$ is a closed convex pointed cone in $A^{+}$; in each matrix block it is the positive semidefinite cone. The order is $a\ge0$ iff $a\in C_+$.
2. **An order unit.** The identity $1=1^{*}1$ lies in $C_+$ and is an order unit: for every $h\in A^{+}$ there is $\lambda>0$ with $-\lambda1\le h\le\lambda1$.
3. **A Jordan structure.** The symmetrised product $x\bullet y=\tfrac12(xy+yx)$ preserves $A^{+}$, and $A^{+}$ is a Euclidean Jordan algebra in finite dimension, a JB-algebra in the $\mathrm{C}^{*}$ case. The finite spectral theorem gives orthogonal projections $e_k\in A^{+}$ with $x=\sum_k\lambda_k e_k$ and real $\lambda_k$.
4. **States and entropy.** A state is a positive linear functional $\omega$ on $A^{+}$ with $\omega(1)=1$; with the trace $\tau$ the state is represented by a density element $\rho\ge0$ with $\omega_\rho(a)=\tau(\rho a)$. The von Neumann entropy $S(\rho)=-\tau(\rho\log\rho)$ and the relative entropy are defined on this cone. These are the subject of [Informational Theory: General and Finite-Dimensional](informational-theory-general-and-finite-dimensional.html).

*Proof of (1)-(4).* For (1), each $a^{*}a$ is fixed by $\sigma$ and is positive semidefinite in every matrix block; conversely every positive semidefinite matrix has a square root, so $C_+$ is the product of the blockwise PSD cones. The PSD cone is convex and closed, and if $X$ and $-X$ are both PSD then the eigenvalues of $X$ are both non-negative and non-positive, hence $X=0$; this proves convexity, closedness and pointedness. For (2), $1=1^{*}1\in C_+$; the spectral theorem below writes $h=\sum_k\lambda_ke_k$ with $e_k\ge0$, and for $\lambda=\max_k|\lambda_k|$ one has $\lambda1\pm h=\sum_k(\lambda\pm\lambda_k)e_k\in C_+$, hence $-\lambda1\le h\le\lambda1$. For (3), $\sigma(xy+yx)=\sigma(y)\sigma(x)+\sigma(x)\sigma(y)=yx+xy$, so the symmetrised product preserves $A^{+}$; commutativity is immediate, the Jordan identity is the expansion of associativity in $A$, and the trace form $\tau(xy)$ is positive definite because $\tau(x^{2})>0$ for $x\ne0$ in $A^{+}$. In each matrix block the spectral theorem is diagonalisation of a Hermitian matrix by a unitary; the rank-one spectral projections lie in $A^{+}$ and have real eigenvalues. For (4), a positive normalized linear functional on $A^{+}$ extends to a positive complex-linear functional on $A$, and the Riesz representation theorem for the inner product $\tau(a^{*}b)$ gives a unique $\rho\in A$ with $\omega(a)=\tau(\rho a)$; positivity forces $\rho\ge0$, and $\omega(1)=1$ gives $\tau(\rho)=1$. The spectral theorem makes $\log\rho$ defined on the positive spectrum, hence $S(\rho)$ and the relative entropy are defined. $\square$

None of these objects exists on $A^{-}$ in the same sense. The material sector has no positive cone (if $x\in A^{-}$ and $x\ge0$, then $x=0$), no order unit, no non-zero idempotent and no spectral decomposition with projections in $A^{-}$.

*Proof.* Since $C_+\subseteq A^{+}$ and $A^{+}\cap A^{-}=\{0\}$, an $x\in A^{-}$ with $x\ge0$ satisfies $x\in C_+\subseteq A^{+}$, hence $x=0$. The only nonnegative element of $A^{-}$ is therefore $0$, so no element of $A^{-}$ is an order unit. If $e\in A^{-}$ is an idempotent, then $\sigma(e^{2})=\sigma(e)^{2}=e^{2}=e$, so $e\in A^{+}$ while $e\in A^{-}$, hence $e=0$. A spectral projection in $A^{-}$ would be an idempotent in $A^{-}$, hence $0$, so no nonzero element of $A^{-}$ has a spectral decomposition with projections in $A^{-}$. $\square$

## What the Material Sector Has

On $A^{-}$ the common object retains:

1. **A Lie algebra.** With the commutator, $A^{-}$ is a real Lie algebra in every dimension, and the closure table is
$$
[A^{-},A^{-}]\subseteq A^{-},\qquad
[A^{+},A^{+}]\subseteq A^{-},\qquad
[A^{+},A^{-}]\subseteq A^{+}.
$$
2. **A product split.** With the symmetrised product,
$$
A^{-}\bullet A^{-}\subseteq A^{+},\qquad
A^{+}\bullet A^{+}\subseteq A^{+},\qquad
A^{+}\bullet A^{-}\subseteq A^{-}.
$$
The plain product itself closes in neither sector unless one factor is central.
3. **A borrowed spectrum.** For $x\in A^{-}$ the element $h=-ix$ is Hermitian in the complex case, so $\operatorname{spec}(x)\subseteq i\mathbb R$; the spectral projections of $h$ lie in $A^{+}$, not in $A^{-}$. The spectrum is borrowed from the informational sector.
4. **An exchange.** In a complex algebra multiplication by the scalar $i$ maps $A^{+}$ onto $A^{-}$ and $A^{-}$ onto $A^{+}$ as real vector spaces. In a real algebra this exchange requires complexification or a central element $j$ with $j^2=-1$ and $\sigma(j)=-j$, as in [The Two Sectors of a General Algebra and the Exchange](the-two-sectors-of-a-general-algebra-and-the-exchange.html).
5. **A congruence action.** For invertible $g\in A$, the map $x\mapsto g x \sigma(g)$ (or $gxg^{*}$ in the $*$-notation) maps $A^{-}$ into itself; it preserves $N$ up to the multiplier $|N(g)|^{2}$ when $N$ is multiplicative (this is $N(g)^{2}$ when $N$ is real-valued), while the unitary subgroup $U_\sigma$ preserves $H$ in the canonical trace form or when invariance of $H$ is assumed; compatibility of $H$ alone does not force it.

*Proof of (1)-(5).* Let $\sigma(x)=\epsilon x$ and $\sigma(y)=\eta y$ with $\epsilon,\eta\in\{\pm1\}$. Since $\sigma$ is an anti-automorphism, $\sigma(xy)=\eta\epsilon yx=\epsilon\eta yx$. Hence
$$
\sigma([x,y])=\epsilon\eta(yx-xy)=-\epsilon\eta[x,y],\qquad
\sigma(x\bullet y)=\epsilon\eta(x\bullet y).
$$
Reading the two signs gives the six closures in (1) and (2); the bracket is antisymmetric and the Jacobi identity for $[x,y]=xy-yx$ is the associative expansion, so $A^{-}$ is a real Lie algebra. If $x\in A^{\epsilon}$ is central and $y\in A^{\eta}$, then $\sigma(xy)=\eta y\epsilon x=\epsilon\eta xy$, so the product lies in the single sector $A^{\epsilon\eta}$; without centrality it can have both components, as $i(i+j)=-1+k$ in $\mathbb H$ shows, with $-1\in A^{+}$ and $k\in A^{-}$. For (3), if $x\in A^{-}$ then $h=-ix$ satisfies $h^{*}=\overline{-i}\,x^{*}=i(-x)=-ix=h$, so $h$ is Hermitian; its spectrum is real, hence $\operatorname{spec}(x)=i\operatorname{spec}(h)\subseteq i\mathbb R$. The spectral projections of $h$ lie in $A^{+}$, and no nonzero projection lies in $A^{-}$. For (4), in a complex algebra $i^{-1}=-i$ and $\sigma(ix)=\overline{i}\sigma(x)=-i\sigma(x)$, so $iA^{+}=A^{-}$ and $iA^{-}=A^{+}$; in a real algebra a central $j$ with $j^{2}=-1$ and $\sigma(j)=-j$ gives $jA^{+}\subseteq A^{-}$ by the same computation and $j^{-1}=-j$ gives equality. For (5), $\sigma(gx\sigma(g))=g(-x)\sigma(g)=-gx\sigma(g)$, so $A^{-}$ is preserved; and $N(gx\sigma(g))=N(g)N(x)N(\sigma(g))=N(g)\overline{N(g)}N(x)=|N(g)|^{2}N(x)$. For $u\sigma(u)=1$ the canonical form satisfies $H(ux\sigma(u),uy\sigma(u))=\tau(u x^{*}y\sigma(u))=\tau(x^{*}y)=H(x,y)$ by cyclicity. $\square$

The material sector therefore has an algebraic skeleton and a Lie structure, but not the analytic and probabilistic structure of the informational sector. That asymmetry is the content of the remark that material theory is much weaker than informational theory: the difference is not a defect of the presentation but a consequence of the absence of positivity and idempotents in the anti-fixed space.

## The Common Object as a Table

| datum | on $A$ | on $A^{+}$ (informational) | on $A^{-}$ (material) |
| --- | --- | --- | --- |
| involution | $\sigma$ | $\sigma=+1$ | $\sigma=-1$ |
| scalar | trace $\tau$ | real scalar | purely imaginary scalar (complex case) |
| norm | $N(ab)=N(a)N(b)$ if degree two | $N$ with one inertia | $N$ with the opposite inertia |
| inner product | $H$ if compatible | positive definite | positive definite restriction |
| product | associative | Jordan product $\bullet$ | Lie bracket $[\cdot,\cdot]$ |
| positivity | — | cone $C_+$, order unit $1$ | no positive cone, no order unit |
| idempotents | — | projections $e_k$ | no non-zero idempotent |
| spectrum | $\operatorname{spec}(a)$ | real in the complex case | purely imaginary in the complex case |
| exchange | — | $iA^{+}=A^{-}$ in the complex case | $iA^{-}=A^{+}$ in the complex case |

## The Biquaternion Instance

For $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$, the involution is the Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$, and the sectors are
$$
\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)=\{q_t e_t+i\vec q'\},\qquad
\mathbb B_\Phi=\{iq'_t e_t+\vec q\}.
$$
The trace is $\tau=2\,\mathrm{Sc}$, so $\tau(e_t)=2$. The norm is $N(\tilde Q)=Q_t^2+Q_x^2+Q_y^2+Q_z^2$. The forms are $H=q_t^2+|\vec q'|^2$ on $\mathbb B_\Psi$, $H=q'_t{}^2+|\vec q|^2$ on $\mathbb B_\Phi$, and $N$ has inertia $(1,3)$ on $\mathbb B_\Psi$ and $(3,1)$ on $\mathbb B_\Phi$. The positive cone of $\mathbb B_\Psi$ is the positive semidefinite cone of $\mathrm{Herm}_2(\mathbb C)$, and the state space is the Bloch ball. On $\mathbb B_\Phi$ there is no positive cone, no non-zero idempotent and no nonzero square-zero element; the non-zero lightlike material elements are the scaled idempotents $2iq'_t\,\tilde\Pi_{\mathrm{id},--}(\vec n)$ with $\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n)$. The common object of the biquaternion algebra is worked out in [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html).

*Proof.* Under $\mathbb B\cong M_2(\mathbb C)$ the matrix trace of the image of $Q$ is $2\,\mathrm{Sc}(Q)$, so $\tau=2\,\mathrm{Sc}$ and $\tau(e_t)=2$. For $Q=q_te_t+i\vec q'\in\mathbb B_\Psi$ the coordinates $(Q_t,Q_x,Q_y,Q_z)=(q_t,i q'_x,i q'_y,i q'_z)$ give $N=q_t^{2}-|\vec q'|^{2}$ and $H=q_t^{2}+|\vec q'|^{2}$, so $N$ has inertia $(1,3)$; for $Q=iq'_te_t+\vec q\in\mathbb B_\Phi$ the coordinates are $(iq'_t,q_x,q_y,q_z)$, giving $N=-(q'_t)^{2}+|\vec q|^{2}$ and $H=(q'_t)^{2}+|\vec q|^{2}$, so $N$ has inertia $(3,1)$. Finally, in $\mathbb B_\Phi$,
$$
(iq'_te_t+\vec q)^{2}=-(q'_t{}^2+|\vec q|^{2})e_t+2iq'_t\vec q,
$$
whose vanishing forces $q'_t=0$ and $|\vec q|=0$; hence there is no nonzero square-zero element. The absence of a positive cone and of nonzero idempotents is the general statement proved above. $\square$

## Limits

The common object is an algebraic datum. It does not assume a norm, a topology, a state, a probability or a physical interpretation unless those are explicitly named; the positivity and the spectral theorem are used only in the finite-dimensional $\mathrm{C}^{*}$-algebra case. The word "material" is a sector name; it does not denote matter or momentum, and the word "informational" does not denote a physical communication system. The trace and the norm are functions on the algebra, not observables of a physical model. The exchange by $i$ is scalar multiplication in a complex algebra; in a real algebra its availability is a separate hypothesis.

## Summary

The common object of the two theories is a unital associative algebra $A$ with an involution $\sigma$, the decomposition $A=A^{+}\oplus A^{-}$, the trace $\tau$, the multiplicative norm $N$ when present, the compatible inner product $H$ when present, and the invariance of $\tau$ and $N$ under $*$-unitary similarity. The informational sector $A^{+}$ carries the positive cone, the order unit, the Jordan product, the spectral projections, the states and the entropy; the material sector $A^{-}$ carries the commutator Lie algebra, the product split, the borrowed spectrum and the exchange, but no positive cone, no order unit and no non-zero idempotent. In the complex case scalar multiplication by $i$ exchanges the sectors; in a real algebra a central element $j$ with $j^2=-1$ and $\sigma(j)=-j$ may supply the exchange. The biquaternion algebra $\mathbb B\cong M_2(\mathbb C)$ is the minimal complex instance and carries both sectors with the trace $2\,\mathrm{Sc}$ and the norm $N$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A$ | unital associative algebra with involution |
| $\sigma$ | involution of $A$ |
| $A^{+}$ | informational sector, the fixed space of $\sigma$ |
| $A^{-}$ | material sector, the anti-fixed space of $\sigma$ |
| $\tau$ | cyclic trace |
| $N$ | quadratic norm when the algebra is degree two |
| $H$ | compatible positive-definite inner product |
| $C_+$ | positive cone of $A^{+}$ |
| $x\bullet y$ | symmetrised product $\tfrac12(xy+yx)$ |

## Further Reading

- [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). The common algebraic setting.
- [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The sector $A^{+}$ and its cone.
- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The sector $A^{-}$ and the product split.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general material wing.
- [The Two Sectors of a General Algebra and the Exchange](the-two-sectors-of-a-general-algebra-and-the-exchange.html). The exchange between the sectors.
- [Classification of the Finite-Dimensional Cases](classification-of-the-finite-dimensional-cases.html). The finite-dimensional classification.
- [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html). The biquaternion instance.
- [The Spectrum and the Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html). The characteristic quadratic and the shared functions.
