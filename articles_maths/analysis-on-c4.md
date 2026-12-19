# __Analysis on $\mathbb{C}^4$__

## Introduction

This article treats the analysis of holomorphic functions of four complex variables on $\mathbb{C}^4$: the Cauchy–Riemann equations, the ring of entire functions, the maximum principle, the identity theorem, the iterated Cauchy formula on the polydisc, and the phenomena that distinguish four variables from one.

The general theory of holomorphic functions of several variables, domains of holomorphy and pseudoconvexity is *Several Complex Variables*; the model domains are *The Ball and the Bicylinder in $\mathbb{C}^4$*; the inhomogeneous equation is *The $\bar\partial$-Problem and the Bochner–Martinelli Integral on $\mathbb{C}^4$*; the Fourier analysis is *Harmonic Analysis on $\mathbb{C}^4$*. The dimension-two analogue is *Analysis on $\mathbb{C}^2$*.

**This is the analysis of $\mathbb{C}^4$ as a complex manifold of dimension four.** The differential operators are the four Wirtinger derivatives; the holomorphic functions are the solutions of four Cauchy–Riemann equations; the ring is a UFD and an integral domain; and the several-variable phenomena are present from dimension two onwards: zero sets of codimension one, Hartogs extension and the failure of the Riemann mapping theorem.

## The Cauchy–Riemann Equations and the Wirtinger Operators

**A function $f$ on an open set $U\subset\mathbb{C}^4$ is holomorphic exactly when $\partial f/\partial\bar Q_\mu=0$ for all four coordinates; equivalently, it is real-differentiable and its differential is complex-linear.**

**Definition.** Write $Q_\mu=q_\mu+iq'_\mu$ and define
$$
\frac{\partial}{\partial Q_\mu}=\frac12\left(\frac{\partial}{\partial q_\mu}-i\frac{\partial}{\partial q'_\mu}\right),\qquad
\frac{\partial}{\partial\bar Q_\mu}=\frac12\left(\frac{\partial}{\partial q_\mu}+i\frac{\partial}{\partial q'_\mu}\right).
$$

**Theorem (the Cauchy–Riemann equations).** Let $f:U\to\mathbb{C}$ be real-differentiable. The following are equivalent:
1. $f$ is holomorphic, that is, complex-differentiable at every point;
2. $\partial f/\partial\bar Q_\mu=0$ for $\mu=t,x,y,z$;
3. the differential $df$ is complex-linear at every point, that is, $df\circ J=J\circ df$;
4. writing $f=u+iv$, the real and imaginary parts satisfy
$$
\frac{\partial u}{\partial q_\mu}=\frac{\partial v}{\partial q'_\mu},\qquad
\frac{\partial u}{\partial q'_\mu}=-\frac{\partial v}{\partial q_\mu}\qquad(\mu=t,x,y,z).
$$

*Proof.* In one variable the Cauchy–Riemann equation is $\partial f/\partial\bar z=0$; the four equations are the four coordinate instances. The complex-linearity of the differential is the same condition read in the basis $\partial/\partial q_\mu,\partial/\partial q'_\mu=J\partial/\partial q_\mu$. Splitting into real and imaginary parts gives the four pairs of equations.

**Proposition (the chain rule).** If $f$ is holomorphic and $g$ is holomorphic, then $g\circ f$ is holomorphic; a holomorphic function of holomorphic functions is holomorphic. The Wirtinger derivatives satisfy the Leibniz rule and the usual chain rule.

*Proof.* The composition of complex-linear differentials is complex-linear; the formal rules for $\partial$ and $\bar\partial$ follow from the definitions and the real chain rule.

**Theorem (the power series expansion).** A function $f:U\to\mathbb{C}$ is holomorphic if and only if every point of $U$ has a polydisc neighbourhood on which
$$
f(Q)=\sum_{\alpha\in\mathbb{N}^4}a_\alpha(Q-Q_0)^\alpha,
$$
with the series absolutely and uniformly convergent on compact subsets of the polydisc.

*Proof.* The iterated Cauchy formula of the next section gives the coefficients $a_\alpha=\partial^\alpha f(Q_0)/\alpha!$ and the convergence; conversely a convergent power series is holomorphic by term-by-term differentiation.

## The Ring of Holomorphic Functions

**The entire functions on $\mathbb{C}^4$ form an integral domain and a unique factorisation domain; they are determined by their restriction to any open set.**

**Proposition (the ring).** Let $\mathcal{O}(\mathbb{C}^4)$ be the ring of entire functions on $\mathbb{C}^4$. Then $\mathcal{O}(\mathbb{C}^4)$ is an integral domain, contains the polynomial ring $\mathbb{C}[Q_t,Q_x,Q_y,Q_z]$, and is closed under differentiation and under composition.

*Proof.* If $fg=0$ and $f\neq0$, then $g$ vanishes on the open set where $f\neq0$, hence $g=0$ by the identity theorem below. The polynomial subring is clear; differentiation and composition preserve holomorphy.

**Theorem (the identity theorem).** If $f$ is holomorphic on a connected open set $U\subset\mathbb{C}^4$ and vanishes on a nonempty open subset, then $f$ vanishes identically on $U$.

*Proof.* The set of points where all derivatives of $f$ vanish is open by the power series expansion and closed by continuity; it is nonempty, hence all of $U$; a holomorphic function with all derivatives vanishing at a point is zero in a neighbourhood and then everywhere by continuation.

**Proposition (the maximum principle).** If $U$ is a domain and $f\in\mathcal{O}(U)$ has $\lvert f\rvert\le M$ on $U$ with equality at some point, then $f$ is constant on $U$.

*Proof.* Apply the one-variable maximum principle to the restriction of $f$ to each complex line through the point; the value is constant on every such line, hence on a neighbourhood, hence everywhere by the identity theorem.

**Remark (the zero set is a hypersurface).** If $f\not\equiv0$ is holomorphic, its zero set $Z(f)$ is a complex hypersurface of complex dimension $3$ (real codimension $2$), not a discrete set as in one variable. **The local structure is that of a Weierstrass polynomial in one coordinate; the zero set is a divisor and can be studied by its multiplicity.**

## The Iterated Cauchy Formula

**On a polydisc the Cauchy kernel is the product of four one-variable kernels; the iterated integral gives the Taylor coefficients.**

**Theorem (the Cauchy formula on a polydisc).** Let $P(a;r)=\{Q:\lvert Q_\mu-a_\mu\rvert<r_\mu\}$ be a polydisc whose closure is contained in the domain of a holomorphic function $f$. For $Q\in P(a;r)$,
$$
f(Q)=\frac{1}{(2\pi i)^4}\int_{\lvert\zeta_t-a_t\rvert=r_t}\cdots\int_{\lvert\zeta_z-a_z\rvert=r_z}
\frac{f(\zeta)}{(\zeta_t-Q_t)\cdots(\zeta_z-Q_z)}\,d\zeta_t\cdots d\zeta_z.
$$

*Proof.* Apply the one-variable Cauchy formula successively in each variable; the integrand is holomorphic in the other variables, and Fubini's theorem justifies the iterated integral.

**Corollary (the derivatives and the Cauchy estimates).** For every multi-index $\alpha\in\mathbb{N}^4$,
$$
\partial^\alpha f(Q)=\frac{\alpha!}{(2\pi i)^4}\int\cdots\int
\frac{f(\zeta)}{(\zeta_t-Q_t)^{\alpha_t+1}\cdots(\zeta_z-Q_z)^{\alpha_z+1}}\,d\zeta,
$$
and if $\lvert f\rvert\le M$ on the polydisc then
$$
\lvert\partial^\alpha f(Q)\rvert\le \frac{M\,\alpha!}{r^\alpha}.
$$
In particular the derivatives are bounded on compact subsets and the Taylor series converges.

**Theorem (the several-variable Taylor theorem).** The expansion of $f$ at $Q_0$ is
$$
f(Q_0+h)=\sum_{\alpha\in\mathbb{N}^4}\frac{\partial^\alpha f(Q_0)}{\alpha!}h^\alpha,
$$
uniformly on compact subsets of the polydisc of convergence.

**Remark (the Hartogs extension phenomenon).** If $U$ is a domain in $\mathbb{C}^4$ and $K\subset U$ is compact with $U\setminus K$ connected, then every holomorphic function on $U\setminus K$ extends holomorphically to $U$. **In particular a holomorphic function on a punctured ball in $\mathbb{C}^4$ extends across the puncture; there are no isolated singularities in several variables.** The proof uses the $\bar\partial$-problem of *The $\bar\partial$-Problem and the Bochner–Martinelli Integral on $\mathbb{C}^4$*; the one-variable exception is the function $1/z$.

## The Polydisc and the Ball

**The polydisc and the ball are the two model domains of $\mathbb{C}^4$; they are not biholomorphic, and the ball is strictly pseudoconvex while the polydisc is not.**

**Definition.** The **unit polydisc** and the **unit ball** are
$$
\Delta^4=\{Q:\lvert Q_\mu\rvert<1\ \forall\mu\},\qquad
B^4=\{Q:\lVert Q\rVert<1\}.
$$

**Proposition (the Cauchy estimates on the ball).** On the ball the Cauchy formula is not a product formula, but the holomorphic functions satisfy the same Cauchy estimates with the radius of the largest ball around a point; the ball and the polydisc are both domains of holomorphy.

**Remark (the automorphism groups).** The automorphism group of the ball in $\mathbb{C}^4$ is $\mathrm{PU}(4,1)$, of real dimension $24$; the automorphism group of the polydisc is $(\mathrm{PSL}_2(\mathbb{R}))^4\rtimes S_4$, of real dimension $12$. The two groups have different dimensions, so the domains are not biholomorphic. **This is the several-variable failure of the Riemann mapping theorem**: in one variable the disc and the ball are the same, while in four variables there are many inequivalent model domains.

**Remark (the Schwarz lemma).** On the ball there is a Schwarz–Pick lemma for holomorphic maps into the ball; the automorphism group acts transitively, and the Kobayashi metric is the Bergman metric. On the polydisc the Schwarz lemma is the product of four one-variable Schwarz lemmas. The details are in *The Ball and the Bicylinder in $\mathbb{C}^4$*.

## Summary

- Holomorphic functions on $\mathbb{C}^4$ satisfy the four Cauchy–Riemann equations $\partial f/\partial\bar Q_\mu=0$ and are exactly the functions with complex-linear differential.
- Entire functions form an integral domain and a UFD; the identity theorem and the maximum principle hold by restriction to complex lines.
- The Cauchy formula on a polydisc is the product of four Cauchy kernels; it gives the Taylor expansion with four indices and the Cauchy estimates $\lvert\partial^\alpha f\rvert\le M\alpha!/r^\alpha$.
- Zero sets of holomorphic functions are complex hypersurfaces, not discrete.
- Hartogs extension holds in $\mathbb{C}^4$: holomorphic functions on complements of compact sets extend, and there are no isolated singularities.
- The ball and the polydisc are domains of holomorphy and are not biholomorphic; their automorphism groups have dimensions $24$ and $12$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\partial/\partial Q_\mu$, $\partial/\partial\bar Q_\mu$ | the Wirtinger derivatives |
| $\mathcal{O}(\mathbb{C}^4)$ | the ring of entire functions on $\mathbb{C}^4$ |
| $P(a;r)$ | the polydisc with centre $a$ and radius $r$ |
| $\Delta^4$, $B^4$ | the unit polydisc and the unit ball |
| $\alpha\in\mathbb{N}^4$ | a multi-index |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [Several Complex Variables](several-complex-variables.html), for the general theory.
- [The Ball and the Bicylinder in $\mathbb{C}^4$](the-ball-and-the-bicylinder-in-c4.html), for the model domains.
- [The $\bar\partial$-Problem and the Bochner–Martinelli Integral on $\mathbb{C}^4$](the-dbar-problem-and-the-bochner-martinelli-integral-on-c4.html), for the inhomogeneous equation.
- [Harmonic Analysis on $\mathbb{C}^4$](harmonic-analysis-on-c4.html), for the Fourier analysis.
- [Analysis on $\mathbb{C}^2$](analysis-on-c2.html), for the dimension-two analogue.
