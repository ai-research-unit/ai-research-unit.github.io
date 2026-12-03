# __The Field Equation of QCD: The Yang–Mills Equation with a Colour Current__

----> <a href="../articles_physics_simplified/the-field-equation-of-qcd-the-yang-mills-equation-with-a-colour-current_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The equation of motion of this category is three lines long, and it is the Standard Model's colour part
with nothing added: the Yang–Mills equation with the quark current, the quark equation, and the Bianchi identity. This
article writes the three, states the two structural differences from the electromagnetic case, and points to the
articles that derive them.

**Why a short article.** Because the derivation is generic. The variation of a curvature square is
[The Yang–Mills Equation in Biquaternionic Form](the-yang-mills-equation-in-biquaternionic-form.html), and the
variation of a covariant Dirac term is
[The Dirac Equation in Biquaternionic Form](the-dirac-equation-in-biquaternionic-form.html); this category's
contribution is the colour index on the source and the statement of what that index does to the conservation law.

**The one-line statement.** $D_\jmath G_{a,\imath\jmath}=g_sj_{a,\imath}$, with $j$ built from the triplet, and the
current is covariantly conserved rather than conserved.

## The Three Equations

**The connection's.**

$$
\sum_{\jmath}D_{\jmath}G_{a,\imath\jmath}=g_s\,j_{a,\imath},
\qquad
j_{a,\imath}=\sum_f\bar q_f\,\varepsilon_{\imath}\gamma_{\imath}T_a\,q_f,
$$

with $D$ acting on the octet through $-if_{abc}$. The left side carries the gluon's own current through the
structure constants; the right side is the quark's. Set $f_{abc}=0$ and $T_a=1$ and the equation is Maxwell's with a
conserved source — that is the whole of the abelian comparison.

**The quark's.**

$$
\Big(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}-m_f\Big)q_f=0,
$$

one per flavour, with $D$ in the triplet. It is the free Dirac equation with $\partial\mapsto D$, and minimal coupling
means there is no second term.

**The Bianchi identity.**

$$
\sum_{\imath}D_{\imath}\tilde G_{a,\imath\jmath}=0 .
$$

It is an identity — a consequence of the curvature's definition and the Jacobi identity of the algebra — and not an
equation of motion. It is what makes the first equation's left side divergence-free without imposing anything on the
right side.

## The First Structural Difference: Covariant Conservation

**The statement.** Acting with $D$ on the first equation and using the Bianchi identity gives
$D_\imath j_{a,\imath}=0$ — covariantly, not ordinarily. In components,

$$
\frac{\partial j_{a,\imath}}{\partial R_\imath}+g_sf_{abc}G_{b,\imath}j_{c,\imath}=0 .
$$

**What the extra term means.** The quark's colour current is not conserved: a quark moving through a gluon field
exchanges colour with the field, and the field carries the difference. In the abelian theory the analogous term is
absent because $f_{abc}=0$, and the electric current is conserved outright. This is the sharpest single difference
between the two categories' equations of motion, and it is a difference in the conservation law rather than in the
equation's form.

**What survives.** The total colour charge of a physical state is zero, because a physical state is a singlet (the
informational article's statement). So "colour is conserved" is true and empty: the only states that exist carry no
colour to conserve. A reader who looks for a conserved colour charge analogous to electric charge will find the
singlet condition instead.

## The Second Structural Difference: Gauss's Law as a Constraint

**The statement.** The timelike component of the first equation contains no second time derivative of $G_{a,0}$; it is
a constraint,

$$
\sum_{\imath}D_{\imath}G_{a,0\imath}=g_s\,j_{a,0},
$$

which fixes the longitudinal part of the connection in terms of the charge density.

**Why it is first class.** The constraint's Poisson bracket with itself closes on the constraint with the structure
constants as coefficients — the same algebra as the gauge transformations. It therefore generates gauge
transformations rather than restricting states, and its presence is why the quadratic kernel is not invertible and why
the promotion needs a representative and a ghost. The abelian case has the same structure with the structure constants
set to zero.

**What the constraint costs.** Two of the four gluon components are not dynamical. The counting is: four components,
one constraint, one residual gauge freedom, two physical polarisations — the same arithmetic as the photon, with eight
colour copies.

## What the Equation Does Not Say

**It does not confine.** A solution of these equations can describe a freely propagating gluon; nothing in the
equation forbids it. Confinement is a statement about the spectrum, and the spectrum is not read off an equation of
motion.

**It does not fix the coupling.** $g_s$ multiplies the source and sits inside the curvature; the equation is
scale-covariant and the value of $g_s$ at a scale is the running's, which is section 12's.

**It does not select a solution.** The equation is a local condition on a configuration, and the solutions of the
next section are what one does with it.

## Summary

Three lines: the Yang–Mills equation with a triplet current, the covariant Dirac equation, and the Bianchi identity.
Two structural differences from electrodynamics, both traceable to $f_{abc}\neq0$: the current is covariantly
conserved rather than conserved, and Gauss's law is a first-class constraint whose algebra closes on the structure
constants. Nothing is added to the parent's equation, and nothing about confinement or the coupling's value is in it.

## Further Reading

- [The Yang–Mills Equation in Biquaternionic Form](the-yang-mills-equation-in-biquaternionic-form.html) — the variation, in full, for a general group.
- [The Dirac Equation in Biquaternionic Form](the-dirac-equation-in-biquaternionic-form.html) — the matter equation before the colour index is attached.
- [The Field Equations of the Standard Model](the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields.html) — the parent's system, of which these three lines are the colour block.
- [The Hamiltonian and the Constraints of Electrodynamics](the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint.html) — the constraint analysis where the algebra is trivial.
- [The Density and the Action of QCD](the-density-and-the-action-of-qcd-the-gauge-invariant-terms-and-the-theta-term.html) — the action these equations vary.
