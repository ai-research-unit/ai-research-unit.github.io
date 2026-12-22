# __The Electrodynamic Fluid: Three Carrier Charts, the Common Connection, and the Multi-Fluid Rule__

----> <a href="../articles_physics_simplified/the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Throughout, the boost factor $\tilde U_{\Psi,\mathrm b}$ is the rotor of the rapidity $\theta_{\mathrm{rap}}$, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$, with $\vec u_{\mathrm{rap}}$ its direction.

## Introduction

**The question.** A charged fluid can be written with a density and a velocity, with comoving labels, or with an
amplitude and a phase. Are these three descriptions of one object or three models? And when the category's content is
nine charged species rather than one, does the fluid multiply into nine independent fluids, or is there a rule that
keeps them one system?

**The claim.** One charged fluid has three equivalent descriptions: the Eulerian chart of density and velocity, the
Lagrangian chart of comoving labels, and the polar chart of amplitude and phase. The three are one fluid, and the
gauge field enters the polar chart as the shift of the phase gradient. Several species obey one rule: one flow each,
one common field, one neutrality constraint.

**The answer.**

$$
\boxed{\;
v_{\imath}=\frac{1}{m}\bigl(\partial_{\imath}\varsigma-e A_{\imath}\bigr),
\qquad
j_{\imath}=e\,\tilde{Ξ}^{\natural}\tilde{Ξ}\,v_{\imath},
\qquad
\partial_{\imath} j_{\imath}=0,
\qquad
m v_{\jmath}\partial_{\jmath} v_{\imath}=e F_{\imath\jmath}v_{\jmath}-\partial_{\imath}\mathfrak{p}
\;}
$$

with $\varsigma$ the phase and $\mathfrak{p}$ the pressure's contribution, defined by
$\partial_{\imath}\mathfrak{p}=(1/n)\partial_{\imath} p$ so that the box and the Euler equation below carry the same symbol.

**What it does not do.** It does not derive the fluid from the action — [Five Steps from a Lagrangian to Fluid Equations](five-steps-from-a-lagrangian-to-fluid-equations.html)
does — and it does not take the non-relativistic limit, which is another category's. It states the abelian fluid and
its rule.

**Standing.** The conventions are those of *Algebra and Element Conventions*: the metric is $\delta_{\imath\jmath}$
with four $+1$, the weight is $\varepsilon=(1,-1,-1,-1)$, the measure is $\mathrm d^4r_\Phi$ with the time slot carrying no factor, the charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$), and $h$ enters only through the phase
$\varsigma$ counted in units of $h$. The velocity is dimensionless, so $v_{\imath} v_{\imath}=1$ on shell for the
scalar's central class.

## The Three Charts

The fluid slot's content is a table before it is an equation: each chart is a choice of variables, and each choice
makes one identity trivial.

| chart | the variables | what it is good for | what it makes trivial |
|---|---|---|---|
| Eulerian | $n$, $\vec v$, $p$ | the conservation laws and the shocks | continuity is a divergence |
| Lagrangian | comoving labels $X_{i}$ | the trajectories and the vorticity | the acceleration is a material derivative |
| polar | amplitude $\sqrt{n}$, phase $\varsigma$ | the gauge coupling and the quantum limit | minimal coupling is a shift |

**Why three and not one.** The three are the same fluid read with different variables, and each makes one statement
simple. The Eulerian chart makes the continuity equation a divergence; the Lagrangian chart makes the acceleration a
material derivative; the polar chart makes the minimal coupling a shift. A reader who has only one chart will mistake
the simplicity of one identity for the content of the fluid.

**The map between them.** The Eulerian density is the polar amplitude squared,

$$
n=\tilde{Ξ}^{\natural}\tilde{Ξ} ,
$$

so the amplitude is $\sqrt{n}$ and the density is a modulus, not a signed quantity. The Eulerian velocity is the polar
phase's gradient shifted by the connection,
$\vec v=(\nabla\varsigma-e\vec A)/m$; and the Lagrangian labels are the integral curves of the velocity,
$\mathrm dX_{i}/\mathrm dt=v_{i}$. The map is a change of variables and not a physical statement, and the article uses
whichever chart makes the identity visible.

**Why the amplitude carries the density.** In the polar word $\tilde{Ξ}=\sqrt{n}\,U$ the modulus is $\sqrt{n}$ and the unit
element $U$ carries the phase. Squaring the modulus gives the number density; the phase drops out of the product
$\tilde{Ξ}^{\natural}\tilde{Ξ}$ because $U^{\natural}U=1$. That is the algebraic reason the density is phase-blind and the reason
the charge density can be written before any current is defined.

**The labels and the flow.** A Lagrangian label is constant along a trajectory, $v_{\imath}\partial_{\imath} X_{i}=0$, and the
map $X_{i}\mapsto x_{i}$ is invertible as long as the flow has no caustic. The invertibility is the chart's only
regularity assumption, and it fails exactly where two streamlines meet — a shock in the Eulerian chart is a fold in the
Lagrangian one. Nothing in the physics changes at the fold; the chart does.

## The Connection

The polar chart writes the field as

$$
\tilde{Ξ}=\sqrt{n}\,e^{2\pi i\varsigma},
$$

and the covariant derivative becomes

$$
D_{\imath}\tilde{Ξ}=e^{2\pi i\varsigma}\Bigl(\partial_{\imath}\sqrt{n}
+2\pi i\bigl(\partial_{\imath}\varsigma-e A_{\imath}\bigr)\sqrt{n}\Bigr).
$$

The combination $\partial_{\imath}\varsigma-e A_{\imath}$ is the gauge-invariant momentum, and the velocity is it divided by
the mass. The connection is what makes the velocity gauge invariant: a gauge transformation shifts $\varsigma$ and
$A_{\imath}$ by the same amount, and the difference does not move.

**The gauge transformation, written out.** Take $\varsigma\mapsto\varsigma+e\chi$ and
$A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\chi$. Then

$$
\partial_{\imath}(\varsigma+e\chi)-e(A_{\imath}+\partial_{\imath}\chi)
=\partial_{\imath}\varsigma-e A_{\imath} ,
$$

so the mechanical momentum is invariant and the phase alone is not. The phase's gauge-invariant content is its gradient
modulo the connection; a closed loop encloses a winding of $2\pi$ per flux quantum $h/e$, which is
the flux quantum $1/e$ for the electron.

**Why the phase is the potential.** The phase's gradient is the velocity's potential, and the connection's presence is
the statement that the velocity is a *mechanical* momentum and not a canonical one. The distinction is the whole
content of the minimal coupling in the fluid language: the canonical momentum is $\partial\varsigma$, the mechanical
momentum is $\partial\varsigma-e A$, and only the second is the velocity.

**The stationary states.** A stationary state has $\partial_0\varsigma=\mu$, the chemical potential, and the velocity
is $\vec v=(\nabla\varsigma-e\vec A)/m$. The London equation is this line with the phase frozen,
$\vec j=-(e^{2}n/m)\vec A$, and the Meissner effect is the resulting screening. Taking the curl gives
$\nabla\times\vec j=-(e^{2}n/m)\vec B$, and Ampere's law turns that into
$\nabla^{2}\vec B=(4\pi e^{2}n/m)\vec B$, whose decay length is $\lambda=1/\omega_p$. At the copper density
$n=5.652\times10^{-75}$ the plasma frequency is $\omega_p=2.216\times10^{-27}$, so
$\lambda=4.443\times10^{26}$.

**The quantum term's place.** The amplitude's gradient is not in the velocity; it enters the pressure-like term
$-(1/(2\pi))^{2}(\nabla^{2}\sqrt{n})/(2m\sqrt{n})$, the quantum potential. The connection does not reach it, because the
connection is a shift of the phase and the quantum term is built from the modulus. That separation is why the charged
scalar's guidance is the free guidance with the mechanical momentum substituted, and it is the fluid's version of the
statement that minimal coupling shifts one slot and spares the others.


## What the Connection Can Reach: Four Brackets and Four Types

**The question the scalar paragraph leaves open.** §*The Connection* says that minimal coupling "shifts one slot and spares the others", and for the scalar chart that is one sentence: the connection moves the phase and leaves the modulus. The spin-half chart has four slots, not two, and the sentence becomes a **theorem with a reach** — which of the four the connection can write in, and why no choice of the coupling's size or shape changes the answer.

**The decomposition.** Divide the covariant derivative of the spin-half word $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ by the word. Every slot contributes one term, and every term lands in one of four brackets:

$$
\tilde\Xi^{-1}\tilde\nabla_{\imath}\tilde\Xi
=\underbrace{\tfrac12\partial_{\imath}\ln\varrho^{2}}_{\text{real central}}
+\underbrace{i\partial_{\imath}\theta_{\mathrm{pha}}}_{\text{central imaginary}}
+\underbrace{\tilde u_{\mathrm r}^{-1}\bigl(\tilde U_{\Psi,\mathrm b}^{-1}\partial_{\imath}\tilde U_{\Psi,\mathrm b}\bigr)\tilde u_{\mathrm r}}_{\text{Hermitian}}
+\underbrace{\tilde u_{\mathrm r}^{-1}\partial_{\imath}\tilde u_{\mathrm r}}_{\text{real vector part}} .
$$

**The four types are irreducible, and central multiplication preserves type.** The four brackets are the four types of an element: real central scalar, central imaginary, Hermitian, real vector part. Minimal coupling adds $2\pi ie\tilde A_\Phi$ — central imaginary in the temporal slot, Hermitian in the spatial ones — and a central element is a combination of the first two types. Multiplication by it maps each bracket into a bracket of the **same** type. So:

| bracket | type | can the connection reach it? | what it carries |
|---|---|---|---|
| $\tfrac12\partial_{\imath}\ln\varrho^{2}$ | real central | no | the density |
| $i\partial_{\imath}\theta_{\mathrm{pha}}$ | central imaginary | yes — the temporal slot | the momentum |
| boost | Hermitian | yes — the spatial slots | the rapidity and the axis |
| rotor | real vector part | **no** | **the spin direction** |

**The reach of a coupling is fixed by types, not by its magnitude**, and this is the general form of the scalar chart's remark: the scalar has two brackets and the connection reaches one; the spin-half chart has four and it reaches two; the vector chart's scale bracket is a real central scalar, which the connection reaches in the temporal slot only through the phase. **A central connection can move exactly the brackets whose type it can supply, and it can supply two of the four.**

**The spin-half reading, which is the row's content.** Because the rotor's bracket is closed to a central connection:

- **The charge adds a force and no direct torque.** The momentum balance gains $-eF_{\imath\jmath}J_{\jmath}$; a torque would have to be a term in the rotor bracket, and there is none. In the polar chart the magnetic moment is **not** a rotor rotation.
- **The spin direction is coupling-blind.** A central multiplication cannot reach inside $\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ to change one factor and not the other, so the spin's kinematics — its direction as a function of the rotor alone — survives the coupling intact. This is stronger than "the coupling is small": it holds at every order and every field strength.
- **Every observed precession is a composition.** The field curves the boost and the spin is transported by the boost; what the laboratory calls precession is the rotor's own rate composed with the frame's transport — Thomas precession — and not a torque applied to the spin.
- **No abelian coupling closes the spin-half chart.** If the missing closure were about the brackets the connection reaches, a longer equation might supply it; it is about the rotor's transport, and **a longer equation in the reachable brackets cannot constrain the unreachable ones.** The coupling adds no fifth bracket.

**What is added, and why the additions are visible as additions.** Spin precession in a field is real, and it enters as the BMT transport and as the anomalous moment. Both are **non-central** insertions — that is exactly why they can write in the rotor bracket where minimal coupling cannot. **A term in the rotor bracket is a statement that the coupling is not minimal**, and the structure of the chart makes that the definition rather than a diagnosis.

**The multi-fluid rule is unaffected.** The three carriers share one connection, and the connection's reach is the same in all three charts: phase and boost. That is why one density and one flow per carrier couple through the same $A_{\imath}$, and why the rotor is untouched in every chart at once — the multi-fluid rule is a statement about the shared connection, and the type count is what makes the sharing exact.

## The Equations

**The continuity equation.** $\partial_{\imath} j_{\imath}=0$ with $j_{\imath}=e n v_{\imath}$. It is the current conservation, and
it is the Noether identity of the local phase. Varying the polar Lagrangian
$\mathcal L=-(1/(2\pi))n(\partial_0\varsigma-e A_0)-n(\nabla\varsigma-e\vec A)^{2}/(2m)-nV(n)$ with respect to
$\varsigma$ gives $\partial_0 n+\nabla\cdot(n\vec v)=0$; the covariant form is the display.

**The Euler equation.** The material derivative of the velocity is the Lorentz force plus the pressure's gradient:

$$
m v_{\jmath}\partial_{\jmath} v_{\imath}=e F_{\imath\jmath}v_{\jmath}-\frac{1}{n}\partial_{\imath} p .
$$

The first term is the Lorentz force density per charge, and the second is the pressure's. The equation is the
conservation of the stress tensor's projection along the flow. Write the perfect fluid's stress as
$T_{\imath\jmath}=(\epsilon+p)v_{\imath} v_{\jmath}-p\,\delta_{\imath\jmath}$ and impose
$\partial_{\imath} T_{\imath\jmath}=e F_{\jmath\rho}j_\rho$; projecting transverse to $v$,

$$
(\epsilon+p)v_{\imath}\partial_{\imath} v_{\jmath}
=\bigl(\delta_{\jmath\rho}-v_{\jmath} v_\rho\bigr)\bigl(e nF_{\rho\sigma}v_\sigma-\partial_\rho p\bigr),
$$

and for cold matter $\epsilon=mn$, $p=0$, the division by $n$ returns the display. The projector is why only the
transverse pressure gradient accelerates: the longitudinal part is absorbed into the enthalpy, and that absorption is
the definition of $\mathfrak{p}$.

**The Maxwell equation.** $\partial_{\imath} F_{\imath\jmath}=4\pi j_{\jmath}$ with the fluid's current as the source, in the unrationalized convention $\epsilon_0=1$ where $e^{2}=\alpha_u=1/861.023$ and the Coulomb potential is $e/r$. The fluid and the field are one system: the field moves the fluid and the fluid sources the field. The plasma frequency below therefore carries the explicit $4\pi$.

**The four equations, side by side.**

| equation | the display | what it states | the limit that flattens it |
|---|---|---|---|
| continuity | $\partial_{\imath} j_{\imath}=0$ | number conservation | incompressible: $\nabla\cdot\vec v=0$ |
| Euler | $m v\cdot\partial v=e F\cdot v-\partial\mathfrak{p}$ | momentum balance along the flow | neutral: $q=0$, Bernoulli |
| Maxwell | $\partial_{\imath} F_{\imath\jmath}=j_{\jmath}$ | the field is sourced by the fluid | vacuum: $j=0$, free waves |
| state | $p=p(n,\epsilon)$ | the closure | dust: $p=0$ |

**The vorticity, and what the field does to it.** Take the curl of the Euler equation in the Eulerian chart:

$$
\partial_0\vec\omega-\nabla\times(\vec v\times\vec\omega)
=-\frac{e}{m}\partial_0\vec B+\frac{e}{m}\nabla\times(\vec v\times\vec B)
+\frac{\nabla n\times\nabla p}{mn^{2}},
$$

using Faraday's law $\nabla\times\vec E=-\partial_0\vec B$ and
$\nabla\times(\nabla p/n)=(\nabla n\times\nabla p)/n^{2}$. Moving the magnetic terms to the left gives

$$
\partial_0\vec\omega_c-\nabla\times(\vec v\times\vec\omega_c)
=\frac{\nabla n\times\nabla p}{mn^{2}},
\qquad
\vec\omega_c=\vec\omega+\frac{e}{m}\vec B .
$$

For barotropic flow the right side vanishes, and $\vec\omega_c$ is frozen into the flow: its flux through a material
loop is constant. The field does not create vorticity; it adds a piece to the conserved circulation. That is Kelvin's
theorem with the canonical momentum in place of the mechanical one.

**The sound speed.** For a degenerate electron gas $p=\frac15nmv_F^{2}$ and $\epsilon=nm$, so
$c_s^{2}=\mathrm dp/\mathrm d\epsilon=v_F^{2}/3$. At the copper density $v_F=5.237\times10^{-3}$
gives $c_s=3.035\times10^{-3}$. The factor $\frac13$ is the same tracelessness that gives the photon
gas $p=\epsilon/3$; a non-relativistic gas trades it for $\frac53$ in $p(n)$ and recovers $\frac13$ only at $v_F\to1$.

**The two-fluid limit.** Below a critical temperature a charged condensate and a normal component coexist, and the
condensate's phase is rigid while the normal component's is not. The model is the superconductivity's, and it is a
particular case of this article's rule with two species and one of them condensed. The corpus's *two-fluid model*
articles are a different object — two *fields*, not two phases of one — and the naming collision is worth stating.
[The Two-Fluid Model](the-two-fluid-model-in-biquaternionic-form.html) is the other object.

## The Multi-Fluid Rule

The category's content is several charged species, so the fluid is several fluids.

**One flow each.** Each species $f$ has its density $n_f$ and its velocity $v_{f\imath}$, and its current is
$j_{f\imath}=e Q_fn_fv_{f\imath}$. The species do not share a velocity: an electron and an ion at the same point have
different velocities, and the difference is a current even when the total charge density vanishes.

**One common field.** Every species couples to the same $A_{\imath}$ with its own charge, so the field's source is the sum
$\sum_fj_{f\imath}$ and the Lorentz force on each species is its own charge times the same field. The common field is what
couples the flows; without it the multi-fluid would be several independent fluids.

**One neutrality constraint.** The total charge density vanishes at the scales the fluid describes,
$\sum_fQ_fn_f=0$, or the field is sourced and the system is not neutral. The constraint is what makes the plasma's
longitudinal mode gapped and the photon massive inside the medium.

**The rule in one line.** Several flows, one field, one constraint. The rule is the content's, and it is the reason
the category's fluid is a multi-fluid and not a single one.

**The plasma frequency, derived from the rule.** Displace species $f$ by $\xi_f$; its equation is
$m_f\ddot\xi_f=Q_fe\vec E$, and its charge density changes by $\delta\rho_f=-e Q_fn_f\nabla\cdot\xi_f$.
Poisson's law $\nabla\cdot\vec E=\sum_f\delta\rho_f$, differentiated twice in time, gives

$$
\nabla\cdot\ddot{\vec E}
=-\sum_f\frac{e^{2}Q_f^{2}n_f}{m_f}\nabla\cdot\vec E
\qquad\Longrightarrow\qquad
\omega_p^{2}=\sum_f\frac{4\pi e^{2}Q_f^{2}n_f}{m_f},
$$

which is the rule's quantitative content: the frequencies add in quadrature, one term per flow. For copper with
$n=5.652\times10^{-75}$ the electron term alone gives $\omega_p=2.216\times10^{-27}$, that
is $3.529\times10^{-28}$ as a frequency; the proton term is smaller by $\sqrt{m_e/m_p}=1/42.9$, so it contributes
$5.135\times10^{-29}$.

| species | $n$ | $Q_f$ | $m_f$ | $\omega_p/2\pi$ |
|---|---|---|---|---|
| electron | $5.652\times10^{-75}$ | $-1$ | $m_e$ | $3.527\times10^{-28}$ |
| proton | $5.652\times10^{-75}$ | $+1$ | $1836\,m_e$ | $1.312\times10^{-30}$ |

**The neutrality and the screening length.** The constraint $\sum_fQ_fn_f=0$ is exact on scales longer than the Debye
length, $\lambda_D=\sqrt{T/(4\pi ne^{2})}$, which for $T=2.816\times10^{-29}$ and
$n=6.650\times10^{-84}$ is $1.703\times10^{28}$. Below that scale the constraint is violated by thermal
fluctuations and the multi-fluid description must keep the field's longitudinal mode.

**The single-carrier limit.** When one species dominates — the electron gas in a metal, the electron-positron plasma
at high temperature — the rule reduces to one flow and the constraint is the background's. The limit is stated so
that the reader knows which of the two descriptions a given article uses. In that limit the plasma frequency is the
single term above, the Debye length is the single-species one, and the neutrality constraint becomes the statement that
the background's charge cancels the carrier's.

## What It Is Not

It is not the non-relativistic limit. The non-relativistic fluid is another category's, and its equations are this
article's expanded in $v$ with the spin added. The expansion changes the mass shell from $v_{\imath} v_{\imath}=1$ to
$E=m+p^{2}/2m$ and turns the Lorentz force into its electric and magnetic pieces; it does not change the chart
structure.

It is not a derivation. The derivation is [Five Steps from a Lagrangian to Fluid Equations](five-steps-from-a-lagrangian-to-fluid-equations.html),
which turns the polar action into the continuity and Euler equations for any field. This article states the abelian
case and its rule.

It is not the superfluid's two-fluid model. The names collide, the objects do not: the superfluid's two components are
two phases of one field, and the corpus's two-fluid model is two fields.

## Checks

1. The charts. Three, one fluid: Eulerian, Lagrangian, polar.
2. The density. $n=\tilde{Ξ}^{\natural}\tilde{Ξ}$; the amplitude is $\sqrt{n}$.
3. The velocity. $(\partial\varsigma-e A)/m$, gauge invariant under $\varsigma\mapsto\varsigma+e\chi$.
4. The current. $j_{\imath}=e nv_{\imath}$, conserved by the phase's Noether identity.
5. The copper density. $n=5.652\times10^{-75}$, $e n=1.924\times10^{-76}$.
6. The copper current. $v=3.336\times10^{-12}$ gives $j=6.417\times10^{-88}$.
7. The Euler equation. Lorentz force plus $(1/n)\partial p$; the transverse projector supplies the acceleration.
8. The vorticity. $\vec\omega+(e/m)\vec B$ is frozen; Faraday's law cancels the field's curl.
9. The sound speed. $c_s=v_F/\sqrt{3}=3.035\times10^{-3}$ at copper density.
10. The plasma frequency. $\omega_p^{2}=\sum 4\pi e^{2}Q_f^{2}n_f/m_f$; copper gives $2.216\times10^{-27}$.
11. The photon energy. $\omega_p=2.216\times10^{-27}$ is $3.529\times10^{-28}$ as a frequency.
12. The London depth. $\lambda=1/\omega_p=4.443\times10^{26}$.
13. The Debye length. $1.703\times10^{28}$ at $T=2.816\times10^{-29}$, $n=6.650\times10^{-84}$.
14. The neutrality. $\sum_fQ_fn_f=0$; the multi-fluid rule is one flow each, one field, one constraint.

## Summary

One charged fluid, three charts: Eulerian, Lagrangian and polar. The polar chart makes the gauge coupling a shift of
the phase gradient, and the velocity is the gauge-invariant combination. The density is the amplitude squared, and the
phase's gradient modulo the connection is the mechanical momentum.

The equations are continuity, Euler with the Lorentz force, and Maxwell with the fluid's current. Several species obey
one rule: one flow each, one common field, one neutrality constraint. The plasma frequency is the sum of the species'
terms in quadrature; the London depth and the Debye length are the two screening scales the rule produces. The
single-carrier limit is stated, and the two-fluid model of superconductivity is distinguished from the corpus's
two-field model.

## Summary of Notation

| symbol | meaning |
|---|---|
| $n$ | the number density, $\tilde{Ξ}^{\natural}\tilde{Ξ}$ |
| $v_{\imath}$ | the fluid velocity, dimensionless in these units |
| $\varsigma$ | the phase, the velocity's potential |
| $j_{\imath}$ | the current, $e nv_{\imath}$ |
| $\mathfrak{p}$ | the pressure per unit number density, $\partial_{\imath}\mathfrak{p}=(1/n)\partial_{\imath} p$ |
| $F_{\imath\jmath}$ | the field strength |
| $\omega_p$ | the plasma frequency |

## Further Reading

- [Five Steps from a Lagrangian to Fluid Equations](five-steps-from-a-lagrangian-to-fluid-equations.html). The derivation this article instantiates.
- [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html). The general fluid picture.
- [The Non-Uniqueness of the Spin-Half Fluid](the-non-uniqueness-of-the-spin-half-fluid.html). Why the spin fluid is not unique.
- [Charged Schrödinger Fluid Equations](charged-schrodinger-fluid-equations-from-the-polar-action.html). The non-relativistic charged case.
- [The Current Algebra of Electrodynamics](the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.html). The algebra the fluid's charges obey.
- [The Two-Fluid Model](the-two-fluid-model-in-biquaternionic-form.html). The other object with the same name.
- [The Local Entropy Current](the-local-entropy-current.html). The thermodynamic side of the fluid.
