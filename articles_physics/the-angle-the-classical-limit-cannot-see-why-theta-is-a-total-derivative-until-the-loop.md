# __The Angle the Classical Limit Cannot See: Why $\theta$ Is a Total Derivative Until the Loop__

----> <a href="../articles_physics_simplified/the-angle-the-classical-limit-cannot-see-why-theta-is-a-total-derivative-until-the-loop_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The corner.** Corner 1, the classical limit, coordinate $\varepsilon_{\mathrm{cls}}\to0$. The density has four pieces and the previous
articles treated three of them. This one takes the fourth, the term
$\theta g_s^2/(32\pi^2)\,G^a_{\mu\nu}\tilde G^a_{\mu\nu}$, and asks what survives of it at the corner.

**The term it deletes.** The corner keeps the coefficient $\theta g_s^2/32\pi^2$, because the coefficient has no
$\frac{1}{2\pi}$, and deletes everything the coefficient multiplies. What it multiplies is a total derivative:
$G\tilde G=\partial_\mu K^\mu$ with $K$ the Chern–Simons current. A total derivative's integral is a boundary term,
and for fields that vanish at infinity in a topologically trivial sector the boundary term is zero. So the corner
keeps a coefficient whose content is exactly nothing.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The number it prints.** Zero. Not a small number: the classical contribution of $\theta$ to every observable is
$0$, exactly, by the boundary argument. And then the corner prints what it cannot reach: the first nonzero effect is a
phase $e^{i\theta\nu}$ in the sector of winding number $\nu$, and the sector exists only with weight
$e^{-2\pi/\alpha_s}=e^{-53.3}=7\times10^{-24}$.

**What it refuses.** It refuses to call $\theta$ zero, because a total derivative is not zero; it refuses to treat
strong CP as a classical problem, because the classical limit cannot see the angle at all; and it refuses to let the
angle be a coordinate, which is corner 6's last article's claim and rests on this one's statement.

**The answer.**

$$
\boxed{\;G^a_{\mu\nu}\tilde G^a_{\mu\nu}=\partial_\mu K^\mu,
\qquad \int\mathrm d^4x\,G\tilde G=\frac{32\pi^2}{g_s^2}\nu,\ \nu\in\mathbb Z,
\qquad S_\theta=\theta\nu,
\qquad \left.\frac{\delta S}{\delta A}\right|_{\theta}=0\;}
$$

**Standing.** $\theta$ is one of the eight parameters. The measured bound is $|\theta|<10^{-10}$, from the neutron's
electric dipole moment. $\tilde G^a_{\mu\nu}=\tfrac12\epsilon_{\mu\nu\rho\sigma}G^{a\rho\sigma}$, and the $32\pi^2$ is
the normalisation that makes the integral an integer multiple of $32\pi^2/g_s^2$.

## The Density and the Action from the Force

**The term, and its normalisation.** The fourth piece of the density is
$\theta g_s^2/(32\pi^2)G^a_{\mu\nu}\tilde G^a_{\mu\nu}$. The $32\pi^2$ is not decoration: with
$\tilde G=\tfrac12\epsilon G$ and the integral $\int G\tilde G=32\pi^2\nu/g_s^2$, the coefficient times the integral is
$\theta\nu$, and the winding number $\nu$ is an integer. The normalisation is chosen so that the action's contribution
is $\theta$ times a counting number.

**Why a total derivative is not zero.** The statement $\int\partial_\mu K^\mu=0$ holds for fields that vanish at the
boundary. It fails for gauge fields that approach a pure gauge at infinity with a nonzero winding, because the
Chern–Simons current is not gauge invariant and its boundary integral counts the winding. So the term is a total
derivative and its integral is an integer, and the two statements are compatible: the integral is zero on the
trivial bundle and $32\pi^2\nu/g_s^2$ on the nontrivial one.

**The variation.** Varying the theta term with respect to $A^a_\mu$ gives a total derivative of a functional of the
field, and the variation vanishes for variations that vanish at the boundary. So $\theta$ does not appear in the
classical field equation. That is the sharpest statement of the corner's blindness: the equation of motion is the same
for every $\theta$, and no classical solution depends on the angle.

**Why the coefficient is kept anyway.** The corner deletes the loop, not the parameter count. $\theta$ is one of the
eight, and a corner that deleted it would be performing a case, the $\theta=0$ case. The distinction matters: the
$\theta=0$ case is exact to within $10^{-10}$ and is a choice of parameter value; the corner is a choice of order, and
the angle is still there, unobservable at that order.

**What the corner cannot see, restated.** A classical observable is a function of a solution of the field equation.
The field equation does not depend on $\theta$. Therefore no classical observable depends on $\theta$. That is a
two-line argument and it is the whole article; everything after it is the price of the first nonzero term.

## The Solutions

**The sectors.** The solutions organize into sectors labelled by $\nu=\int\mathrm d^4x\,G\tilde G/(32\pi^2/g_s^2)$. The
$\nu=0$ sector contains the perturbative vacuum and every configuration continuously connected to it. The $\nu=1$
sector contains the instanton, whose action is $S=8\pi^2/g_s^2=2\pi/\alpha_s$.

**The number, computed.** At $\alpha_s(M_Z)=0.1179$, $2\pi/\alpha_s=6.283/0.1179=53.3$, so the instanton's weight is
$e^{-53.3}=7.4\times10^{-24}$ and the corpus's $7\times10^{-24}$ is that number. The theta term multiplies this weight
by $e^{i\theta}$, so the first $\theta$-dependent contribution to any observable is of order $7\times10^{-24}\theta$.

**Why that is a loop effect and not a classical one.** The weight is a sum over sectors, and a sum over sectors is
what a path integral does. The classical limit keeps one configuration, the solution of the field equation, and one
configuration carries one value of $\nu$ and contributes $\theta\nu$ to the action. The interference between sectors,
which is what makes $\theta$ observable, requires the sum. So the angle is invisible at the corner because the corner
has no sum.

**The dilute gas, and where the counting fails.** At small coupling the sectors can be summed as a dilute gas of
instantons, each with weight $e^{-2\pi/\alpha_s}$ and each contributing $e^{i\theta}$. The gas converges while the
density is small and fails above the scale at which the instantons overlap, which is the scale at which $\alpha_s$ is
large. The corner 6 article on the instanton against the renormalon is this failure's arithmetic.

**What the solutions print about $\theta$.** Nothing at the corner and $7\times10^{-24}$ at one loop. The two numbers
are the article's budget: the corner's $\theta$-content is zero, and the first content beyond it is a number so small
that its measurement is the strong CP problem.

## The Gauge Promotion, the Anomaly and the Axioms

**The measure is where $\theta$ lives.** In the path integral the theta term's effect is a weight $e^{i\theta\nu}$ on
each sector, and the weight is a property of the measure's decomposition into sectors, not of the integrand's local
form. That is why the angle belongs to the promotion: it is a statement about which configurations are summed, and the
corner has no summation.

**The axial rotation, and the shift.** An axial rotation of the quark fields shifts $\theta$ by the rotation's phase
and multiplies the fermion measure by the anomaly's Jacobian. The combination $\bar\theta=\theta+\arg\det M$ is the
invariant, and the strong CP bound applies to $\bar\theta$. At the corner the anomaly is a loop object and is deleted,
so the corner has $\theta$ and not $\bar\theta$: it cannot even state the invariant that the bound constrains.

**Why the bound is not a corner's statement.** $|\bar\theta|<10^{-10}$ is a measurement, and a measurement needs an
observable. The observable is the neutron's electric dipole moment, which is a matrix element of a CP-odd operator
induced by the theta term at one loop and beyond. The corner has neither the matrix element nor the loop, so the bound
is invisible to it in both directions: it cannot produce the number and it cannot see the number.

**What the promotion adds and does not add.** It adds the ghost, the gauge-fixing and the sector decomposition; it
does not add a parameter. $\theta$ was there before the promotion, in the density, as the coefficient of a total
derivative, and the promotion is what makes the coefficient mean something. The passage from "a coefficient with no
effect" to "a phase on a sector" is the passage from the corner to the quantum theory, and it is the article's
subject in one sentence.

## The One-Loop Coefficient

**The anomaly's number.** The axial current's divergence is $\partial_\mu j^\mu_5=N_fg_s^2/(16\pi^2)G\tilde G$, and
its coefficient is one-loop exact: no higher order corrects it. With $N_f=3$ and $g_s^2=4\pi\alpha_s$ the coefficient
is $3\alpha_s/(4\pi)=3\times0.1179/(4\pi)=2.82\times10^{-2}$. That is $0.75$ times the loop weight
$\alpha_s/\pi=3.75\times10^{-2}$: the anomaly is the one place where the corner's loop is not small and the coefficient
is fixed.

**Why the angle does not run.** The topological term's coefficient has zero anomalous dimension, so $\theta$ is the same
at every scale while $g_s$ runs from $1.22$ to $1.83$. That is the sharpest difference between the density's second
parameter and its first: one is a constant of the flow, the other is the flow's coordinate.

**What the coefficient buys.** The anomaly fixes the $\eta'$ mass through the same number, and the corner 5 article on
that mass books it. Here it does the narrower job of showing that the loop this corner deletes is the loop that makes
$\theta$ visible: at tree the coefficient multiplies a total derivative, and at one loop it multiplies the anomaly.

## The Regulator and the Subtraction

**The boundary the winding needs.** The winding number is the integral of $G\tilde G$ over spacetime with the field
required to approach a pure gauge at infinity, and that approach is what makes the integral an integer. A regulator
that does not preserve the boundary condition — a sharp momentum cutoff, for instance, which breaks gauge invariance at
the cutoff — makes the integral scheme-dependent, and $\theta$'s coefficient with it.

**Which regulators keep it.** Dimensional regularisation keeps it, because $G\tilde G$ stays a total derivative in
$d=4-2\epsilon$ dimensions and the boundary term survives. The lattice keeps it exactly, because the winding is a
topological charge of the link variables and is an integer by construction. A Pauli–Villars regulator does not, and the
corpus's rule is that the angle is quoted only in schemes where the winding is defined.

**What the subtraction cannot do.** It cannot produce a classical contribution. Whatever the regulator, the tree-level
integral of a total derivative is a boundary term, and a boundary term with no winding is zero. The nonzero effect needs
a sector with $\nu\ne0$, and the sector's weight is $e^{-2\pi/\alpha_s}=7\times10^{-24}$ — the next corner's number,
and the reason this article stops at zero.

## The Particular Cases

**The $\theta=0$ case.** Setting the angle to zero is a case, not a corner: it assigns a value to one of the eight
parameters and deletes the winding weight. The case is exact to within $10^{-10}$, and it is the case the corpus
actually uses. The corner and the case are independent: the corner keeps $\theta$ and deletes the sectors, the case
deletes $\theta$ and keeps the sectors.

**The massless-quark case.** If any quark is massless, an axial rotation removes $\theta$ from the physical
parameter set, and the strong CP problem disappears. The density has six masses and none is zero, so the case is not
available here; it is a statement about a different parameter point. That is why the corpus keeps $\theta$ as a
parameter rather than integrating it away.

**The $\theta=\pi$ case.** At $\theta=\pi$ the theory has a discrete symmetry and the angle is a coordinate of a
phase boundary. It is a case and not a corner, and it is the one value of $\theta$ at which a classical statement can
be made: the symmetry is a classical symmetry of the extended parameter space.

**What the corner refuses to be confused with.** A reader may think the corner's blindness to $\theta$ means the
angle is unphysical. It means the angle is unphysical *at that order*. The distinction is the difference between a
limit and a parameter, and the article
[Why the Angle Is a Parameter and Not a Corner](../articles_physics/why-the-angle-is-a-parameter-and-not-a-corner.html)
carries it to the other end of the lattice.

## Checks

1. **The winding normalisation.** $\int G\tilde G=32\pi^2\nu/g_s^2$, so at $\nu=1$ and $g_s^2=1.482$ the integral is
   $315.83/1.482=213.1$.
2. **The action's theta contribution.** $\theta g_s^2/(32\pi^2)\times32\pi^2\nu/g_s^2=\theta\nu$, so at
   $\theta=10^{-10}$ and $\nu=1$ the action shifts by $10^{-10}$.
3. **The instanton's action.** $8\pi^2/g_s^2=78.96/1.482=53.3$, which equals $2\pi/\alpha_s=6.283/0.1179$.
4. **The instanton's weight.** $e^{-53.3}=7.4\times10^{-24}$, and the first $\theta$-dependent term is that times
   $\theta$.
5. **The classical variation.** $\delta S_\theta/\delta A=0$ for every variation vanishing at the boundary, so the
   field equation at $\theta=10^{-10}$ differs from the field equation at $\theta=0$ by nothing at all.
6. **The bound against the weight.** $10^{-10}\times7.4\times10^{-24}=7.4\times10^{-34}$: the product is the size of
   the strongest $\theta$-dependent effect the corner can be shown to miss.

## Summary

Corner 1 keeps the coefficient $\theta g_s^2/32\pi^2$ and deletes everything it multiplies, because what it multiplies
is a total derivative whose integral is an integer and whose variation vanishes. The number the corner prints is
exactly zero: no classical observable depends on the angle, and the field equation is the same for every $\theta$.

The first nonzero effect is a phase on a winding sector, and the sector's weight is $e^{-2\pi/\alpha_s}=7\times10^{-24}$
at the $Z$ pole. That is a loop effect, and it is the reason the angle belongs to the promotion rather than to the
classical half of the category.

The corner refuses three things: to call $\theta$ zero, since a total derivative is not zero; to treat strong CP as a
classical question; and to make the angle a coordinate. The bound $|\theta|<10^{-10}$ is a measurement of a
loop-induced matrix element, and the corner can neither produce it nor see it.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\theta$ | the vacuum angle, one of the eight parameters |
| $\bar\theta$ | the invariant $\theta+\arg\det M$, bounded below $10^{-10}$ |
| $\tilde G^a_{\mu\nu}$ | the dual field strength, $\tfrac12\epsilon_{\mu\nu\rho\sigma}G^{a\rho\sigma}$ |
| $K^\mu$ | the Chern–Simons current, with $G\tilde G=\partial_\mu K^\mu$ |
| $\nu$ | the winding number, an integer |
| $32\pi^2/g_s^2$ | the normalisation of $\int G\tilde G$ per unit winding |
| $2\pi/\alpha_s$ | the instanton's action, $53.3$ at $M_Z$ |

## Further Reading

- [The Density and the Action of QCD](../articles_physics/the-density-and-the-action-of-qcd-the-gauge-invariant-terms-and-the-theta-term.html). The theta term's normalisation.
- [The Solutions of QCD](../articles_physics/the-solutions-of-qcd-instantons-the-theta-vacuum-and-the-solitons.html). The winding sectors and the dilute gas.
- [The Gauge Identity, the Anomaly, and the Axioms of QCD](../articles_physics/the-gauge-identity-the-anomaly-and-the-axioms-of-qcd.html). The axial rotation and $\bar\theta$.
- [The Theta Parameter and Strong CP in Biquaternionic Form](../articles_physics/the-theta-parameter-and-strong-cp-in-biquaternionic-form.html). The same angle in the algebra's coordinates.
- [Why the Angle Is a Parameter and Not a Corner](../articles_physics/why-the-angle-is-a-parameter-and-not-a-corner.html). The other end of the lattice.
- [The Approximations of Quantum Chromodynamics](../articles_internal/approximation-Quantum-Chromodynamics.html). The plan, and the audit that makes $\theta$ a refusal.
