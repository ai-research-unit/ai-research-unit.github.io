# __The Galilean Limit of a Dirac Field Is the Lévy-Leblond Field__

----> <a href="../articles_physics_simplified/the-galilean-limit-of-a-dirac-field-is-the-levy-leblond-field_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The non-relativistic limit of the Dirac equation is usually said to be the Schrödinger equation.
The saying is wrong in a way that matters: $v\to0$ of the free Dirac equation gives a **four-component** equation
first order in space and in time, and the two-component Schrödinger equation needs the small component eliminated
first. What is the object the corner actually produces?

**The claim.** The Galilean limit of a free Dirac field is the Lévy-Leblond field: four components, first order in
space and time, with the small component fixed algebraically rather than dynamically. The corner's own content is
that the non-relativistic limit of a spin-$\tfrac12$ carrier is not the Schrödinger equation, and the difference is a
factor of two in the component count.

**The answer.**

$$
\boxed{\;\text{Dirac}:4\ \text{components}\ \xrightarrow{\ v\to0\ }\
\text{Lévy–Leblond}:4\ \text{components}\ \xrightarrow{\ \text{eliminate}\ \chi\ }\
\text{Schrödinger}:2\ \text{components}.\;}
$$

**The four parts.** (1) The corner is $v\to0$; the coordinate is the carrier's speed. (2) The term it exploits is
the small component of the Dirac spinor, which stops being dynamical and becomes the algebraic image of the large
one; the term it deletes is the antiparticle's kinetic structure above the rest energy. (3) The number it prints is a
counting: four components in, four out, two after the elimination, so the factor is $2$. (4) What it refuses is the
identification of the corner with the Schrödinger equation.

**Standing.** The carrier is one of the twelve Dirac fields, mass $m_f$. The Dirac spinor has four complex
components; the Schrödinger field has two; the Lévy–Leblond field has four and a first-order equation. The rest
energy $m_f$ is removed by a phase redefinition, and the phase's frequency is $2\pi m_f$.

## Fields, Representations and Admissible Terms

The representations decide the component count, and the corner does not change the count.

**The Dirac representation.** Four complex components, transforming in the $(1/2,0)\oplus(0,1/2)$ representation of
the Lorentz group. The mass couples the two Weyl halves; without it the representation splits. The equation is first
order in space and time, and that is what makes the limit subtle: there is no second-order equation to reduce.

**The Galilean representation.** The Galilean group's spin-$\tfrac12$ representation is two-dimensional, and the
natural first-order equation built on it is not two-dimensional: the Galilean Clifford algebra needs four matrices to
close, so the smallest first-order equation is four-component. That is the Lévy–Leblond field, and its existence is a
statement about the algebra, not about the physics.

**Why the count does not drop.** A limit of an equation cannot change the dimension of the space the equation acts
on unless the limit is singular. Here it is not: the four components survive, one of them becomes algebraic, and the
equation stays first order. The reduction to two components is a further step — the elimination of the algebraic
component — and the step is not part of $v\to0$.

**The factor of two.** The eliminated pair is the small component. In the Dirac theory it is the antiparticle's
large component; in the Galilean theory it is an auxiliary field with no dynamics. Either way it is two components,
and the factor between the corner's output and Schrödinger's input is exactly two.

## The Solutions

The solutions show the algebra at work, and the dispersion is the cleanest place to see it.

**The plane waves.** Write the Dirac spinor as $\tilde{Ξ}=e^{-2\pi imt}(\tilde{Ξ}_{\mathrm{sp,up}},\chi)$ and insert it into the free
equation. The time derivative of $\chi$ is of order $v^{2}$ relative to the mass term, so at leading order

$$
\chi=\frac{\boldsymbol\sigma\cdot\mathbf p}{2m}\tilde{Ξ}_{\mathrm{sp,up}} ,
$$

an algebraic relation. Substituting back gives the Schrödinger equation for $\tilde{Ξ}_{\mathrm{sp,up}}$,

$$
\frac{i}{2\pi}\frac{\partial\tilde{Ξ}_{\mathrm{sp,up}}}{\partial t}=-\frac{1}{8\pi^{2}m}\nabla^{2}\tilde{Ξ}_{\mathrm{sp,up}} ,
$$

and the constraint for $\chi$. The two together are four components and a first-order system.

**The dispersion.** The Lévy–Leblond equation's positive-energy branch has

$$
E-m=\frac{p^{2}}{2m}
$$

exactly, with no $p^{4}$ correction: the corrections live in the eliminated component and in the terms the limit
dropped. So the corner's dispersion is the non-relativistic one, and the tower of [the Foldy–Wouthuysen
article](../articles_physics/foldy-wouthuysen-without-a-field-the-four-terms-that-survive-and-the-three-that-do-not.html)
belongs to the *unreduced* four-component theory, not to the reduced one.

**The rest-energy phase.** The factor $e^{-2\pi imt}$ oscillates at $2\pi m_e=1.049\times10^{-22}$
for the electron. It is unobservable in a single field and becomes observable in an interference between two mass
eigenstates — which is why the phase is removed and not set to zero.

**The negative-energy branch.** In the Dirac theory the negative branch is the antiparticle. In the Galilean limit it
decouples: the Lévy–Leblond equation has no antiparticle, and the eliminated components are not antiparticles but
constraints. That is the sharpest difference between the corner and the full theory, and it is why the corner cannot
describe pair production.

## The Density and the Action from the Force

The Lévy–Leblond equation has a Lagrangian, and the Lagrangian's structure is where the constraint lives.

**The first-order structure.** A first-order equation has a first-order Lagrangian. After the constraint is used to
eliminate $\chi$, the large component's Lagrangian is the Schrödinger one,

$$
\mathcal L_{\mathrm{Sch}}=\tilde{Ξ}_{\mathrm{sp,up}}^{\dagger}\left(\frac{i}{2\pi}\partial_t+\frac{1}{8\pi^{2}m}\nabla^{2}\right)\tilde{Ξ}_{\mathrm{sp,up}} ,
$$

and the four-component Lévy–Leblond Lagrangian is its lift, with the constrained component entering without a time
derivative. The canonical momenta are not all independent: the conjugate to the constrained component vanishes,
which is the Lagrangian's statement that the component is not dynamical.

**What the layer's density becomes.** The Dirac row $-\sum_{\imath}\bar{\tilde{Ξ}}\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)} - m\bar{\tilde{Ξ}}\tilde{Ξ}$, with the rest-energy
phase removed and the terms of first order in $v$ kept to leading order, becomes the Lévy–Leblond Lagrangian. The mass appears as the
coefficient of the constraint, not as a term of the dispersion; the dispersion is $p^{2}/2m$ and the mass is what
multiplies it.

**What is deleted.** The terms of order $v^{2}$ in the Lagrangian: the relativistic corrections, the
antiparticle's kinetic structure, and every term that would need a field. The deletion is not a truncation with a
priced error, because the limit is exact at leading order in $v$; it is the definition of the corner's object.

**The comparison with Klein–Gordon.** The scalar's non-relativistic limit is one component, because the
Klein–Gordon equation is second order and its limit is the Schrödinger equation directly. The spin-$\tfrac12$
carrier's limit is four components, because its equation is first order. The difference is the spin, and the corner
shows it as a component count rather than as a spin term.

## The Applications

The Lévy–Leblond field is used wherever a Galilean-covariant spin-$\tfrac12$ equation is needed, and the applications
are the places where the four components matter.

**Galilean covariance.** The Lévy–Leblond equation is covariant under Galilean boosts, with the field transforming
in a projective representation. The Schrödinger equation alone is not: its covariance needs a phase, and the phase is
the trace of the same algebra. The four-component form makes the covariance manifest.

**The spin.** The Pauli matrices sit in the constraint, and the spin is a two-valued label of the large component.
The corner keeps the spin and loses the magnetic moment, because the moment needs a field.

**The many-carrier count.** Twelve Dirac fields become twelve Lévy–Leblond fields, so the component count is
$12\times4=48$ before the elimination and $12\times2=24$ after. A reader who says "twelve Schrödinger fields" has
halved the content.

**The non-relativistic limit of the free layer.** The layer's non-relativistic corner is stated on the Lévy–Leblond
fields, not on Schrödinger fields. That is the article's application to the plan: the corner's object is the
four-component one, and every statement about the corner's spin content has to be made there.

## The Field Equation

The Lévy-Leblond equation is the Galilean limit taken at the level of the equation rather than at the level of a
dispersion relation, and the difference matters for the component count.

**The group contraction.** The Galilei group is the $v\to0$ contraction of the Poincaré group. In the contraction
the mass stops being a Casimir of the algebra built from momenta and becomes a *central charge*: the bracket
$[K_{i},P_{j}]=iM\delta_{ij}$ survives while the rotations and translations do not change. Every Galilean field
therefore carries a label $m$ that no Galilean transformation can change, and the label is exactly what a boost's
phase depends on.

**The superselection rule.** A boost of velocity $\mathbf u$ multiplies a wave function by
$\exp(2\pi i(m\mathbf u\cdot\mathbf x-\tfrac12mu^{2}t))$. Because the phase depends on $m$, a superposition of two
masses is not invariant under boosts: the relative phase is not a global phase. That is Bargmann's superselection
rule, and it is a statement the relativistic theory does not make. The corner therefore does not merely change the
equation; it adds a selection rule.

**The equation.** Lévy–Leblond's equation is first order in $\partial_{t}$ and first order in $\partial_{i}$, has four
components, and is Galilean covariant. Eliminating the two small components with
$\chi=(\boldsymbol\sigma\cdot\nabla/2m)\tilde{Ξ}_{\mathrm{sp,up}}$ leaves the two-component Schrödinger equation. The elimination is
algebraic and exact, and the ratio of the components is the corner's own small parameter,
$\chi/\tilde{Ξ}_{\mathrm{sp,up}}\sim v/2=9.9\times10^{-4}$ for the electron at $3.268\times10^{-29}$.

**Why Schrödinger is not the limit.** The limit of the *equation* is four-component; the limit of the *solution
space* after elimination is two-component. The two statements differ by the elimination, which is a choice of
variables and not a physical truncation. That is the factor of two in component count the article's claim rests on,
and it is why a spin-$\tfrac12$ carrier's non-relativistic limit is not Schrödinger's equation.

**What the equation refuses.** A spinless carrier. The four-component structure is forced by the first-order
structure, and the first-order structure is what the spin needs; a two-component first-order equation in three
dimensions does not exist for a nontrivial representation. The corner keeps the spin and drops only the
antiparticles, which is the content of the next section.

## Checks

1. The component count. Dirac $4$, Lévy–Leblond $4$, Schrödinger $2$; the factor between the last two is $2$.
2. The small component. $\chi/\tilde{Ξ}_{\mathrm{sp,up}}\sim v/2=9.9\times10^{-4}$ for the electron at $3.268\times10^{-29}$.
3. The many-carrier count. $12\times4=48$ and $12\times2=24$.
4. The dispersion. $E-m=p^{2}/2m$ exactly in the Lévy–Leblond equation. The $p^{4}/8m^{3}$ tower of [the
   Foldy–Wouthuysen article](../articles_physics/foldy-wouthuysen-without-a-field-the-four-terms-that-survive-and-the-three-that-do-not.html)
   is what a reduction in powers of $v^{2}$ keeps; the exact Galilean limit drops it. The two reductions differ in
   what they do with the velocity, not in what they do with spin.
5. The rest-energy phase. $2\pi m_e=1.049\times10^{-22}$, removed by the phase redefinition.
6. The scalar comparison. Klein–Gordon reduces to one component, Dirac to four; the difference is the first-order
   structure that the spin forces.

## Summary

The Galilean limit of a free Dirac field is a four-component first-order equation, the Lévy–Leblond equation. The
small component becomes algebraic, the large component obeys Schrödinger's equation, and the pair structure is lost.

The corner's content is therefore a component count: four in, four out, two after the elimination. The
non-relativistic limit of a spin-$\tfrac12$ carrier is not the Schrödinger equation, and the difference is a factor
of two.

That is the sharpest statement of the corner's object: it is a limit of an equation, and an equation's component
count is part of its identity.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde{Ξ}$ | the four-component Dirac or Lévy–Leblond field |
| $\tilde{Ξ}_{\mathrm{sp,up}},\chi$ | the large and small two-component parts |
| $\boldsymbol\sigma$ | the Pauli matrices |
| $m$ | the carrier mass |
| $E$ | the energy with the rest energy removed |
| $\mathcal L_{\mathrm{Sch}}$ | the reduced Schrödinger Lagrangian |
| $\mathcal L_{\mathrm{LL}}$ | its four-component Lévy–Leblond lift |
| $\tilde{Ξ}_{\mathrm{sp,up}}$, $\chi$ | the large and small two-component pieces |
| $K_{i}$ | the Galilean boost generator |
| $M$ | the mass, a central charge of the Galilean algebra |

## Further Reading

- [The Dirac Equation in the Non-Quantum Limit](../articles_physics/the-dirac-equation-in-the-non-quantum-limit.html). The same equation before the corner.
- [The Lagrangian and the Dirac Equation in the Non-Quantum Limit](../articles_physics/the-lagrangian-and-the-dirac-equation-in-the-non-quantum-limit.html). The density's fermion row in the same limit.
- [Foldy–Wouthuysen Without a Field: The Four Terms That Survive and the Three That Do Not](../articles_physics/foldy-wouthuysen-without-a-field-the-four-terms-that-survive-and-the-three-that-do-not.html). The unreduced tower.
- [The Klein–Gordon Equation in the Non-Quantum Limit](../articles_physics/the-klein-gordon-equation-in-the-non-quantum-limit.html). The scalar's one-component contrast.
- [The Nine Masses and the One Ratio: Which Carrier Obeys the Corner](../articles_physics/the-nine-masses-and-the-one-ratio-which-carrier-obeys-the-corner.html). Which of the twelve obey.
