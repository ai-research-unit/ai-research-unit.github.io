# __The Adiabatic Field Equations Above $M_{\mathrm{VR}}$: Hamilton–Jacobi, the Transport Equation and the Commuting Wave That Is Exact__

----> <a href="../articles_physics_simplified/the-adiabatic-field-equations-above-m-c-hamilton-jacobi-the-transport-equation-and-the-commuting-wave-that-is-exact_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The adiabatic action](the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase.html) gives the corner's two equations for one real scalar. **What are the field equations of all three sectors in the corner's variables, and where is the corner exact?**

**The answer, in one table.** Each sector gives a Hamilton–Jacobi equation, a transport equation, and a statement about exactness.

| sector | the phase's equation | the amplitude's equation | exact? |
|---|---|---|---|
| scalar, trace direction | $(\partial S)^{2}=\mu_{\Xi}+4\mu_{s}+2\Lambda_{4}A^{2}$ | $\partial\!\cdot\!(A^{2}\partial S)=0$ | up to $\partial^{2}A/A$ |
| fermion | $p^{2}=0$ | Wilson transport along the ray | **yes**, given the ray |
| connection, commuting wave | $k^{2}=0$, $k\!\cdot\!\varepsilon=0$ | none needed | **yes**, at any amplitude |
| connection, non-commuting | $k^{2}=0$ at leading order | the exchange term, at the same order as the potential | no |

**The article's thesis is the last column: the corner is exact where the field is free and approximate where it is not, and the dividing line is the commutator.** A wave along a single generator has no self-interaction, and there the corner is not an approximation at all. **A wave spanning non-commuting directions carries the exchange term at the same order as the potential**, so the corner's two equations become three and the third is the phase's own transport.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, fifteen massless connections, sixteen massless Weyl fields, sixteen real scalars. **In the units of $\frac{h}{2\pi}$ that [the action article](the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase.html) fixes**, $\partial_{\imath}S$ is the momentum and no power of the constant appears in any display.

**Position.** Second article of this category: [the action](the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase.html) writes the functional, this one varies it and reads the corner, and [the fluid](the-adiabatic-fluid-above-m-c-potential-flow-one-vorticity-and-the-sound-speed-of-the-quartic.html) reads the corner as a flow.

## The Scalar: One Matrix Equation Into Two Real Ones

**The equation and the substitution.**

$$
D^{2}\Xi+\tfrac12\nabla_{\Xi}V=0,
\qquad
\Xi=A\,e^{2\pi iS/h},
\qquad
A=A^{\dagger},\ S\ \text{real}.
$$

**Writing the covariant d'Alembertian out, the phase's gradient appears in three places and the connection in two.**

$$
D^{2}\Xi=e^{iS}\Bigl[\partial^{2}A+2i\,\partial_{\imath}A\,\partial_{\imath}S+iA\,\partial^{2}S-A(\partial S)^{2}
-2ig_{4}\bigl[A_{\imath},\partial_{\imath}A+iA\,\partial_{\imath}S\bigr]-ig_{4}\bigl[\partial_{\imath}A_{\imath},A\bigr]-g_{4}^{2}\bigl[A_{\imath},[A_{\imath},A]\bigr]\Bigr].
$$

**The real part gives the phase's equation and the imaginary part the transport, and the split is exact.**

$$
(\partial S)^{2}\,A=\frac{1}{2}\nabla_{\Xi}V+\bigl(\partial^{2}A-g_{4}^{2}[A_{\imath},[A_{\imath},A]]\bigr),
\qquad
\partial\!\cdot\!\bigl(A^{2}\partial S\bigr)=2g_{4}\,[A_{\imath},\partial_{\imath}A]\,A .
$$

**The right-hand side of the first is the curvature of the potential plus the covariant Laplacian of the amplitude**, and the corner is the neglect of the second. **The right-hand side of the second is the exchange**, and this is where the corner's scalar differs from the corner's connection: **the scalar's transport is not sourceless once the connection is nonzero**, because the phase's current is charged.

**On the trace direction both equations simplify and both simplify for the same reason.**

$$
\Xi=c\,e^{iS}\,\mathbb 1
\quad\Longrightarrow\quad
[A_{\imath},\Xi]=0
\quad\Longrightarrow\quad
(\partial S)^{2}=\frac{V'(c)}{c}=\mu_{\Xi}+4\mu_{s}+2\Lambda_{4}c^{2},\qquad
\partial\!\cdot\!\bigl(c^{2}\partial S\bigr)=0 .
$$

**The commutators vanish because the identity commutes with everything**, so the trace direction is the one place the corner's scalar equations are *exactly* the free ones with a potential. **This is the same structural fact as [the tree-level scalar equation](the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html)'s exact reduction**, and it is the reason the corner's scalar is worth writing even though the general matrix case is approximate.

**For the general matrix the phase equation is sixteen equations and not one**, because $A$ does not commute with $\partial S$; **the corner assumes one common $S$, and that assumption is what reduces sixteen to one.** A reader who wants the sixteen phases has [the fluid chart](su4-fluid-equations-from-the-primordial-action.html), where each label carries its own.

## The Fermion: No Precession Because the Operator Is Dimension Five

**The equation, the substitution, and the two orders.**

$$
\bigl(iD\!\!\!/\,+\mathbb M(\Xi)\bigr)\xi=0,
\qquad
\xi=u\,e^{iS},
\qquad
\bigl(\gamma\!\cdot\!\partial S\bigr)u=0\ \text{at leading order},
\qquad
\partial_{\lambda}u=\tfrac{i}{2}g_{4}\,\gamma\!\cdot\!A\,u .
$$

**The leading equation is the massless on-shell condition**, so the corner's fermion is on the light cone and its momentum is the phase's gradient. **The amplitude's transport is a parallel transport by the connection along the ray**, i.e. a Wilson line, and it is the fermion's version of the same exchange.

**Why the helicity does not precess, and the reason is a dimension count.** The helicity along the ray is $\gamma_{5}$ projected on the momentum, and it is conserved if the transport commutes with it. **The transport is $\gamma\!\cdot\!A$ and contains no field strength**; the operator that would rotate the spin relative to the momentum is $\sigma_{\imath\jmath}F_{\imath\jmath}$, **which is the Pauli term, dimension five, and is exactly what [the derivative cut](the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html) excludes.** So the corner's "helicity does not precess" is not a property of the eikonal approximation at all: it is a property of the dimension-four Lagrangian, and it would fail at order $1/\Lambda$ if the cut were lifted.

**This is the article's sharpest identification, and it splits the corner's one sentence into two.** [The corner](wkb-and-eikonal-above-m-c-the-adiabatic-corner-of-the-sixteen-scalars-and-the-helicity-that-does-not-precess.html) says the helicity is conserved by the vector-like coupling, and that is one of two reasons. **The first is the masslessness**, which removes the rest frame the BMT equation needs; **the second is the cut**, which removes the only dimension-four-relevant operator that could rotate the spin relative to the momentum. **So the corner supplies the ray, the masslessness supplies the absent BMT, and the cut supplies the absent Pauli rotation** — and a reader who lifts the cut at order $1/\Lambda$ finds a spin that precesses after all.

**The mass matrix does not enter at leading order and enters at the next.** $\mathbb M(\Xi)$ is linear in the amplitude and therefore competes with the transport; **at the vacuum it vanishes and the transport is the whole story**, which is why the corner's fermion is free above $M_{\mathrm{VR}}$ and would not be below it.

## The Connection: Exact for a Commuting Wave

**The equation, and the one-line proof of exactness.**

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=0
\qquad\text{at } \Xi=\xi=0,
\qquad
A_{\imath}=\varepsilon_{\imath}\,a\,e^{ik\cdot x}\,t_{a}.
$$

**For a wave along a single generator the commutator vanishes identically**, since $[t_{a},t_{a}]=0$, so $\mathbb F=\mathrm{d}A$ and $D_{\imath}F=\partial_{\imath}F$; **the equation becomes $k^{2}\varepsilon_{\jmath}-k_{\jmath}(k\!\cdot\!\varepsilon)=0$**, which is solved by $k^{2}=0$ with $k\!\cdot\!\varepsilon=0$ **at any amplitude $a$ and for any polarisation.**

**The same holds for a wave spanning the Cartan**, whose generators commute pairwise: a superposition of up to three commuting directions is still exact. **So the corner's exact sector is the abelian subalgebra's**, and its dimension is the rank, three.

**Where the directions do not commute, the exchange enters at the same order as the potential and the corner becomes a three-equation system.**

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=-g_{4}\sum_{\imath}\varepsilon_{\imath}f_{abc}A_{b,\imath}F_{c,\imath\jmath},
$$

**and the right-hand side is quadratic in the amplitude, so it is not small in the corner's counting.** It is small in $g_{4}$ and not in $\partial S$, **which is exactly why the corner and the loop cut are independent approximations**: one counts gradients and the other counts couplings, and a term can be small in one and large in the other.

**The consequent statement about the corner's gauge sector, in one sentence.** *The corner describes the commuting wave exactly and the non-commuting wave at leading order*, and since the commuting wave has no self-interaction, **the corner's exact gauge sector is exact and empty**: there is nothing in it for the approximation to get wrong.

**The objection.** *If the gauge sector's exact content is empty, the corner's "exact island" is a triviality.* **It is a triviality with a boundary**, and the boundary is the article's: three commuting directions is the rank, and every non-abelian configuration lies outside. **A corner that knows exactly where it stops being exact is worth more than one that is uniformly approximate.**

## The Caustic, and the Failure of the Two Equations Together

**Where the corner fails, both equations fail at once, and the failure is one event.**

**The phase equation's error is $\partial^{2}A/A$ and the transport's is the same order**, so a region where the amplitude's second derivative is comparable to the momentum is a region where neither equation is reliable. **That region is the caustic**, and the corner's rays cross there.

**The failure is not a singularity of the theory.** The field equations hold through a caustic; what fails is the parametrisation, and a different parametrisation — a sum of two WKB waves, or an Airy function near the turning point — repairs it. **So the corner's two equations are a chart of the solution space with a coordinate singularity**, exactly as the polar chart has one at level crossing.

**The two singularities are of the same kind, and the corpus should say so once.** The polar chart's degeneracy at $\rho_{k}=\rho_{l}$ and the corner's caustic are both places where a parametrisation loses rank, **and both are repaired by adding a second patch rather than by changing the theory.**

## Checks

1. With $\Xi=Ae^{iS}$ the real part of $D^{2}\Xi+\tfrac12\nabla V=0$ is $(\partial S)^{2}A=\tfrac12\nabla V+\partial^{2}A-g_{4}^{2}[A_{\imath},[A_{\imath},A]]$, and the imaginary part is $\partial\!\cdot\!(A^{2}\partial S)=2g_{4}[A_{\imath},\partial_{\imath}A]A$.
2. For $\Xi=c\,e^{iS}\mathbb 1$ all commutators vanish, so the exchange term is absent from both equations.
3. On the trace direction $V'(c)/c=\mu_{\Xi}+4\mu_{s}+2\Lambda_{4}c^{2}$, which is [the action article](the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase.html)'s $m^{2}_{\mathrm{eff}}$.
4. For $A_{\imath}=\varepsilon_{\imath}ae^{ik\cdot x}t_{a}$ one has $[A_{\imath},A_{\jmath}]=0$, so $\mathbb F=\mathrm{d}A$ and $k^{2}=0$ with $k\!\cdot\!\varepsilon=0$ is exact.
5. The Cartan has three generators, so at most three commuting directions superpose exactly; the rank of $\mathrm{SU}(4)$ is three.
6. The exchange is quadratic in the amplitude and independent of $\partial S$, so it is a coupling count and not a gradient count.
7. $\sigma_{\imath\jmath}F_{\imath\jmath}$ has dimension five: one $\sigma$ and one $F$, so it is excluded at dimension four.
8. $p^{2}=0$ with $u$ a two-component spinor gives one helicity per field, sixteen in all.

## Summary

**Each sector gives a Hamilton–Jacobi equation, a transport equation and a verdict on exactness.** The scalar's is exact on the trace direction because the identity commutes; the fermion's is exact given the ray; **the connection's is exact for a commuting wave and only leading order otherwise.**

**The dividing line is the commutator, not the coupling.** The exchange term is quadratic in the amplitude and carries no gradient, so the corner cannot suppress it — **which is why the corner's exact gauge sector is the commuting one, and why that sector is empty of self-interaction.**

**The fermion's conserved helicity is not the corner's.** It is the truncation's: the operator that would precess the spin is the Pauli term, dimension five, so the corner supplies the ray and the cut supplies the conservation.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A$, $S$ | the amplitude and the phase, $\Xi=Ae^{2\pi iS/h}$, with the action in units of $\frac{h}{2\pi}$ |
| $p_{\imath}$ | the momentum $\partial_{\imath}S$ |
| Wilson transport | $\partial_{\lambda}u=\tfrac{i}{2}g_{4}\gamma\!\cdot\!A\,u$, the fermion's amplitude transport |
| commuting wave | a connection along one generator or the Cartan, exact at any amplitude |
| caustic | the locus where $\partial^{2}A/A$ compares with $(\partial S)^{2}$ and both corner equations fail |
| $\sigma_{\imath\jmath}F_{\imath\jmath}$ | the Pauli term, dimension five, the operator that would precess the helicity |

## Further Reading

- [The Adiabatic Action Above $M_{\mathrm{VR}}$](the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase.html). The functional these equations come from.
- [WKB and Eikonal Above $M_{\mathrm{VR}}$](wkb-and-eikonal-above-m-c-the-adiabatic-corner-of-the-sixteen-scalars-and-the-helicity-that-does-not-precess.html). The corner as stated, with its products and refusals.
- [The Adiabatic Fluid Above $M_{\mathrm{VR}}$](the-adiabatic-fluid-above-m-c-potential-flow-one-vorticity-and-the-sound-speed-of-the-quartic.html). The same equations read as a flow.
- [The Derivative Cut Above $M_{\mathrm{VR}}$](the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html). Why the Pauli term is absent, and with it the precession.
- [The $\mathrm{SU}(4)$ Fluid Equations](su4-fluid-equations-from-the-primordial-action.html). The label chart with sixteen phases.
