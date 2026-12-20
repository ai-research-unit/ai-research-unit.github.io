# __The $\bar\partial$-Problem and the Bochner–Martinelli Integral on $\mathbb{C}^{3}$__

## Introduction

This article treats the $(p,q)$-forms on domains in $\mathbb{C}^{3}$, the Dolbeault complex, the $\bar\partial$-Poincaré lemma on the polydisc, the Bochner–Martinelli kernel and its Cauchy-type integral formula, the jump formula, and the Hartogs extension theorem in three complex variables. The analysis is *Analysis on $\mathbb{C}^{3}$*; the domains are *The Ball and the Bicylinder in $\mathbb{C}^{3}$*; the general theory is *The $\bar\partial$-Problem*, *The Bochner–Martinelli Integral* and *Several Complex Variables*.

**On a polydisc every $\bar\partial$-closed $(p,q)$-form is $\bar\partial$-exact; the Bochner–Martinelli kernel reproduces holomorphic functions from boundary values and solves $\bar\partial u=f$ for compactly supported $f$; the jump formula gives the boundary values as the difference of the integrals from the two sides.**

## The Dolbeault Complex

**The $\bar\partial$-operator has bidegree $(0,1)$ and satisfies $\bar\partial^{2}=0$; its cohomology on a polydisc is concentrated in degree $(0,0)$.**

**Definition.** A $(p,q)$-form on $\Omega\subset\mathbb{C}^{3}$ has the shape $\sum_{I,J} f_{IJ}\,dQ_{I}\wedge d\bar Q_{J}$ with $f_{IJ}\in C^{\infty}(\Omega)$, $\lvert I\rvert=p$, $\lvert J\rvert=q$. The operator $\bar\partial$ acts by
$$
\bar\partial\Bigl(f\,dQ_{I}\wedge d\bar Q_{J}\Bigr)=\sum_{j=1}^{3}\frac{\partial f}{\partial\bar Q_{j}}\,d\bar Q_{j}\wedge dQ_{I}\wedge d\bar Q_{J}.
$$
The **Dolbeault complex** is $\cdots\to\Omega^{p,q}\xrightarrow{\bar\partial}\Omega^{p,q+1}\xrightarrow{\bar\partial}\cdots$ with $\bar\partial^{2}=0$.

**Theorem ($\bar\partial$-Poincaré lemma on a polydisc).** If $P\subset\mathbb{C}^{3}$ is a polydisc, $q\ge1$, and $\omega$ is a $\bar\partial$-closed $(p,q)$-form on $P$, then there is a $(p,q-1)$-form $\eta$ on $P$ with $\bar\partial\eta=\omega$.

*Proof.* Apply the one-variable $\bar\partial$-Poincaré lemma successively in the three coordinates and sum the resulting partial primitives with the standard combinatorial coefficients; the integral over each coordinate range is well defined on the polydisc and the sum is $\bar\partial$-closed.

## The Bochner–Martinelli Kernel

**The Bochner–Martinelli kernel is a form with an isolated singularity on the diagonal; its boundary integral reproduces holomorphic functions.**

**Definition.** For $Q,W\in\mathbb{C}^{3}$ set
$$
\Phi(Q,W)=\frac{2!}{(2\pi i)^{3}}\frac{1}{\lVert Q-W\rVert^{6}}
\sum_{j=1}^{3}(-1)^{j-1}(\bar Q_{j}-\bar W_{j})\,
d\bar Q_{1}\wedge\cdots\wedge\widehat{d\bar Q_{j}}\wedge\cdots\wedge d\bar Q_{3}\wedge dQ_{1}\wedge dQ_{2}\wedge dQ_{3}.
$$
The **Bochner–Martinelli integral** of $f$ over $\partial D$ is $\mathcal B_{D}f(Q)=\int_{\partial D}f(W)\Phi(Q,W)$ for $Q\notin\partial D$.

**Theorem (the Cauchy–Martinelli formula).** Let $D\subset\mathbb{C}^{3}$ be a bounded domain with $C^{1}$ boundary and let $f\in C^{1}(\overline D)$ be holomorphic on $D$. Then for every $Q\in D$,
$$
f(Q)=\int_{\partial D}f(W)\,\Phi(Q,W).
$$

*Proof.* By Stokes' theorem the integral equals $\int_{D}\bar\partial_{W}(f\Phi(Q,W))$; since $\bar\partial f=0$, it is $f$ times the integral of $\bar\partial\Phi$, which is concentrated at the diagonal and equals $f(Q)$ because the normalisation $2!/(2\pi i)^{3}$ gives the unit volume of the ball of $\mathbb{C}^{3}$; the small ball around $Q$ contributes the value at the centre as its radius tends to zero.

**Theorem (the jump formula and the $\bar\partial$ problem).** For $f\in C^{1}(\overline D)$ the one-sided boundary limits satisfy
$$
\mathcal B_{D}^{+}f(Q)-\mathcal B_{D}^{-}f(Q)=f(Q)\qquad(Q\in\partial D).
$$
For a compactly supported $(p,q)$-form $f$ on $\mathbb{C}^{3}$ with $\bar\partial f=0$ and $q\ge1$, the form $u(Q)=\int_{\mathbb{C}^{3}}f(W)\wedge\Phi(Q,W)$ solves $\bar\partial u=f$ on $\mathbb{C}^{3}$.

*Proof.* The jump is computed by excising a small ball around the boundary point and letting its radius tend to zero; the exterior limit subtracts the part replaced by the small ball. Differentiating the integral in $Q$ and using the distributional identity $\bar\partial_{Q}\Phi=\delta_{Q}$ gives $\bar\partial u=f$.

## The Hartogs Extension Theorem

**In $\mathbb{C}^{3}$ every holomorphic function on a ball with a smaller ball removed extends across the hole.**

**Theorem (Hartogs extension).** Let $D\subset\mathbb{C}^{3}$ be a domain and let $K\subset D$ be compact with $D\setminus K$ connected. Every holomorphic function on $D\setminus K$ extends holomorphically to $D$.

*Proof.* Choose a smooth sphere $\Sigma\subset D\setminus K$ bounding a ball $B$ that contains $K$ in its interior. The Bochner–Martinelli integral $\int_{\Sigma}\Phi(Q,W)f(W)$ defines a holomorphic function on the inside of $\Sigma$ that agrees with $f$ near $\Sigma$ by the Cauchy–Martinelli formula; by the identity theorem it agrees with $f$ on $B\setminus K$, hence gives the extension across $K$.

## Summary

- $\bar\partial$ has bidegree $(0,1)$ and $\bar\partial^{2}=0$; on a polydisc every $\bar\partial$-closed $(p,q)$-form with $q\ge1$ is $\bar\partial$-exact.
- The Bochner–Martinelli kernel gives the Cauchy–Martinelli formula $f(Q)=\int_{\partial D}f(W)\Phi(Q,W)$ for holomorphic $f$.
- The jump formula is $\mathcal B^{+}f-\mathcal B^{-}f=f$ on $\partial D$, and the integral solves $\bar\partial u=f$ for compactly supported $\bar\partial$-closed $f$.
- Hartogs extension holds in $\mathbb{C}^{3}$: holomorphic functions extend across compact holes with connected complement.

## Further Reading

- [Analysis on $\mathbb{C}^{3}$](analysis-on-c3.html), for the Cauchy formula and holomorphic functions.
- [The Ball and the Bicylinder in $\mathbb{C}^{3}$](the-ball-and-the-bicylinder-in-c3.html), for the domains and the ball.
- [Harmonic Analysis on $\mathbb{C}^{3}$](harmonic-analysis-on-c3.html), for the Fourier transform.
- *Several Complex Variables*, for the general theory.
