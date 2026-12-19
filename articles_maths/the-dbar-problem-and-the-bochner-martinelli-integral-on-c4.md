# __The $\bar\partial$-Problem and the Bochner–Martinelli Integral on $\mathbb{C}^4$__

## Introduction

The inhomogeneous Cauchy–Riemann equation on $\mathbb{C}^4$ is
$$
\bar\partial u=f,
$$
where $f$ is a $\bar\partial$-closed $(p,q)$-form and $u$ is a $(p,q-1)$-form. The equation is solvable on every polydisc and on the whole space $\mathbb{C}^4$. On a domain with smooth boundary the solution is given by the **Bochner–Martinelli kernel**, a $(4,3)$-form whose denominator is the eighth power of the distance and which integrates over the full seven-dimensional boundary.

This article treats the $(p,q)$-forms and the Dolbeault complex, the $\bar\partial$-Poincaré lemma on the polydisc, the Bochner–Martinelli kernel and its formula, the jump formula, the compactly supported $\bar\partial$-solution, the Hartogs extension theorem, and the vanishing of the Dolbeault cohomology of $\mathbb{C}^4$. The analysis of holomorphic functions is *Analysis on $\mathbb{C}^4$*; the model domains are *The Ball and the Bicylinder in $\mathbb{C}^4$*; the general theory is *Several Complex Variables*; the forms are from *Differential Forms and Stokes' Theorem*. The dimension-two analogue is *The $\bar\partial$-Problem and the Bochner–Martinelli Integral on $\mathbb{C}^2$*.

**The $\bar\partial$-problem on $\mathbb{C}^4$ is always solvable, and the solution is not unique: the ambiguity is an arbitrary holomorphic form.** The Bochner–Martinelli kernel makes the solution effective and exhibits the jump that measures the failure of boundary values to be holomorphic.

## The $(p,q)$-Forms and the Dolbeault Complex

**The operators $\partial$ and $\bar\partial$ decompose the exterior derivative; $\bar\partial^2=0$, and the $\bar\partial$-cohomology of a polydisc vanishes in positive anti-holomorphic degree.**

**Definition.** A **$(p,q)$-form** on an open set $U\subset\mathbb{C}^4$ is locally
$$
\alpha=\sum_{\lvert I\rvert=p,\lvert J\rvert=q}\alpha_{IJ}(Q)\,dQ_I\wedge d\bar Q_J,
\qquad dQ_I=dQ_{\mu_1}\wedge\cdots\wedge dQ_{\mu_p},
$$
with $d\bar Q_J=d\bar Q_{\nu_1}\wedge\cdots\wedge d\bar Q_{\nu_q}$ and $I,J$ increasing multi-indices in $\{t,x,y,z\}$. There are $\binom{4}{p}\binom{4}{q}$ independent monomials, and $\Omega^{p,q}=0$ when $p>4$ or $q>4$.

**Definition.** The **Dolbeault operators** are
$$
\partial\alpha=\sum_\mu dQ_\mu\wedge\frac{\partial\alpha}{\partial Q_\mu},\qquad
\bar\partial\alpha=\sum_\mu d\bar Q_\mu\wedge\frac{\partial\alpha}{\partial\bar Q_\mu},
$$
extended by linearity and by the Leibniz rule with sign $(-1)^{p+q}$ on a form of type $(p,q)$.

**Proposition (the identities).** $\partial^2=0$, $\bar\partial^2=0$ and $\partial\bar\partial+\bar\partial\partial=0$; hence $d=\partial+\bar\partial$, and the forms with $\bar\partial$ form the **Dolbeault complex** for each fixed $p$:
$$
\Omega^{p,0}\xrightarrow{\bar\partial}\Omega^{p,1}\xrightarrow{\bar\partial}\Omega^{p,2}\xrightarrow{\bar\partial}\Omega^{p,3}\xrightarrow{\bar\partial}\Omega^{p,4}\xrightarrow{\bar\partial}0.
$$

*Proof.* The exterior derivative satisfies $d^2=0$; the decomposition by type and $d=\partial+\bar\partial$ split the identity into the three stated equations because the components have different bidegrees.

**Definition.** The **Dolbeault cohomology** is
$$
H^{p,q}(U)=\frac{\ker\bigl(\bar\partial:\Omega^{p,q}(U)\to\Omega^{p,q+1}(U)\bigr)}
{\operatorname{im}\bigl(\bar\partial:\Omega^{p,q-1}(U)\to\Omega^{p,q}(U)\bigr)}.
$$

**Proposition (the holomorphic forms).** The kernel of $\bar\partial$ on $\Omega^{p,0}$ consists of the forms $\sum_{\lvert I\rvert=p}f_I\,dQ_I$ with all coefficients holomorphic.

*Proof.* For a function $f$, $\bar\partial f=0$ is the four Cauchy–Riemann equations; for a $p$-form, $\bar\partial$ acts coefficientwise and the exterior factors are $\bar\partial$-closed.

## The $\bar\partial$-Poincaré Lemma

**On a polydisc every $\bar\partial$-closed $(p,q)$-form with $q\ge1$ is $\bar\partial$-exact; the proof integrates one variable at a time.**

**Theorem (the $\bar\partial$-Poincaré lemma).** Let $P=P(a;r)\subset\mathbb{C}^4$ be a polydisc. For every $p$ and every $q\ge1$, $H^{p,q}(P)=0$. That is, if $\bar\partial\alpha=0$ on $P$ with $\alpha\in\Omega^{p,q}(P)$ and $q\ge1$, there is $\beta\in\Omega^{p,q-1}(P)$ with $\bar\partial\beta=\alpha$.

*Proof.* Write $\alpha=\sum_J\alpha_J\wedge d\bar Q_J$, with $\alpha_J$ holomorphic in the variables not in $J$. Solve the one-variable equation $\bar\partial_{\bar Q_\mu}u=g$ in the disc of the $\mu$-th coordinate using the Cauchy–Green integral
$$
u(Q_\mu)=\frac{1}{2\pi i}\int_{|\zeta_\mu-a_\mu|\le r_\mu}\frac{g(\zeta_\mu)}{\zeta_\mu-Q_\mu}\,d\zeta_\mu\wedge d\bar\zeta_\mu,
$$
which preserves the dependence on the other variables, and induct on the number of anti-holomorphic directions present. The condition $\bar\partial\alpha=0$ is precisely the compatibility needed at each step; after four steps the primitive $\beta$ is obtained.

**Corollary (the global space).** $H^{p,q}(\mathbb{C}^4)=0$ for $q\ge1$.

*Proof.* Every point is contained in a polydisc, and the local primitives glue because the differences are holomorphic and the Dolbeault cohomology vanishes on any polydisc cover; equivalently, $\mathbb{C}^4$ is a Stein manifold and the Cartan theorem B gives the vanishing. The elementary proof on a polydisc and an exhaustion by polydiscs gives the global statement by the Mittag-Leffler argument of *Several Complex Variables*.

**Remark (the obstruction).** On a general domain the vanishing can fail: the Dolbeault cohomology $H^{0,1}$ is the obstruction to solving $\bar\partial u=f$; a domain with a hole in the appropriate sense can have non-zero $H^{0,1}$. **The ball and the polydisc are Stein, so the vanishing holds on them too; pseudoconvexity is the general criterion.**

## The Bochner–Martinelli Kernel

**The Bochner–Martinelli kernel in $\mathbb{C}^4$ is a $(4,3)$-form in the boundary variable, of real degree $7$; its denominator is $\lVert\zeta-Q\rVert^8$, and it is not holomorphic in $\zeta$.**

**Definition.** For $Q,\zeta\in\mathbb{C}^4$ with $\zeta\neq Q$, the **Bochner–Martinelli kernel** is
$$
K_{BM}(Q,\zeta)=\frac{6}{(2\pi i)^4}\,
\frac{\sum_{j=1}^{4}(-1)^{j-1}(\bar\zeta_j-\bar Q_j)\,
d\bar\zeta_1\wedge\cdots\wedge\widehat{d\bar\zeta_j}\wedge\cdots\wedge d\bar\zeta_4}
{\lVert\zeta-Q\rVert^{8}}
\wedge d\zeta_t\wedge d\zeta_x\wedge d\zeta_y\wedge d\zeta_z,
$$
where the coordinates are ordered $t,x,y,z$ and the hat omits the factor.

**Proposition (the bidegree and the singularity).** The kernel is a form of type $(4,3)$ in $\zeta$, of real degree $7$. Near the diagonal its numerator vanishes to first order and its denominator is of order $\lVert\zeta-Q\rVert^8$, so the kernel is of order $\lVert\zeta-Q\rVert^{-7}$; the angular factor has zero mean and the boundary integral is defined as a Cauchy principal value.

*Proof.* The numerator has three $d\bar\zeta$ factors and the outside wedge has four $d\zeta$ factors, so the type is $(4,3)$ and the real degree is $7$. The numerator is a linear combination of the four differences $\bar\zeta_j-\bar Q_j$ with coefficients $d\bar\zeta$ of degree three; the quotient of a degree-one numerator by the eighth power of the distance is of order $\lVert\zeta-Q\rVert^{-7}$.

**Theorem (the one-variable reduction).** For $n=1$ the same formula reduces to the Cauchy kernel
$$
K_{BM}(z,\zeta)=\frac{1}{2\pi i}\,\frac{d\zeta}{\zeta-z}.
$$

*Proof.* In one variable the sum has the single term $(\bar\zeta-\bar z)$ and no $d\bar\zeta$; the denominator is $|\zeta-z|^2=(\zeta-z)(\bar\zeta-\bar z)$, so the quotient is $d\zeta/(\zeta-z)$ times $1/(2\pi i)$. The general formula has the factor $(n-1)!$, which is $0!=1$ for $n=1$, and $3!=6$ for $n=4$.

**Remark (why the kernel is not holomorphic).** The numerator contains the differences $\bar\zeta_j-\bar Q_j$, so the kernel is not holomorphic in $\zeta$. **It cannot be replaced by a kernel holomorphic in $\zeta$ alone**: the boundary of a domain in $\mathbb{C}^4$ has real dimension seven, while a holomorphic $4$-form integrates over a real four-dimensional set, so the one-variable contour integral has no direct analogue over the whole boundary. The Bochner–Martinelli kernel is the replacement, and its non-holomorphicity is what allows it to reproduce a function from data on a seven-dimensional boundary.

## The Bochner–Martinelli Formula

**For a $C^1$ function on a bounded domain with smooth boundary, the boundary integral against the Bochner–Martinelli kernel reproduces the function inside up to the integral of $\bar\partial f$ over the domain.**

**Theorem (the Bochner–Martinelli formula).** Let $D\subset\mathbb{C}^4$ be a bounded domain with $C^1$ boundary, oriented as the boundary of $D$, and let $f\in C^1(\overline D)$. Then for $Q\in D$,
$$
f(Q)=\int_{\partial D}f(\zeta)\,K_{BM}(Q,\zeta)-\int_D\bar\partial f(\zeta)\wedge K_{BM}(Q,\zeta),
$$
and for $Q\notin\overline D$,
$$
0=\int_{\partial D}f(\zeta)\,K_{BM}(Q,\zeta)-\int_D\bar\partial f(\zeta)\wedge K_{BM}(Q,\zeta).
$$

*Proof.* Apply Stokes' theorem to the form $fK_{BM}$ on $D$ with a small ball around $Q$ removed. The kernel is closed in $\zeta$ off the diagonal, and the term $\partial f\wedge K_{BM}$ vanishes by type, so $d(fK_{BM})=\bar\partial f\wedge K_{BM}$ there; the boundary of the small ball contributes $f(Q)$ in the limit by the one-variable reduction and the Bochner–Martinelli computation. The details are in *Several Complex Variables*.

**Corollary (the Cauchy–Fantappiè formula).** If $f$ is holomorphic on a neighbourhood of $\overline D$, then for $Q\in D$,
$$
f(Q)=\int_{\partial D}f(\zeta)\,K_{BM}(Q,\zeta).
$$

*Proof.* The domain term vanishes because $\bar\partial f=0$ on $D$.

**Remark (the polydisc against the ball).** For the polydisc the iterated Cauchy formula of *Analysis on $\mathbb{C}^4$* integrates over the four-dimensional distinguished boundary $\mathbb{T}^4$, while the Bochner–Martinelli formula integrates over the full seven-dimensional boundary $\partial\Delta^4$. **Both reproduce a holomorphic function, with integrals over sets of different dimensions.** For the ball there is no distinguished boundary of product form, and the Bochner–Martinelli formula is the only one of the two that applies.

## The Jump Formula

**The boundary integral defines a function on both sides of the boundary, and the two boundary values differ by $f$.**

**Definition.** For $f\in C^1(\overline D)$ and $Q\notin\partial D$, the **Bochner–Martinelli integral** is
$$
Sf(Q)=\int_{\partial D}f(\zeta)\,K_{BM}(Q,\zeta).
$$
For $Q_0\in\partial D$, the **principal value** $\mathrm{PV}\,Sf(Q_0)$ is the average of the limits from the two sides.

**Theorem (the jump formula).** Let $Q_0\in\partial D$ be a smooth boundary point. Then the limits of $Sf(Q)$ as $Q$ tends to $Q_0$ from inside and from outside exist and satisfy
$$
\lim_{Q\to Q_0,\ Q\in D}Sf(Q)-\lim_{Q\to Q_0,\ Q\notin\overline D}Sf(Q)=f(Q_0),
$$
and
$$
\mathrm{PV}\,Sf(Q_0)=\frac{1}{2}\Bigl(\lim_{Q\in D}Sf(Q)+\lim_{Q\notin\overline D}Sf(Q)\Bigr).
$$

*Proof.* The Bochner–Martinelli formula gives, for $Q\in D$,
$$
Sf(Q)=f(Q)+\int_D\bar\partial f\wedge K_{BM}(Q,\zeta),
$$
and for $Q\notin\overline D$,
$$
Sf(Q)=\int_D\bar\partial f\wedge K_{BM}(Q,\zeta).
$$
The domain integral is continuous across the boundary because its kernel is integrable and the singularity lies on the boundary of the domain of integration; hence the two boundary values differ by $f(Q_0)$. The principal value is the average of the two.

## The Compactly Supported $\bar\partial$-Solution and Hartogs Extension

**The Bochner–Martinelli formula solves the $\bar\partial$-equation for compactly supported data, and the solution gives the Hartogs extension theorem in $\mathbb{C}^4$.**

**Theorem (the compactly supported solution).** Let $f\in\Omega^{p,q}(\mathbb{C}^4)$ be smooth with compact support and $\bar\partial f=0$, with $1\le q\le3$. Then there is $u\in\Omega^{p,q-1}(\mathbb{C}^4)$ with compact support and $\bar\partial u=f$.

*Proof.* The compactly supported Dolbeault cohomology of $\mathbb{C}^4$ vanishes in bidegree $(p,q)$ for $1\le q\le3$, by Serre duality from the vanishing of $H^{4-p,4-q}(\mathbb{C}^4)$ (with $4-q\ge1$) and the Dolbeault theorem; the solution is constructed explicitly with the Bochner–Martinelli kernel and a cut-off. The lemma is proved in *Several Complex Variables*.

**Theorem (Hartogs extension in $\mathbb{C}^4$).** Let $D\subset\mathbb{C}^4$ be a domain and $K\subset D$ compact with $D\setminus K$ connected. Every holomorphic function on $D\setminus K$ extends to a holomorphic function on $D$.

*Proof.* Let $f$ be holomorphic on $D\setminus K$. Choose a smooth cutoff $\chi$ that equals $0$ on a neighbourhood of $K$ and $1$ near $\partial D$, and consider $\tilde f=\chi f$ extended by $0$ on $K$, a smooth function on $D$ (with values in $\mathbb{C}$). The $(0,1)$-form $g=\bar\partial\tilde f$ is smooth, compactly supported in $D$ and $\bar\partial$-closed. The compactly supported solution gives $u$ with $\bar\partial u=g$, and $F=\tilde f-u$ is holomorphic on $D$ and agrees with $f$ near the boundary $\partial D$; by the identity theorem on the connected set $D\setminus K$ (or on its relevant component), $F$ agrees with $f$ on $D\setminus K$ and gives the extension.

**Remark (the several-variable phenomenon).** In one variable an isolated point has a non-empty complement with a holomorphic function $1/z$ that does not extend; in $\mathbb{C}^4$ the Hartogs theorem says that the complement of a compact set has no such holomorphic obstruction when it is connected. **The difference is the vanishing of $H^{0,1}$ for the domains in several variables and the failure of the corresponding local vanishing in the punctured disc.**

## Summary

- The forms of type $(p,q)$ on $\mathbb{C}^4$ have $\binom{4}{p}\binom{4}{q}$ components; $\partial,\bar\partial$ split $d$, and $\bar\partial^2=0$.
- On a polydisc $H^{p,q}=0$ for $q\ge1$ ($\bar\partial$-Poincaré lemma); globally $H^{p,q}(\mathbb{C}^4)=0$ for $q\ge1$.
- The Bochner–Martinelli kernel in $\mathbb{C}^4$ is a $(4,3)$-form with constant $6/(2\pi i)^4$, denominator $\lVert\zeta-Q\rVert^8$ and singular order $\lVert\zeta-Q\rVert^{-7}$; it reduces to the Cauchy kernel in one variable.
- The Bochner–Martinelli formula reproduces a $C^1$ function inside $D$ up to the integral of $\bar\partial f$; for holomorphic functions it is the Cauchy–Fantappiè formula.
- The jump formula gives the difference of the two boundary values of $Sf$ as $f$; the compactly supported $\bar\partial$-lemma gives the Hartogs extension theorem in $\mathbb{C}^4$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Omega^{p,q}$ | the space of $(p,q)$-forms |
| $\partial,\bar\partial$ | the Dolbeault operators |
| $K_{BM}(Q,\zeta)$ | the Bochner–Martinelli kernel, a $(4,3)$-form in $\zeta$ |
| $Sf(Q)$ | the Bochner–Martinelli integral of $f$ |
| $H^{p,q}$ | the Dolbeault cohomology |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [Analysis on $\mathbb{C}^4$](analysis-on-c4.html), for holomorphic functions and the Cauchy formula.
- [The Ball and the Bicylinder in $\mathbb{C}^4$](the-ball-and-the-bicylinder-in-c4.html), for the model domains.
- [Several Complex Variables](several-complex-variables.html), for the general Dolbeault theory.
- [Differential Forms and Stokes' Theorem](differential-forms-and-stokes-theorem.html), for the calculus of forms.
- [The $\bar\partial$-Problem and the Bochner–Martinelli Integral on $\mathbb{C}^2$](the-dbar-problem-and-the-bochner-martinelli-integral-on-c2.html), for the dimension-two analogue.
