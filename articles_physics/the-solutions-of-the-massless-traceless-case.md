# __The Solutions of the Massless-Traceless Case: Fifteen Zero Modes, One $4\mu_{s}$ Mode and the Flat Directions__

----> <a href="../articles_physics_simplified/the-solutions-of-the-massless-traceless-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What are the solutions of the case's equations — the free ones, the constant ones, and the
ones that make the fifteen flat — and what does each of them cost?

**The answer.**

$$
\boxed{\;\text{fifteen plane waves at }k^{2}=0,\ \text{one at }k^{2}+4\mu_{s}=0,\ \text{one classical vacuum }\Xi=0,\ \text{and on each edge of the bounded cone a flat manifold of constant solutions of dimension }7\text{ or }9.\;}
$$

**The three statements.** First, the tree spectrum is fifteen zeros and one $4\mu_{s}$, and the fifteen are flat
directions of a symmetric phase and not Goldstones of a broken one. Second, inside the bounded region the only
constant solution of the potential is $\Xi=0$, so the classical vacuum is a point. Third, on the two edges
of the bounded region the potential acquires a *manifold* of constant zeroes — the orbit of $D$ when
$\lambda_{1}<0$ and the orbit of the even split when $\lambda_{1}>0$ — whose dimension equals the number of
vanishing Hessian eigenvalues, $7$ and $9$ respectively. That coincidence is the article's structural result and
the reason the one-loop potential has something to choose.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=0$, with the quartic bounded. No vacuum is taken in the
sense of the restructuring: the flat manifolds are configurations of the unbroken phase, and the symmetry is
unbroken on them.

**Position.** The solutions article of *Biquaternion Universe Primordial Model Massless-Traceless*. It states
the tree solutions and the flat manifolds; it does not re-derive the parent's dispersions, and it does not
compute the one-loop solution, which is §*The Effective Theory*'s.

## The Free Solutions

**The fifteen.** The linearised equation is $D^{2}\delta\Xi_{0}=0$. With $A=0$ and a plane wave
$\delta\Xi_{0}=\varepsilon_{0}e^{-ikx}$,

$$
k^{2}=0\ \text{on each of the fifteen},
$$

with two polarisations each after the reality condition on a Hermitian matrix, and an $\mathrm{SU}(4)$ index
carried by $\varepsilon_{0}$ in the adjoint.

**The trace.** $(\square+4\mu_{s})\delta\tau=0$ gives

$$
k^{2}+4\mu_{s}=0\ \text{on the one trace},
$$

a massive Klein–Gordon mode. The fifteen and the trace do not mix at this order, so the free spectrum is a
fifteen-fold degenerate zero and a single mass.

**The connections and the fermions.** Fifteen massless connections with the parent's two polarisations, and
eight massless Weyl fields with the parent's dispersion. Nothing in the scalar deletion touches them: the gauge
current is zero at the origin and the fermion mass matrix is zero there.

**What the spectrum is not.** It is not the parent's spectrum with fifteen masses set to zero by hand. The
parent's fifteen are at $\mu_{\Xi}$; here there is no coefficient to set, because the term that carried it is
absent. A reader who writes "$\mu_{\Xi}\to0$" as a limit and keeps a correction of order $\mu_{\Xi}$ has kept a
term the case does not have.

## The Constant Solutions

**Inside the bounded region.** Take $\Xi$ constant and traceless. The potential is
$V_{0}=\xi^{4}f(\mathsf U_{\mathrm{dir}})$ with $f=\lambda_{1}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}+\lambda_{2}$, and $f>0$ everywhere on
the cone when $\lambda_{2}$ exceeds the bound. So

$$
V_{0}=0\iff\xi=0\iff\Xi=0 .
$$

The classical vacuum is a single point, the symmetry is unbroken, and no direction in field space is
distinguished. The fifteen zero modes are the curvature of the potential at that point, and the classical
theory has nothing else to say about a condensate.

**The trace at a constant configuration.** $s=0$ is the only constant solution of $\mu_{s}s^{2}+\lambda_{4}s^{4}+\dots=0$
in the phase, so the vacuum has $\operatorname{tr}\Xi=0$ as a consequence and not as a constraint: the trace
sits at the origin because that is where its potential is lowest, and its mass there is $4\mu_{s}$.

## The Two Edges of the Bounded Cone and the Flat Manifolds

**The cone.** $V_{0}=\xi^{4}(\lambda_{1}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}+\lambda_{2})$ with
$\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\in[\tfrac14,1]$, so it is bounded below exactly on
$\lambda_{1}+4\lambda_{2}\ge0$ and $\lambda_{1}+\lambda_{2}\ge0$. On an edge it is non-negative and vanishes on a
manifold: that manifold is the case's flat direction, and it exists only on the edge.

**The negative edge.** Let $\lambda_{1}<0$ and $\lambda_{2}=\lvert\lambda_{1}\rvert$. Then

$$
V_{0}=\lvert\lambda_{1}\rvert\,\xi^{4}\bigl(1-\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\bigr)\ge0,
$$

with equality exactly when $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}=1$, i.e. for the rank-one directions $\mathsf U_{\mathrm{dir}}=\lvert\tilde{Ξ}\rangle\langle\tilde{Ξ}\rvert$.
So the zero set is the product of the rank-one orbit with the scale:

$$
\mathcal M_{1}=\bigl\{\,c\,\lvert\tilde{Ξ}\rangle\langle\tilde{Ξ}\rvert\;:\;c\ge0,\ \lvert\tilde{Ξ}\rangle\in\mathbb C^{4}\,\bigr\},
\qquad
\dim\mathcal M_{1}=1+\dim\mathbb{CP}^{3}=1+6=7,
$$

whose stabiliser is $S(\mathrm{U}(3)\times\mathrm{U}(1))$ — the one-against-three pattern.

**The check that the dimension is right.** At $\mathsf U_{\mathrm{dir}}=\operatorname{diag}(1,0,0,0)$ the Hessian is seven zeros
and nine at $2\lvert\lambda_{1}\rvert$: six orbit directions and one radial. The count of zero modes and the
dimension of the manifold agree, which is the classical statement of Goldstone's theorem applied to a flat
manifold that is flat by tuning and not by symmetry.

**The positive edge.** Let $\lambda_{1}>0$ and $\lambda_{2}=-\tfrac14\lambda_{1}$. Then

$$
V_{0}=\lambda_{1}\xi^{4}\Bigl(\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}-\tfrac14\Bigr)\ge0,
$$

with equality at $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}=\tfrac14$, i.e. at the even splits — the orbit of $E$ — so

$$
\mathcal M_{E}=\bigl\{\,c\,U E\,U^{\dagger}\,\bigr\},
\qquad
\dim\mathcal M_{E}=1+\dim\frac{\mathrm{SU}(4)}{S(\mathrm{U}(2)\times\mathrm{U}(2))}=1+8=9 .
$$

The Hessian at $E$ gives nine zeros and seven at $2\lambda_{1}$: eight orbit directions and one radial. Again
the two counts agree.

**The traceless hyperplane's own edges.** Restricted to $\operatorname{tr}\Xi=0$, the invariant's range is
$[\tfrac14,\tfrac{7}{12}]$ and the same argument gives the even split at $\lambda_{2}=-\tfrac14\lambda_{1}$ and
the direction $D$ at $\lambda_{2}=\tfrac{7}{12}\lvert\lambda_{1}\rvert$. The $D$ point is *not* on the model's
cone, because the trace direction can move and at that coupling the potential is unbounded below; it is the
hyperplane's edge, useful as a reference and not a configuration of the model. The article states it so that the
corpus's $D$-centred formulas are not read as a vacuum.

**What the flat manifolds are not.** They are not vacua of the model in the sense of the restructuring. The
symmetry is unbroken on them — $U\Xi U^{\dagger}$ is a different configuration of the same phase — and the
"breaking" that a nonzero amplitude would produce is the subject of the category below $M_{\mathrm{VR}}$. They
are flat directions of a symmetric potential, and the case is careful with the word: the fifteen are not
Goldstones, because nothing is broken.

## The Mode Expansion, Written Out

**The fifteen.** With canonical $\chi_{a}$ and the free equation $\partial^{2}\chi_{a}=0$,

$$
\chi_{a}(x)=\int\frac{d^{3}k}{(2\pi)^{3}}\frac{1}{\sqrt{2\omega_{\mathbf k}}}
\Bigl[a_{a}(\mathbf k)e^{-ikx}+a_{a}^{\dagger}(\mathbf k)e^{ikx}\Bigr],
\qquad \omega_{\mathbf k}=\lvert\mathbf k\rvert ,
$$

with $[a_{a}(\mathbf k),a_{b}^{\dagger}(\mathbf k')]=(2\pi)^{3}\delta_{ab}\delta^{(3)}(\mathbf k-\mathbf k')$
and the adjoint index running over fifteen values. The fifteen oscillators are *exactly* degenerate: not
approximately, not up to $\mu_{\Xi}$, but identically, because the only term that would split them is absent from
the equation. That is the sense in which the case's degeneracy is stronger than the parent's: the parent's
fifteen share a mass, the case's share a mass *and* a reason.

**The trace.** With $\tau=s/\sqrt2$,

$$
\tau(x)=\int\frac{d^{3}k}{(2\pi)^{3}}\frac{1}{\sqrt{2\omega_{\mathbf k}}}
\Bigl[b(\mathbf k)e^{-ikx}+b^{\dagger}(\mathbf k)e^{ikx}\Bigr],
\qquad \omega_{\mathbf k}=\sqrt{\mathbf k^{2}+4\mu_{s}} .
$$

The one-oscillator sector is gapped, and the gap is the only mass in the scalar spectrum.

**The counting, checked twice.** Counting degrees of freedom: sixteen real scalars give sixteen oscillators, of
which fifteen are gapless and one is gapped; after the reality condition each complex mode carries one
polarisation, so the fifteen contribute fifteen and not thirty. Counting through the equation: the fifteen
components obey $\partial^{2}\chi=0$, whose general solution is a sum of left- and right-movers, and the trace
obeys Klein–Gordon. The two counts agree, which is the trivial check a reader should make before trusting the
non-trivial one below.

## The Dispersion Relation and the Absence of a Gap

**The fifteen's dispersion.** $\omega=\lvert\mathbf k\rvert$ is the exact statement that the fifteen propagate
on the light cone, with group velocity $\partial\omega/\partial k=1$ and no dispersion. Two consequences are
worth stating because they are used in three later articles. First, the fifteen's contribution to a
thermodynamic quantity is exactly radiation-like: $\rho=\tfrac{\pi^{2}}{30}T^{4}$ per bosonic degree of freedom,
so fifteen of them give $\tfrac{\pi^{2}}{2}T^{4}$ and $p=\rho/3$. Second, a gapless mode has no threshold: any
process with a fifteen in the initial or final state can go at arbitrarily low energy, which is the origin of
the infrared sensitivity the applications article describes.

**Why there is no gap, and what would create one.** A gap requires a term linear in $\Xi$ in the equation, and
the only candidate is $\mu_{\Xi}\Xi$. Every quartic term is at least cubic in the fluctuation at $\Xi=0$, so no
quartic can produce a gap at the symmetric point — it can only produce one at a *displaced* point, which is
exactly what the one-loop potential does. So the case's spectrum has a gap if and only if the loop generates a
condensate, and the size of the gap is the curvature of $V_{\text{eff}}$ at $\xi_{*}$,
$h_{i}\xi_{*}^{2}\sim A\xi_{*}^{2}$ — a number the classical theory cannot supply.

**The trace's dispersion.** $\omega^{2}=\mathbf k^{2}+4\mu_{s}$ with $4\mu_{s}$ the coefficient of
$\tfrac12 s^{2}$ past the canonical rescaling. In the non-relativistic limit $\omega\simeq2\sqrt{\mu_{s}} +\mathbf k^{2}/(4\sqrt{\mu_{s}})$,
a non-relativistic dispersion with a mass $2\sqrt{\mu_{s}}$; in the
ultra-relativistic limit $\omega\simeq\lvert\mathbf k\rvert(1+2\mu_{s}/\mathbf k^{2})$, the fifteen's
dispersion plus a correction. So the trace interpolates between a non-relativistic mode and a fifteenth
massless direction, and the crossover is at $\lvert\mathbf k\rvert\sim2\sqrt{\mu_{s}}$.

## The Stationary Configurations, Classified

**The theorem.** Section *The Equation at a Constant Configuration* of the field-equation article proves that
every stationary *direction* has at most two distinct eigenvalues. The proof is worth having in one place:
stationarity on the sphere $\operatorname{tr}\Xi_{0}^{2}=\xi^{2}$ reads
$4\lambda_{1}\Xi_{0}^{3}+(4\lambda_{2}\operatorname{tr}\Xi_{0}^{2}-\mu)\Xi_{0}=\nu\mathbb 1$, and multiplying by
$\Xi_{0}$ exhibits $\Xi_{0}^{4}$ as a combination of $\Xi_{0}^{2}$ and $\Xi_{0}$ — so the minimal polynomial has
degree at most two and the eigenvalues take at most two values. There are then exactly two patterns,
distinguished by their multiplicities:

| pattern | eigenvalues | the orbit | $\dim$ of the orbit | $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$ |
| --- | --- | --- | --- | --- |
| one against three | $(-3,1,1,1)/\sqrt{12}$ | $\mathbb{CP}^{3}$-type, stabiliser $S(U(3)\times U(1))$ | $6$ | $\tfrac{7}{12}$ |
| two against two | $(1,1,-1,-1)/2$ | Grassmannian-type, stabiliser $S(U(2)\times U(2))$ | $8$ | $\tfrac14$ |

Both are stationary for every $(\lambda_{1},\lambda_{2})$ — the stationarity is the algebra, the choice is the
couplings — and the amplitude is a separate question, settled by homogeneity: away from the edges there is no
constant solution with $\xi\neq0$ at all.

**Which pattern is a minimum.** On the hyperplane the potential is
$(\tfrac{\lambda_{1}}{2}+\lambda_{2})\xi^{4}-4\lambda_{1}\xi^{4}\det\mathsf U_{\mathrm{dir}}$, so the direction is decided by
the single term $-4\lambda_{1}\det\mathsf U_{\mathrm{dir}}$. The determinant is $-\tfrac{1}{48}$ at $D$ and $+\tfrac{1}{16}$ at
$E$, so the term is *lowered* at $E$ when $\lambda_{1}>0$ and at $D$ when $\lambda_{1}<0$: the tree prefers the
two-against-two for a positive quartic and the one-against-three for a negative one. Both patterns are
stationary for every $(\lambda_{1},\lambda_{2})$ — the stationarity is the identity, the choice is the sign —
and that is why the corpus can say "the two endpoints" without saying "the two minima".

**The amplitude is a separate question.** Stationarity in the *direction* does not imply stationarity in the
*amplitude*: along the ray $\xi\mathsf U_{\mathrm{dir}}$ the potential is $\xi^{4}f(\mathsf U_{\mathrm{dir}})$, whose derivative is
$4\xi^{3}f$ — zero at $\xi=0$ and, away from it, only where $f$ vanishes. So a constant solution with
$\xi\neq0$ exists only on the edge of the cone, and elsewhere the only constant solution is $\Xi=0$. That is
the precise content of "the tree potential has no condensate in the interior", and it is the reason the case's
vacuum, if it has one, is a loop effect.

## The Three Costs

**The infrared.** A massless scalar propagator is $1/k^{2}$, so every loop with a fifteen in it has an infrared
divergence at zero momentum that a mass would have regulated. The divergences are not artifacts: they are the
statement that the phase has no scale, and they are what the one-loop potential resums.

**The unfixed amplitude.** The classical theory is scale invariant, so a solution $\Xi(x)$ generates the family
$\Xi(\lambda x)$ with no energy cost at tree level. The amplitude of a condensate is therefore not a classical
parameter and cannot be read off the potential: it is the one quantity the loop must supply.

**The degenerate Hessian.** At $\Xi=0$ the Hessian has fifteen zero eigenvalues, so the quadratic approximation
to the potential is blind in fifteen directions and the tree-level mass formula cannot order them. Ordering, if
it happens at all, happens at the next order.

## What the Section Does Not Do

It does not re-derive the parent's dispersions, which are the free-parts article's. It does not compute the
one-loop potential, which is §*The Effective Theory*'s. It does not describe the broken phase, where the six
leptoquarks acquire $32v^{2}$ and six scalars are eaten: that is the restructuring's, and it happens below
$M_{\mathrm{VR}}$, at a scale this phase does not contain.

## Checks

1. The free spectrum is fifteen at $k^{2}=0$ and one at $k^{2}+4\mu_{s}=0$, with no mixing.
2. Inside the bounded region $V_{0}=0$ only at $\Xi=0$: the classical vacuum is a point.
3. At $\lambda_{1}<0$, $\lambda_{2}=\lvert\lambda_{1}\rvert$: the zero set is the rank-one orbit, of dimension
   $7$, and the Hessian at $\operatorname{diag}(1,0,0,0)$ is seven zeros and nine at $2\lvert\lambda_{1}\rvert$.
4. At $\lambda_{1}>0$, $\lambda_{2}=\tfrac14\lambda_{1}$: the zero set is the orbit of the $E$ ray, of dimension
   $9$, and the Hessian is nine zeros and seven at $2\lambda_{1}$.
5. The traceless hyperplane's edge at $\lambda_{2}=\tfrac{7}{12}\lvert\lambda_{1}\rvert$ is not on the cone:
   there the potential is unbounded below along the trace direction.
6. The trace's constant solution is $s=0$, with mass $4\mu_{s}$.
7. The classical theory is invariant under $x\mapsto\lambda x$, so no amplitude is fixed.

## Summary

The case's tree solutions are fifteen massless plane waves, one massive trace, and — inside the bounded region —
a single classical vacuum at $\Xi=0$. On each edge of the bounded cone the potential acquires a flat manifold of
constant solutions: the rank-one orbit of dimension seven on the negative edge, the orbit of the even split of
dimension nine on the positive one. In both cases the dimension equals the number of vanishing
Hessian eigenvalues, which is the precise sense in which the case has flat directions at all. The three costs —
infrared divergences, an unfixed amplitude, a degenerate Hessian at the origin — are the three things the
one-loop potential exists to address.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal M_{1}$, $\mathcal M_{E}$ | the flat manifolds on the cone's edges, $\{c\lvert\tilde{Ξ}\rangle\langle\tilde{Ξ}\rvert\}$ and $\{cUEU^{\dagger}\}$ |
| $t(\mathsf U_{\mathrm{dir}})$ | $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$ on $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{2}=1$ |
| $7$, $9$ | $1+\dim(\text{orbit})$ at $D$ and at $E$ |

## Further Reading

- [The Solutions of the Case With No Force](the-solutions-of-the-case-with-no-force.html). The same problem one branch over.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The cone, the branches and the declared vacuum.
- [The Effective Theory of the Massless-Traceless Case](the-effective-theory-of-the-massless-traceless-case.html). What the loop does to the flat manifolds.
