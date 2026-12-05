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
[The Dirac Equation in Biquaternionic Form](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-dirac-equation-in-biquaternionic-form.html); this category's
contribution is the colour index on the source and the statement of what that index does to the conservation law.

**The one-line statement.** $D_{\jmath} G_{a,\imath\jmath}=g_sj_{a,\imath}$, with $j$ built from the triplet, and the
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
$D_{\imath} j_{a,\imath}=0$ — covariantly, not ordinarily. In components,

$$
\frac{\partial j_{a,\imath}}{\partial R_{\imath}}+g_sf_{abc}G_{b,\imath}j_{c,\imath}=0 .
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

## The Derivation, in the Algebra

The equation is stated above and derived nowhere in this article, because the derivation is generic. It is worth
reproducing it once in the category's own coordinates anyway, since the colour index enters at exactly one step and a
reader who has not seen where will look for it in the wrong place.

**The variation of the curvature square.** Vary the connection, $G_{a,\imath}\mapsto G_{a,\imath}+\delta G_{a,\imath}$.
The curvature varies as a covariant derivative of the variation,
$\delta G_{a,\imath\jmath}=D_{\imath}\delta G_{a,\jmath}-D_{\jmath}\delta G_{a,\imath}$, and the colour index enters only
through the covariant derivative's commutator term. Integrating by parts,

$$
\delta\!\left(-\tfrac14\sum_{a,\imath\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}\right)
=\tfrac12\sum_{a,\imath}\delta G_{a,\imath}\sum_{\jmath} D_{\jmath} G_{a,\imath\jmath},
$$

so the coefficient of $\delta G$ is the left side of the equation. The step where the colour matters is the integration
by parts: $D_{\jmath}$ is not a total derivative, so the boundary term carries a commutator and the equation is
covariant rather than ordinary. In the abelian case the same integration by parts is an ordinary one and the equation
is $\partial_{\jmath} F_{\imath\jmath}=j_{\imath}$.

**The variation of the Dirac term.** Varying $\bar q_f$ gives the quark equation with $D$ in the triplet;
varying $q_f$ gives its conjugate. The colour matrix in the vertex is the same $T_a$ that sits in the covariant
derivative, which is what makes the source of the first equation the same object as the current of the second.

**The two variations are independent.** Varying $G$ and varying $q$ separately gives the two equations; varying both
together gives nothing new, because the density has no term that mixes the variations at second order — a statement
that the two equations are the whole content of the density.

**The Bianchi identity has no variation.** It follows from the definition of the curvature and the Jacobi identity:
$\sum_{\text{cyclic}}D_{[\imath}G_{\jmath\varkappa]}=0$ because the commutator of covariant derivatives is the
curvature. Writing it with the dual is the same identity contracted with $\epsilon$. It is therefore not an equation
and cannot be varied: it holds for every configuration, on shell or off.

**Why the derivation is short.** Because the algebra supplies the derivative and the variational calculus is standard.
The length of the article is in the consequences, not in the derivation, and the length of the *category* is in the
representation theory, which the derivation never touches.

## The Colour Current, Component by Component

The current $j_{a,\imath}=\sum_f\bar q_f\varepsilon_{\imath}\gamma_{\imath} T_aq_f$ is an octet of four-vectors, and a
reader who wants to see the colour at work should write one component.

**The singlet piece, and why it is not the source.** Contract the current with $T_a$ and trace:
$\sum_aT_{a,ij}j_{a,\imath}\propto(\bar q_i\gamma_{\imath} q_j-\tfrac1{N_c}\delta_{ij}\bar q_k\gamma_{\imath} q_k)$, which
is the colour-octet part of the quark bilinear. The singlet part $\bar q_k\gamma_{\imath} q_k$ does not couple to the
gluon, which is the statement that the gluon couples to colour and not to quark number. This is the exact counterpart
of the photon coupling to charge: the gluon couples to the octet part of the bilinear and is blind to the singlet.

**The three diagonal generators.** $T_3$, $T_8$ and the identity span the Cartan subalgebra. The current's components
along $T_3$ and $T_8$ are the two conserved colour "charges" of a coloured state, and they are the ones a classical
colour dynamics tracks. The other six components are the raising and lowering operators, and they change the colour
labels rather than measuring them.

**The generator's action on the current.** Because $D$ acts on the octet through $-if_{abc}$, the covariant
divergence of the current is $\partial_{\imath} j_{a,\imath}+g_sf_{abc}G_{b,\imath}j_{c,\imath}$. The second term is the
statement that the colour current precesses: a current along $T_3$ rotated by a field along $T_8$ acquires a component
along $T_2$, and so on. This is the field-theoretic version of the Wong precession of the trajectory article, and the
two are the same equation read at different levels of description.

**The sign, and why it is fixed.** The relative sign of the precession term and the field's own contribution is fixed
by the definition of $D$ and by the Bianchi identity; reversing it would make the total current's covariant divergence
nonzero and the theory inconsistent. The article on the strong force on a trajectory states the same convention, and
the two articles agree because both follow the origin article's convention section.

**The energy-momentum counterpart.** The colour current is the source of the field equation; the energy-momentum
tensor is the source of the gravitational one, and its covariant divergence is $g_s\sum_aG_{a,\imath\jmath}j_{a,\jmath}$.
The two statements together say that the field exchanges both colour and energy-momentum with the quarks, and that
neither exchange is zero.

## Gauss's Law, Solved and Unsoiled

The timelike component is a constraint, and the constraint has a solution that is worth writing because it is the
non-abelian analogue of Coulomb's law and it is *not* Coulomb's law.

**The abelian solution.** $\nabla\cdot\vec E=\rho$ gives $\vec E=\nabla\phi$ with $\nabla^2\phi=\rho$, so the field of
a point charge falls as $1/r^2$ and the potential as $1/r$.

**The non-abelian statement.** $\sum_iD_iG_{a,0i}=g_sj_{a,0}$ with $D_i$ containing $g_sf_{abc}G_{b,i}$. The
constraint is now a nonlinear equation for the field given the charge, and its solution depends on the field itself.
Two consequences follow immediately: the field of a colour source is not a superposition of the fields of its parts,
and the energy stored in the field of a separated pair is not the sum of two Coulomb energies.

**Why this is not confinement.** It is tempting to read the nonlinearity as a confining mechanism. It is not: the
constraint is a classical statement about a given configuration, and the configurations that solve it include
arbitrarily separated colour sources with finite energy in the classical theory. Confinement is a statement about the
quantum spectrum, and the constraint is compatible with a spectrum of coloured states.

**What the constraint does forbid.** A configuration with a net colour charge and no field: the constraint forces a
nonzero field wherever the charge density is nonzero, so a coloured source always drags a field with it. That is the
classical shadow of the statement that colour is never free, and it is weaker than confinement, which says that no
coloured state is asymptotic.

**The counting, restated.** Eight constraints (one per generator) minus the eight gauge parameters leaves zero
physical constraints; the counting that matters is the one on the components: four per colour, one constraint and one
gauge freedom removed, two physical. The arithmetic is the same as the photon's, replicated eight times, and the
constraint's nonlinearity does not change the count.

## The Abelian Limit, Term by Term

Every article in this category states its content twice, once strong and once abelian, and the limit is worth doing
term by term because it shows which of the structural statements survive.

| Strong statement | Abelian limit | Survives? |
|---|---|---|
| $D_{\jmath} G_{a,\imath\jmath}=g_sj_{a,\imath}$ | $\partial_{\jmath} F_{\imath\jmath}=j_{\imath}$ | the form, with the derivative ordinary |
| $D_{\imath} j_{a,\imath}=0$ | $\partial_{\imath} j_{\imath}=0$ | no: the current becomes conserved outright |
| $G_{a,\imath\jmath}$ has a commutator term | $F_{\imath\jmath}$ is a curl | no: the self-interaction disappears |
| Bianchi identity with $D$ | Bianchi identity with $\partial$ | yes, and it becomes trivial |
| Gauss's law is nonlinear | Gauss's law is linear | no: superposition holds only abelian |
| Two polarisations per colour | two polarisations | yes |
| $C_A$, $C_F$, $T_R$ | all set to zero or one | the colour bookkeeping vanishes |

**What the limit teaches.** Three of the category's structural statements — covariant conservation, self-interaction,
nonlinear Gauss — are non-abelian in the strict sense: they vanish when the structure constants do. The other four are
gauge-theoretic rather than non-abelian, and the electromagnetic category has them too. A reader who wants to know
what the colour *does* should read the first three rows; a reader who wants to know what gauge theory does should read
the rest.

**The limit's parameter.** There is no continuous parameter that takes QCD to QED while keeping the quarks: setting
$f_{abc}=0$ changes the group, not a coupling. The de-gauging limit of the case article is the other one, $g_s\to0$,
and it removes the field rather than the non-abelianity. The two limits are different and the category keeps them
apart.

## The Equation on a Background, and the Meaning of "Covariant"

**What "covariant" is doing in the sentence.** The equation's left side is a covariant divergence, so it is not zero
in components: $\partial_{\jmath} G_{a,\imath\jmath}\neq0$ in general. The Bianchi identity makes the *covariant*
divergence zero, and the difference between the two is the gluon's own current. A reader who writes the equation with
an ordinary divergence and calls it Yang–Mills has lost the self-interaction.

**The background-field split.** Write $G_{a,\imath}=\bar G_{a,\imath}+a_{a,\imath}$ with $\bar G$ a prescribed
background. The equation for the fluctuation contains the background's field strength and the fluctuation's own
commutator, and it is the starting point of the trajectory article's probe approximation. The split is a change of
variables and not a change of theory: the exact equation is recovered at $a=0$ for the background and at
$\bar G=0$ for the fluctuation.

**Why a background is where the classical limit lives.** A probe's trajectory is a solution of the equation in a
background that is not backreacted. The backreaction is the $\bar G$-dependent source term, and dropping it is the
probe approximation. The category states the approximation once, in the trajectory article, and this article's
equation is the exact object it approximates.

**The static limit.** For a time-independent configuration the equation splits into the constraint and a
three-dimensional equation for the spatial components, with the colour-electric field entering as a source for the
colour-magnetic one. The split is the same as the electromagnetic one, with the commutator terms added, and it is what
the fluid article uses to write the chart's momentum equation.

**What a solution means.** A configuration satisfying the three lines is a classical solution. It need not be a
physical state, need not be stable, and need not be asymptotically colour-singlet. The word "solution" in this
category is classical throughout, and the solutions article is explicit about which of its objects are exact
solutions and which are approximations.

## What the Equation Implies About the Spectrum, and What It Does Not

**What it implies.** The equation is the classical limit of the quantum theory, so every statement it makes is a
statement about the tree-level spectrum. It implies that the gluon is massless (a mass term would break the
invariance that produced the equation), that the quark's dispersion relation is $p^2=m_f^2$ with corrections from the
field, and that the two transverse polarisations propagate.

**What it does not imply.** It does not imply that the spectrum contains only singlets: that is a statement about the
quantum theory's Hilbert space and it requires the constraint's implementation at the quantum level, which is the
promotion article's subject. It does not imply asymptotic freedom: the equation is classical and scale-invariant, and
the running is a quantum effect. It does not imply a mass gap.

**The gap between equation and spectrum, named.** Three of the category's central results — confinement, the mass
gap, and the hadron spectrum — are properties of the quantum theory that no manipulation of this equation produces.
The category states this gap in four places and it is the same gap each time: the equation is exact and the spectrum
is not derived from it.

**The one exception.** The instanton is a solution of the *Euclidean* equation, and it is exact. The category's one
case of a classical configuration with a quantum consequence is the topological one, and the solutions article treats
it as such.

## Checks

**The index structure.** The equation's free indices are $a$ (adjoint) and $\imath$ (spacetime); the current's are the
same two. The contracted index $\jmath$ runs over the four spacetime directions and appears once up and once down in
the covariant divergence, with every index written low and the sign carried by $\varepsilon_{\mathrm{sgn}}$. The count of free
indices is two, on both sides.

**The dimension check.** $[G_{a,\imath\jmath}]=2$, $[D]=1$, so $[D G]=3$; $[j]=3$ and $[g_s]=0$. Both sides have
dimension three, which is the statement that the equation is marginal and the coupling dimensionless.

**The abelian reduction.** Setting $f_{abc}=0$ and $T_a=1$ gives $\partial_{\jmath} F_{\imath\jmath}=j_{\imath}$ and
$\partial_{\imath} j_{\imath}=0$. Both are the electromagnetic equations of motion, and the second is now a consequence of
the first rather than an independent statement — the same logical relation as in the strong case, with the extra term
absent.

**The conservation check.** Taking the covariant divergence of the equation and using the Bianchi identity gives
$D_{\imath} j_{a,\imath}=0$ identically. The check is that the Bianchi identity is the *only* input, so the conservation
law is a consequence of the geometry and not of the matter.

**The counting check.** Four components per colour, eight colours: thirty-two fields; eight first-class constraints
and eight gauge parameters; two physical polarisations per colour, sixteen in all. Every number in this sentence
appears in another article of the category and all of them agree.

**The sign check.** With the convention $D_{\imath}=\partial_{\imath}-ig_sG_{a,\imath}T_a$, the precession term in the
current's divergence is $+g_sf_{abc}G_{b,\imath}j_{c,\imath}$; flipping the sign of $g_s$ flips it and simultaneously
flips the vertex, so every observable is unchanged. The check is that the two flips cancel, which they do.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $G_{a,\imath}$ | the connection |
| $G_{a,\imath\jmath}$ | the curvature |
| $\tilde G_{a,\imath\jmath}$ | the dual curvature |
| $D_{\imath}$ | $\partial_{\imath}-ig_sG_{a,\imath}T_a$ on the triplet, $-if_{abc}$ on the octet |
| $j_{a,\imath}$ | the quark colour current |
| $q_f$ | one Dirac field per flavour |
| $T_a$, $f_{abc}$ | generators and structure constants |
| $g_s$ | the strong coupling |
| $\zeta$ | the gauge parameter |

## Summary

Three lines: the Yang–Mills equation with a triplet current, the covariant Dirac equation, and the Bianchi identity.
Two structural differences from electrodynamics, both traceable to $f_{abc}\neq0$: the current is covariantly
conserved rather than conserved, and Gauss's law is a first-class constraint whose algebra closes on the structure
constants. Nothing is added to the parent's equation, and nothing about confinement or the coupling's value is in it.

## Further Reading

- [The Yang–Mills Equation in Biquaternionic Form](the-yang-mills-equation-in-biquaternionic-form.html) — the variation, in full, for a general group.
- [The Dirac Equation in Biquaternionic Form](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-dirac-equation-in-biquaternionic-form.html) — the matter equation before the colour index is attached.
- [The Field Equations of the Standard Model](the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields.html) — the parent's system, of which these three lines are the colour block.
- [The Hamiltonian and the Constraints of Electrodynamics](the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint.html) — the constraint analysis where the algebra is trivial.
- [The Density and the Action of QCD](the-density-and-the-action-of-qcd-the-gauge-invariant-terms-and-the-theta-term.html) — the action these equations vary.
