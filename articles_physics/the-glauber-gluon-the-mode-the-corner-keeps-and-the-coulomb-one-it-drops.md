# __The Glauber Gluon: The Mode the Corner Keeps and the Coulomb One It Drops__

----> <a href="../articles_physics_simplified/the-glauber-gluon-the-mode-the-corner-keeps-and-the-coulomb-one-it-drops_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The corner.** Corner 4, coordinate $\varepsilon=\lambda/(2\pi L)\to0$. The solutions in this corner are classified by
how the exchanged gluon's momentum scales with the small parameter, and this article separates the two modes that matter.

**The term it exploits.** The propagator's denominator in the corner's kinematics. A gluon whose minus component
scales as $\lambda^2$ has a virtuality of order $\lambda^4$ and propagates a long way in $x^+$; a gluon whose components
all scale as $\lambda$ has virtuality $\lambda^2$ and is local.

**The number it prints.** The two virtualities' ratio is $\lambda^2$, which at $\lambda=0.1$ is $0.01$: the Glauber
mode is two powers of the small parameter closer to on-shell than the Coulomb mode.

**What it refuses.** It refuses the Coulomb mode inside the target at leading power: its contribution is suppressed by
$\lambda^2$. It refuses the Glauber mode beyond leading power, where its own corrections appear. And it refuses the
Glauber gluon as an on-shell particle: it is off-shell by $\lambda^4$, which is small and not zero.

**The answer.**

$$
\boxed{\;\text{Glauber: }(k^+,k^-,k_\perp)\sim(\lambda^2,\lambda^2,\lambda),\quad k^2\sim\lambda^4;
\qquad \text{Coulomb: }(\lambda,\lambda,\lambda),\quad k^2\sim\lambda^2;\qquad
\frac{k^2_{\text{G}}}{k^2_{\text{C}}}=\lambda^2=0.01\;}
$$

**Standing.** $\lambda$ is the small transverse scale of the corner; the momentum components are ordered as
$(+, -, \perp)$; $\lambda=0.1$ gives the quoted ratio. Colour indices are imported.

## The Solutions

**The mode's scaling.** A gluon exchanged between two fast partons carries a small plus component, a small minus
component of the same order, and a transverse component of order $\lambda$. The virtuality is
$k^2=2k^+k^- - k_\perp^2\sim\lambda^4$, so the gluon is much closer to on-shell than its transverse momentum suggests.

**Why that makes it long-range.** The propagation length in $x^+$ is $1/k^-$, which is large: the gluon lives across the
whole target. So one exchange is not local, and the exchanges at different points add coherently. That coherence is what
produces the Wilson line.

**Why the Coulomb mode is dropped.** A mode with all components of order $\lambda$ has virtuality $\lambda^2$ and range
$1/\lambda$, which is short against the target. Its contribution to the leading-power cross section is suppressed by
$\lambda^2$, so the corner keeps it only where the leading power is not enough.

**The two modes' roles.** The Glauber mode builds the eikonal's phase; the Coulomb mode builds the parton's own
evolution. The corner's solutions use the first for the target and the second for the projectile, and the split is the
corner's central technical device.

**What the solutions refuse.** They refuse a single mode for the whole process, refuse the Glauber's corrections at
leading power, and refuse the identification of the Glauber gluon with a physical emission: it is exchanged, not
radiated.

## The Field Equation

**The equation in the corner's kinematics.** The gluon's equation, written in light-cone components, separates: the
transverse part gives the Coulomb mode, and the small-minus part gives the Glauber. The separation is the corner's
version of the mode decomposition.

**The gauge's role.** In light-cone gauge the Glauber mode's propagator is purely transverse and the Coulomb mode's is
not; the choice of gauge moves the terms between modes without changing the sum. The article's numbers are
gauge-invariant because they are about the sum.

**What the equation does not give.** It does not give the target's structure: the Glauber exchanges' strength is a
matrix element of the target, and the corner takes it as an input. So the mode analysis is kinematics and the dynamics
is in the input.

## The Chain

**The sequence of scalings.** The corner assigns each momentum component a power of $\lambda$: a collinear gluon has
$(\lambda^2,1,\lambda)$, a soft one $(\lambda,\lambda,\lambda)$, and a Glauber one $(\lambda^2,\lambda^2,\lambda)$. The
Glauber mode is the only one whose minus component is as small as its plus, and that is what makes its virtuality
$\lambda^4$ — two powers below the collinear mode's $\lambda^2$.

**What the chain buys.** The ordering tells the reader which modes to keep at which order: the Glauber mode is needed
for the eikonal phase, the collinear mode for the jet's evolution, and the soft mode for the jet's boundary. Dropping the
Glauber mode drops the phase; dropping the soft mode drops a logarithms' worth of accuracy; dropping the collinear mode
drops the jet.

**What the chain refuses.** A single mode for the whole problem. The corner's power counting is what makes the
factorisation a statement about scales and not an assumption, and the ratio $0.01$ is the measure of how much the
Glauber mode is below the Coulomb one.

## The Applications

**Transverse momentum broadening.** A fast particle crossing a medium picks up transverse momentum from Glauber
exchange, and the broadening grows linearly with the path length: $\langle k_\perp^2\rangle=qL$, with $q$ the
transport coefficient. The Glauber mode is the mode that does it, and its $\lambda^4$ virtuality is why the broadening
is a leading effect and not a correction.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The number the applications print.** With $q$ of order $4.33\times10^{-59}$ and $L=1.23\times10^{20}$ the broadening is
$5.34\times10^{-39}$, so the transverse momentum is $7.31\times10^{-20}$ — comparable to the jet's own. That is why the medium's
effect on a jet is not a small perturbation: the mode the corner keeps dominates the observable.

**What the applications refuse.** A perturbative medium. The broadening is linear in $L$ and its coefficient is not
computable in this corner, because the same Glauber exchanges that give the leading effect also give the
non-perturbative scattering the medium's description needs.

## The Regulator and the Subtraction

**The subtraction that isolates the mode.** The corner's factorisation writes the amplitude as a product of a collinear
piece, a soft piece and a Glauber piece, and the subtraction removes the overlaps: a gluon that is both collinear and
Glauber is counted once, and the counting is what the subtraction enforces. At $\lambda=0.1$ the overlaps are of order
$\lambda^2=0.01$, so the double counting would be a one per cent error if it were left in.

**What the regulator must preserve.** The Glauber mode's virtuality is $\lambda^4$ and the collinear mode's is
$\lambda^2$, so a regulator that scales all momenta alike destroys the hierarchy. Dimensional regularisation preserves
it because it scales each component independently; a hard cutoff does not, and the corpus's rule is that the mode
expansion is quoted only in regulators that respect the scaling.

**What the subtraction refuses.** A mode-by-mode answer without a subtraction. The modes overlap, the overlap is a
per-cent effect, and the corner prints the subtraction as the price of the factorisation rather than as an optional
refinement.

## The Particular Cases

**The vacuum case.** No target, no Glauber exchanges: the corner's cross section reduces to the projectile's own
evolution. The case isolates the Coulomb mode.

**The thick-target case.** Many Glauber exchanges: the phase accumulates and the eikonal exponentiates for a singlet.

**The large-$\lambda$ case.** $\lambda$ of order one: the two modes' virtualities coincide and the separation has no
content. The case is the corner's failure at the large-angle end.

**The abelian case.** The Glauber mode exists and the Coulomb mode is the same; the difference is only in the colour
matrices the exchanges carry.

## Checks

1. **The Glauber virtuality.** $2\lambda^2\lambda^2-\lambda^2$ at leading order is $\lambda^4$: four powers of the small
   parameter.
2. **The Coulomb virtuality.** $2\lambda\cdot\lambda-\lambda^2=\lambda^2$: two powers.
3. **The ratio.** $\lambda^4/\lambda^2=\lambda^2=0.01$ at $\lambda=0.1$.
4. **The range.** $1/k^-=1/\lambda^2=100$ in units of the transverse scale at $\lambda=0.1$: a hundred times the target's
   transverse size.
5. **The Coulomb range.** $1/\lambda=10$: ten times, and short against the target.
6. **The colours.** Eight generators, imported.

## Summary

The corner's solutions separate into two modes. The Glauber gluon has $(k^+,k^-,k_\perp)\sim(\lambda^2,\lambda^2,\lambda)$
and virtuality $\lambda^4$; the Coulomb mode has all components of order $\lambda$ and virtuality $\lambda^2$. The ratio
is $\lambda^2=0.01$.

The Glauber mode is long-range and builds the eikonal; the Coulomb mode is short-range and is dropped at leading power.
The corner's technique is to use one for the target and the other for the projectile.

The corner refuses the Coulomb mode at leading power, the Glauber's corrections, and the Glauber as a physical
emission. The mode is exchanged, and its off-shellness is small but not zero.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\lambda$ | the small transverse scale |
| $k^\pm$ | light-cone momentum components |
| $k^2$ | the virtuality |
| Glauber | the $(\lambda^2,\lambda^2,\lambda)$ mode |
| Coulomb | the $(\lambda,\lambda,\lambda)$ mode |

## Further Reading

- [The Wilson Line as the Eikonal](../articles_physics/the-wilson-line-as-the-eikonal-a-phase-that-is-an-element-of-su-three.html). What the Glauber mode builds.
- [Colour Transparency](../articles_physics/colour-transparency-why-the-singlet-exponentiates-and-the-octet-does-not.html). What many Glauber exchanges do.
- [Two Ratios and Neither Is $Z\alpha$](../articles_physics/two-ratios-and-neither-is-z-alpha-the-photon-and-the-parton-in-one-corner.html). The corner's small parameter.
- [Jets: The QCD Cross Section and the Infrared Structure](../articles_physics/jets-the-qcd-cross-section-and-the-infrared-structure.html). The modes' roles in the cross section.
- [The Approximations of Quantum Chromodynamics](../articles_internal/approximation-Quantum-Chromodynamics.html). The plan, and corner 4's solutions slot.
