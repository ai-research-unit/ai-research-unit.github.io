# __The Force on a Trajectory in the Degenerate-Scalar Case: The Parent's Wong Terms and Sixteen Equal Masses__

----> <a
href="../articles_physics_simplified/the-force-on-a-trajectory-in-the-degenerate-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What force acts on a worldline in the case, once the guidance equation is differentiated?

**The answer.** The parent's force, with one scalar mass. The guidance equation differentiates to the Lorentz
force, the two Wong terms and a scalar gradient; all of them survive, because $g_{4}\neq0$ and because the
scalar's gradient is nonzero for $\Xi\neq0$. The one change is that the scalar gradient's quadratic part is
$\mu_{\Xi}\partial_{a}\operatorname{tr}\Xi^{2}$, one term for all sixteen components, with no separate trace
force.

**Why the force is a check on the deletion.** A force is a derivative of the action, so it is the most local
place to see whether a deletion changed anything physical. If the case had removed a field or emptied an
interior of a row, the force would lose a term; if it removed a mass term only, the force keeps every term and
changes one coefficient. The article shows that it is the second case, and it names which term changed.

**The scope and the position.** Above $M_{\mathrm{VR}}$, on a worldline in the phase. Seventh article of
*Biquaternion Universe Primordial Model Degenerate-Scalar*, and a connector: it cites the parent's force law
and states the reading at $\mu_{s}=0$. It does not re-derive the Wong terms.

## The Guidance Equation and Its Derivative

**The equation.** The corpus's guidance equation expresses the worldline's momentum as the phase of the field
along the trajectory, $p_{\imath}=\partial_{\imath}S$, with the phase $S$ taken from the scalar and the connection.
Differentiating along the trajectory gives

$$
\frac{dp_{\imath}}{d\tau}
=g_{4}F_{a,\imath\jmath}p_{\jmath}Q_{a}
+g_{4}f_{ab}p_{\imath}A_{b,\jmath}p_{\jmath}Q_{c}
-\partial_{\imath}V_{\mathrm{eff}},
$$

in the schematic form the parent uses: the first term is the Lorentz force with the charge $Q_{a}$, the second
is the Wong precession of the charge vector, and the third is the gradient of the scalar potential.

**The two Wong terms.** The parent names two: one is the precession of the charge under the connection,
$f_{ab}p_{\imath}A_{b,\jmath}p_{\jmath}Q_{c}$-like, and the other is the scalar gradient's contribution to the
charge's transport. Both are present in the case. The first because $g_{4}\neq0$; the second because the scalar
gradient is nonzero for $\Xi\neq0$, even though its quadratic part now has one coefficient.

**What did not change.** The structure of the equation, the number of terms, the antisymmetry of $F_{\imath\jmath}$,
and the conservation of the total charge. A reader comparing the case's force law with the parent's finds the
same terms and one coefficient.

## The Scalar Gradient

**The parent's gradient.** $\partial_{a}V$ for the parent contains
$\mu_{\Xi}\partial_{a}\operatorname{tr}\Xi^{2}+2\mu_{s}(\operatorname{tr}\Xi)\partial_{a}\operatorname{tr}\Xi$
plus the quartic gradient. The second term is the trace force: it pushes along the identity direction and only
along it.

**The case's gradient.** With $\mu_{s}=0$ the trace force is absent, and the quadratic force is
$\mu_{\Xi}\partial_{a}\operatorname{tr}\Xi^{2}=2\mu_{\Xi}\Xi_{a}$-like: a restoring force toward the origin,
the same for all sixteen components. The quartic gradient is the parent's, and it does distinguish the trace
from the fifteen.

**What the absence means.** The trace is not pushed differently from the fifteen by the quadratic part. It is
still pushed differently by the quartic part, because $\lambda_{3}$ and $\lambda_{4}$ involve
$\operatorname{tr}\Xi$, and by the Yukawa part through $y'$. So the force is not $\mathrm{O}(16)$-symmetric at
nonzero amplitude; it is $\mathrm{O}(16)$-symmetric at the origin, where every gradient vanishes.

**The line integral.** The force is a gradient, so the work along a path depends only on the endpoints; the case
keeps that property. A reader who wonders whether a deletion can make a force non-conservative has the answer
here: it cannot, because the deleted term is a potential term like the others.

## The Charges

**The gauge charges.** Nonzero and conserved. The worldline carries an adjoint charge $Q_{a}$, transported by
the connection, and the case changes nothing: $g_{4}\neq0$, the eighty brackets are the parent's, and the Wong
precession is the parent's.

**The global $\mathrm{SU}(4)$ charges.** Nonzero and conserved. The global symmetry is unbroken in the phase,
and the associated charges are the parent's. The deletion of a scalar mass term does not touch a global charge:
a mass term is invariant under the global group.

**The accidental $\mathrm{O}(16)$ charge.** Not a charge of the model. The quadratic form is
$\mathrm{O}(16)$-symmetric at the origin, but the force at nonzero amplitude is not, and there is no conserved
$\mathrm{O}(16)$ current because the quartics break it. A reader who expected a conserved sixteen-component
charge from the accidental symmetry should note that the symmetry is a property of one term, not of an action.

**The spin.** Precesses as in the parent: the spin couples to the field strength through the same
$\bar\xi A\xi$ structure, and the case changes no spin-dependent coupling.

## What a Trajectory Would Show

**Near the origin.** The force is linear in the displacement, with one coefficient: sixteen harmonic directions
with the same frequency. A trajectory displaced in any direction oscillates with $\omega^{2}=\mu_{\Xi}$-like
restoring force, and a trajectory displaced along the trace oscillates with the same frequency as one displaced
along a traceless direction.

**At finite amplitude.** The quartic terms take over and the frequencies depend on the direction. The
$\lambda_{1}\operatorname{tr}\Xi^{4}$ term is direction-dependent on the traceless hyperplane, and
$\lambda_{3},\lambda_{4}$ distinguish the trace. So the degeneracy is a property of small displacements, which
is the same statement as the mass degeneracy in *The Solutions*.

**What a trajectory cannot show.** It cannot show a difference between the trace and the fifteen at the
quadratic level, because there is none, and it cannot show a decay of the trace into the fifteen, because there
is no mass difference. Those are the two absences the case predicts, and the force law shows both.

## The Wong Equations and the Casimir

**The charge that feels nothing.** The trace direction is a gauge singlet: its generator commutes with the
$\mathrm{SU}(4)$ algebra, $C_{2}(\mathbf{1})=0$. So a trajectory whose charge lies entirely along the trace
direction has $Q_{a}=0$ in the adjoint index and the two Wong terms vanish identically. Its acceleration is the
scalar gradient alone, and its motion is a geodesic of the scalar potential and not of the connection.

**Why this is not a small effect.** It is an exact selection rule at the level of the force law: the trace
charge is not a gauge charge, so no field strength can act on it. A reader who treats the sixteen components as
sixteen identical charges will predict a Lorentz force on the trace component that is not there. The
$\mathbf{15}\oplus\mathbf{1}$ split, which the case's masses do not see, is visible in the force law through the
Casimir and through nothing else at the quadratic level.

**The fifteen's Casimir.** For the adjoint, $C_{2}(\mathbf{15})=4$ in the corpus's normalization, so a
traceless charge precesses with a strength four times the singlet's zero. The ratio is the gauge sector's, and
it is the same ratio that appears in the one-loop split $4g_{4}^{2}C_{2}(\mathbf{15})$.

**The two statements together.** Equal masses and unequal Casimirs: the sixteen have one inertia and two gauge
couplings. That is the force-law version of the density article's "the quadratic form is
$\mathrm{O}(16)$-symmetric, the gauge kinetic term is not".

## The Spin and the Single Mass

**The spin's precession.** The spin couples through $\bar\xi A\xi$ and precesses at a rate set by $g_{4}$ and
the
field strength, with no reference to $\mu_{\Xi}$. So the spin transport is the parent's, and the deletion
changes
nothing about it: the scalar mass never enters a spin precession at tree level.

**What a mass could have done.** A mass term for the field that carries the spin would enter a spin–orbit
coupling; here the fermions are massless above $M_{\mathrm{VR}}$, so there is no spin–orbit term from a fermion
mass. The only masses are the scalar's, and they do not couple to the spin at this order.

**The trajectory's clock.** The proper time is the worldline's own, and the guidance equation's phase is read
from the scalar and the connection. The case's scalar phase advances with one frequency on all sixteen
directions, so a trajectory's clock does not distinguish a trace displacement from a traceless one. That is the
worldline's version of the fluid article's single frequency.

**The caveat that remains.** At one loop the trace direction's frequency differs by the split, and a very long
trajectory could in principle accumulate a phase difference. The difference is of order the split times the
proper time, and it is a one-loop statement that this article does not compute.

## What the Article Does Not Do

It does not solve the worldline equations. The guidance equation is stated and differentiated; its solutions in
a background connection are the parent's problem and are not integrable in general. It does not compute the
radiation reaction, which requires the fermionic and gauge emission and belongs to the parent's radiative
articles. It does not treat the spin's one-loop anomalous moment. It does not claim that the trace's
gauge-neutrality is observable: it is a statement about the force law's structure, and the trace component is
not a particle that can be fired.

## The Trajectory at the Symmetric Point

**No scalar force at $\Xi=0$.** The force on a trajectory is minus the gradient of the potential at the point
the trajectory occupies, and at $\Xi=0$ the gradient vanishes for every $\mu_{s}$, because the potential's
first derivative is proportional to $\Xi$. So a trajectory in the symmetric vacuum feels no scalar force at all
and moves as it would in the gauge field alone.

**Why this is the case's cleanest statement.** The deletion removes a term from the potential, and a force is a
derivative of the potential; at the point where the case's vacuum sits, the term that was deleted contributed
zero force in the parent as well, because it was proportional to $\operatorname{tr}\Xi$. So the case and the
parent agree exactly on the force at the origin, and the deformation can only be felt away from it.

**Away from the origin.** Displacing the trajectory to a nonzero $\Xi$ turns on the quartic gradient, and the
gradient's trace projection differs from its traceless projection. The force then has a component along the
trace direction whose size is the parent's minus the deleted $2\mu_{s}\operatorname{tr}\Xi$ — so the case's
force is the parent's with one term removed, and the difference is a force along the identity.

**What a trajectory would show.** A particle moving in a constant background feels a colour-dependent force
from the quartic gradient and no force from the mass term; the mass term's only effect is on the dispersion of
the field the particle is coupled to. So the trajectory is the wrong place to look for $4\mu_{s}$, and the
spectrum is the right one — which is why the case's article on trajectories is short on numbers and long on
statements of this kind.

## Checks

1. The guidance equation differentiates to the same three structures: Lorentz force, Wong term, gradient.
2. The Wong terms survive because $g_{4}\neq0$ and the scalar gradient is nonzero away from the origin.
3. The quadratic gradient is one coefficient, $\mu_{\Xi}$, on all sixteen components.
4. The quartic gradient is the parent's and distinguishes the trace.
5. The gauge and global charges are nonzero and conserved; there is no conserved $\mathrm{O}(16)$ current.
6. The force is a gradient, so the work is path-independent.

## Summary

The force on a trajectory is the parent's with one coefficient changed. The guidance equation differentiates to
the Lorentz force, the two Wong terms and the scalar gradient; the first two survive because $g_{4}\neq0$, and
the third loses the trace term $2\mu_{s}(\operatorname{tr}\Xi)\partial_{a}\operatorname{tr}\Xi$ while keeping
the common $\mu_{\Xi}\partial_{a}\operatorname{tr}\Xi^{2}$. The gauge and global charges are the parent's and
conserved; the accidental $\mathrm{O}(16)$ supplies no conserved current, because only the quadratic form
respects it. A trajectory near the origin oscillates with one frequency in sixteen directions, which is the
force-law reading of the mass degeneracy.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $p_{\imath}=\partial_{\imath}S$ | the guidance equation's momentum |
| $Q_{a}$ | the adjoint charge carried by the worldline |
| $f_{ab}$ | the $\mathrm{SU}(4)$ structure constants, eighty nonzero |
| $-\partial_{\imath}V_{\mathrm{eff}}$ | the scalar gradient, with the quartic part direction-dependent |

## Further Reading

- [The Primordial Force Law and the Two Wong Terms](the-primordial-force-law-and-the-two-wong-terms.html). The parent's derivation.
- [The Solutions of the Degenerate-Scalar Case](the-solutions-of-the-degenerate-scalar-case.html). The spectrum the force reproduces.
- [The Fluid Equations of the Degenerate-Scalar Case](the-fluid-equations-of-the-degenerate-scalar-case.html). The same force read as a fluid.
