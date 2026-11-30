# __The Adiabatic Fluid Above $M_{\mathrm{VR}}$: Potential Flow, One Vorticity and the Sound Speed of the Quartic__

----> <a href="../articles_physics_simplified/the-adiabatic-fluid-above-m-c-potential-flow-one-vorticity-and-the-sound-speed-of-the-quartic_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The $\mathrm{SU}(4)$ fluid article](su4-fluid-equations-from-the-primordial-action.html) insists that its velocity is *internal* — a $\mathfrak{u}(4)$-valued frame derivative on the fibre — and that the fluid therefore has no worldline and no material derivative. **What happens to that fluid in the adiabatic corner, where the field is one phase times one amplitude?**

**The answer.** The corner converts the velocity into a gradient on the base.

$$
\boxed{\;\vec v=\frac{\partial S}{m},\qquad \nabla\times\vec v=0,\qquad \oint_{\mathcal C}\vec v\!\cdot\!d\vec l=\frac{2\pi n}{m},\qquad c_{s}^{2}=V''(A)=\bigl(\mu_{\Xi}+4\mu_{s}\bigr)+6\Lambda_{4}A^{2}.\;}
$$

**Three statements, and the first two are the corner's gift.** The velocity is a gradient, so the phase's flow is **irrotational** and its circulation is quantised. **The third — the material derivative — is the trap this article springs**: $d/ds=\partial_{\imath}S\,\partial^{\imath}$ does exist in the corner, and the velocity it differentiates along is the *phase's* and not the frame's.

**The trade, stated before it is used, and it is a substitution of one object for another.** The parent's chart is exact and has no rays because its velocity is the frame's $\Omega$; the corner has rays because its velocity is a gradient on the base. **But a gradient on the base is a scalar's phase gradient and not the frame's derivative**, so what the corner supplies is a worldline for the condensate's phase — which is the free theory's — and not for the fifteen. **That is why the corner's new half is empty in the fluid's own variables**, and why the display it produces is a guidance equation wearing an Euler equation's name.

**What does not change, and it is the larger half.** The fifteen connections keep their vorticity, their transport and their exchange term. **The corner makes the condensate's flow irrotational and does not touch the vorticity**, so the two objects the parent separates stay separated — and in the corner they are separated maximally, one being a pure gradient and the other a dynamical two-form.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, sixteen real scalars, fifteen massless connections. **The units are those of $\frac{h}{2\pi}$**, and "adiabatic" here means *slowly varying* and carries no thermodynamic sense; the corpus's thermodynamic adiabaticity is a different word and appears in no display below.

**Position.** Third article of this category: [the action](the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase.html) writes the functional, [the field equations](the-adiabatic-field-equations-above-m-c-hamilton-jacobi-the-transport-equation-and-the-commuting-wave-that-is-exact.html) derive the corner, and this one reads it as a flow.

## The Velocity Becomes a Gradient

**The parent's velocity, and the corner's substitution.**

$$
\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}
\qquad\longrightarrow\qquad
\Omega_{\imath}\ \text{replaced by}\ i\,\partial_{\imath}S\,\mathbb 1\ \text{on the trace direction},
$$

**because on $\Xi=c\,e^{iS}\mathbb 1$ the frame is the phase's and the polar velocity is the phase's gradient.** The substitution is exact on that direction and approximate on the general matrix, **and it changes the object's type**: $\Omega$ is $\mathfrak{u}(4)$-valued and lives on the fibre, while $\partial S$ is a covector on the base.

**That change of type is the article's subject, and it is not bookkeeping.**

| | the parent | the corner |
|---|---|---|
| the velocity | internal, $\mathfrak{u}(4)$-valued, twelve physical directions | a gradient on the base, one direction per label |
| the material derivative | **does not exist** — there is no trajectory | exists for the phase, **not** for the frame |
| the condensate's vorticity | not derived from the velocity | **zero**, identically |
| the connection's vorticity | dynamical, sourced, transported | **unchanged** |
| the continuity equation | covariant, on shell | the transport equation, exact |
| sound speeds at the vacuum | two, from the Hessian | two, growing with the amplitude |

**The third row and the fourth are the pair that makes the chart coherent.** A fluid with a zero vorticity and a dynamical vorticity sounds contradictory and is not: **the zero is the condensate's and the dynamics is the connection's**, and the parent's rung mark is precisely that these are two objects and not one.

## Potential Flow, and the Circulation That Is Quantised

**The irrotationality, and its exact statement.**

$$
\vec v=\frac{\partial S}{m}
\quad\Longrightarrow\quad
\nabla\times\vec v=\frac{1}{m}\nabla\times\nabla S=0
$$

**for every single-valued $S$.** So the corner's condensate is **potential flow**: the velocity is a gradient, the flow has no local rotation, and every vortex line of the condensate sector is absent.

**The global statement is not zero and it is the interesting one.** Around a non-contractible loop the phase can return to itself up to $2\pi n$, so

$$
\oint\vec v\cdot d\vec l=\frac{2\pi n}{m},
\qquad n\in\mathbb{Z},
$$

**and the circulation is quantised.** The quantum is [the force-free fluid](the-fluid-equations-of-the-case-with-no-force-fifteen-passive-vorticities-one-decoupled-frame-and-fifteen-ordinary-continuities.html)'s, which states it as the topological invariant of the corner; **here it is derived from the phase's single-valuedness** and not assumed.

**Two statements that a reader will want to run together and must not.**

**The condensate's vorticity vanishes and the fluid's does not.** The fifteen connections keep $\mathbb F_{a,\imath\jmath}$, and its equation is unchanged by the corner because the corner substitutes only into the scalar's sector. **So the corner's fluid is potential in one object and rotational in the other**, and the two objects are the parent's two.

**Quantised circulation does not quantise the vorticity.** The $2\pi n$ is a property of a gradient; the connection's vorticity is not a gradient of anything, and its flux through a surface is not quantised in this chart. **The quantisation belongs to the condensate and the dynamics to the connections**, and a reader who transfers the quantum across has transferred it between two objects.

## The Material Derivative, and Why It Belongs to the Phase

**The derivative the parent could not write.**

$$
\frac{d}{ds}\equiv\partial_{\imath}S\,\partial^{\imath},
\qquad
\frac{d\vec v}{ds}=\bigl(\partial_{\imath}S\,\partial^{\imath}\bigr)\partial_{\jmath}S=\tfrac12\partial_{\jmath}\bigl((\partial S)^{2}\bigr),
$$

**so the acceleration is the gradient of the eikonal function's square, which is the gradient of the effective mass.** The corner's Euler equation is therefore

$$
\frac{d\vec v}{ds}=-\nabla m_{\mathrm{eff}}(A),
\qquad
m^{2}_{\mathrm{eff}}(A)=\frac{V'(A)}{A},
$$

**which is a force law in the ordinary sense**: a material derivative on the left and a gradient of a potential on the right. **The display is true and it is not the fluid's**, and the difference is the article's: the $d/ds$ is built from $\partial S$, so the trajectory it differentiates along is the condensate's, while the fifteen connections have no $d/ds$ at all, because their velocity $\Omega$ is not a gradient of anything.

**The consequence for the corpus's vocabulary is one sentence.** *Euler equation* is the right name for the display and the wrong name for the object: **it is the guidance equation of one scalar's phase**, which [the force-law article](the-primordial-force-law-and-the-two-wong-terms.html) writes at the exact level, and its geometric-optics limit is exactly what the display is. **So the corner does not pay the parent's debt**; it restates in the language of rays a force law the corpus already had.

**The cost is stated in the same breath.** The parent's exact chart has no $d/ds$ because it has no trajectory; the corner has both because it has assumed a phase. **A reader who wants an exact Euler equation and an exact material derivative is asking for a trajectory in a chart that has none**, and no amount of algebra supplies one.

**The sharper objection, and it is not the one about approximation.** *A force law that belongs to a scalar's phase is a force law of the empty half.* **Yes**: the corner's rays are the condensate's, and the condensate is the free theory's, so the display adds nothing the corpus did not have. **What the article records is that the debt is not payable in this currency**, and a reader who takes the display for the fluid's Euler equation has taken a substitution for a solution.

## The Sound Speed of the Quartic

**The pressure, the curvature and the speed.**

$$
p_{k}=\frac{\partial V}{\partial\rho_{k}},
\qquad
c_{s}^{2}\Big|_{\text{label }k}=\tfrac12\frac{\partial^{2}V}{\partial\rho_{k}^{2}},
$$

**so in the eigenvalue chart the sound speed is half the Hessian's eigenvalue** — the $\tfrac12$ is the label equation's — **and the corner's contribution is that it is evaluated at an amplitude and not at the vacuum.** In the canonically normalised amplitude the two coincide and $c_{s}^{2}=V''$, which is how [the corner](wkb-and-eikonal-above-m-c-the-adiabatic-corner-of-the-sixteen-scalars-and-the-helicity-that-does-not-precess.html) prints it. On the trace direction, in the canonically normalised trace amplitude,

$$
V(c)=\tfrac12\bigl(\mu_{\Xi}+4\mu_{s}\bigr)c^{2}+\tfrac12\Lambda_{4}c^{4},
\qquad
c_{s}^{2}(c)=\bigl(\mu_{\Xi}+4\mu_{s}\bigr)+6\Lambda_{4}c^{2}.
$$

**The quartic's contribution is $6\Lambda_{4}c^{2}$, and the six is a count of contractions and not a convention.** $V''$ of $\tfrac12\Lambda_{4}c^{4}$ is $6\Lambda_{4}c^{2}$; **a reader who reports $2\Lambda_{4}c^{2}$ has differentiated $\tfrac12\Lambda_{4}c^{4}$ twice as if it were quadratic**, and a reader who reports $3\Lambda_{4}c^{2}$ has used $\tfrac14\Lambda_{4}c^{4}$.

**Three properties of that formula, and each is a statement about the phase.**

**The speed never vanishes** for $\mu_{\Xi}>0$ and $\Lambda_{4}>0$, so the corner has no soft point on the trace direction. **A vanishing sound speed would be a phase transition**, and the symmetric phase's is at $\mu_{\Xi}=0$, which is the boundary [the potential article](the-primordial-potential-one-symmetric-minimum-above-m-c.html) identifies.

**The speed grows with the square of the amplitude**, so the corner's fluid is stiffer where the field is larger. **That is the opposite of a gas**, whose speed falls with density, and it is the signature of a quartic: the medium is its own pressure.

**At the vacuum the quartic contributes nothing**, and this is the same statement [the tree-level fluid](the-tree-level-fluid-above-m-c-vorticity-without-velocity-two-pressures-and-the-exchange-that-stays.html) makes: the Hessian at $\rho=0$ is two blocks and the quartics are of degree four. **So the corner's speed reduces to the tree-level one at zero amplitude**, which is the check that the two articles are the same formula in two limits.

**The two speeds and not four.** Above $M_{\mathrm{VR}}$ the labels are degenerate at the vacuum, so the trace direction and the fifteen traceless directions are the two eigenspaces; **the corner does not change that count**, it only evaluates the curvature away from the origin. **A reader who wants four speeds must go below $M_{\mathrm{VR}}$**, where the labels split and the parent's $4\times4$ Hessian has three distinct eigenvalues and one mixing angle.

## The Continuity, and the Exchange That Is Still There

**The transport equation, in fluid variables.**

$$
\partial\!\cdot\!\bigl(A^{2}\partial S\bigr)=0
\qquad\Longleftrightarrow\qquad
\partial\!\cdot\!\bigl(\rho\,\vec v\bigr)=0,
\qquad
\rho=A^{2},
$$

**which is the continuity equation of a compressible flow with no source.** The corner's flow is compressible — the density is the amplitude squared and it varies along the ray — **and it is source-free, so the corner's continuity is an ordinary conservation law.**

**That is a reversal with respect to the parent, and the article must state it precisely.** The parent's continuity is covariant and its ordinary version fails by the exchange; **the corner's continuity is the scalar sector's transport**, and the scalar's current is the phase's own. **The connection's current still fails ordinarily**, because the connection's equation is untouched — **so the corner's fluid has two currents, one conserved ordinarily and one not.**

| current | ordinary conservation? | why |
|---|---|---|
| the condensate's, $\rho\vec v$ | **yes** | it is a gradient's flux |
| the fifteen, $j_{a,\imath}$ | **no** | the exchange $-g_{4}f_{abc}A_{b}j_{c}$ |

**The two rows are the parent's rung mark in the corner's variables**, and the corner separates them more sharply than the parent can: **one is exactly conserved and the other exactly fails**, and neither statement is approximate.

**The baroclinic torque vanishes, and in the corner the reason is one line.** The potential is a function of the labels only, so $\nabla p$ is parallel to $\nabla\rho$ label by label, **so the flow cannot generate vorticity from a pressure gradient.** With the vorticity already zero in the condensate sector, the statement is doubly true there; **and it says nothing about the connections' vorticity, which is not generated by a pressure gradient either — it is sourced by the current.**

## Checks

1. $\vec v=\partial S/m$ gives $\nabla\times\vec v=0$ for single-valued $S$, and $\oint\vec v\cdot d\vec l=2\pi n/m$ around a non-contractible loop.
2. $d\vec v/ds=(\partial S\!\cdot\!\partial)\partial S=\tfrac12\nabla((\partial S)^{2})$, which with $(\partial S)^{2}=m^{2}_{\mathrm{eff}}$ is the phase's force law.
3. $V(c)=\tfrac12(\mu_{\Xi}+4\mu_{s})c^{2}+\tfrac12\Lambda_{4}c^{4}$ gives $V'(c)/c=\mu_{\Xi}+4\mu_{s}+2\Lambda_{4}c^{2}$ and $V''(c)=\mu_{\Xi}+4\mu_{s}+6\Lambda_{4}c^{2}$.
4. At $c=0$ the speed is $\mu_{\Xi}+4\mu_{s}$ on the trace and $\mu_{\Xi}$ on the traceless block, which is the tree-level Hessian halved.
5. The transport $\partial\!\cdot\!(A^{2}\partial S)=0$ is exact and needs no approximation.
6. The fifteen currents fail ordinarily by one term, $-g_{4}f_{abc}A_{b}j_{c}$, which the corner does not touch.
7. The quartic's contribution to the sound speed is $6\Lambda_{4}c^{2}$ for the potential $\tfrac12\Lambda_{4}c^{4}$.

## Summary

**The corner converts the fluid's internal velocity into a gradient on the base, and the conversion substitutes one object for another.** Potential flow and quantised circulation are exact statements about the phase; **the material derivative and the ordinary Euler equation belong to the phase and not to the fifteen**, which is why the corner's genuinely new half is empty here as it is everywhere else in this category.

**The condensate's vorticity is zero and the connection's is not.** One is a gradient, the other a dynamical two-form, and the corner separates them maximally without confusing them; **the circulation's quantum $2\pi n$ belongs to the first and not to the second.**

**The quartic's sound speed is $\mu_{\Xi}+4\mu_{s}+6\Lambda_{4}c^{2}$ on the trace direction**, it never vanishes in the symmetric phase, and it reduces to the tree-level value at zero amplitude — the two articles are one formula in two limits.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\vec v=\partial S/m$ | the corner's velocity, a gradient on the base |
| $d/ds=\partial_{\imath}S\,\partial^{\imath}$ | the material derivative the exact chart does not have |
| $2\pi n/m$ | the quantised circulation of the condensate's potential flow |
| $c_{s}^{2}$ | the sound speed: half the label Hessian's eigenvalue, and $V''$ in the canonical amplitude |
| $\rho=A^{2}$ | the corner's density, the amplitude squared |
| baroclinic torque | $\nabla\rho\times\nabla p$, zero because $V$ depends on the labels alone |

## Further Reading

- [The $\mathrm{SU}(4)$ Fluid Equations from the Primordial Action](su4-fluid-equations-from-the-primordial-action.html). The exact chart, its internal velocity and its missing material derivative.
- [The Adiabatic Action Above $M_{\mathrm{VR}}$](the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase.html). The eikonal functional this flow is the gradient of.
- [The Adiabatic Field Equations Above $M_{\mathrm{VR}}$](the-adiabatic-field-equations-above-m-c-hamilton-jacobi-the-transport-equation-and-the-commuting-wave-that-is-exact.html). The equations whose real part is this Hamilton–Jacobi equation.
- [The Tree-Level Fluid Above $M_{\mathrm{VR}}$](the-tree-level-fluid-above-m-c-vorticity-without-velocity-two-pressures-and-the-exchange-that-stays.html). The same Hessian at zero amplitude.
- [WKB and Eikonal Above $M_{\mathrm{VR}}$](wkb-and-eikonal-above-m-c-the-adiabatic-corner-of-the-sixteen-scalars-and-the-helicity-that-does-not-precess.html). The corner's own statement.
- [Five Steps from a Lagrangian to Fluid Equations](five-steps-from-a-lagrangian-to-fluid-equations.html). The test a fluid equation has to pass.
