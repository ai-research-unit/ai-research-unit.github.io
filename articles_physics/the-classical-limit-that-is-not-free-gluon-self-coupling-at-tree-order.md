# __The Classical Limit That Is Not Free: Gluon Self-Coupling at Tree Order__


----> <a href="../articles_physics_simplified/the-classical-limit-that-is-not-free-gluon-self-coupling-at-tree-order_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The corner.** Corner 1, the classical limit, coordinate $\varepsilon_{\mathrm{cls}}\to0$. The two previous articles priced the move
and described the kind of number it prints. This one asks what survives of the density when the move is taken, and
the answer is not the free theory.

**The term it exploits.** The curvature square, $\tfrac14G_{a,\imath\jmath}G_{a,\imath\jmath}$, contains three pieces when it is
expanded: the quadratic one that gives the propagator, the three-gluon vertex with coefficient $g_sf_{abc}$, and the
four-gluon vertex with coefficient $g_s^2f_{abc}f_{ade}$. None of the three carries a power of the action constant. The corner deletes the
loop corrections to their coefficients and keeps the vertices themselves, so the surviving density is interacting.

**The number it prints.** The gluon's own colour charge against the quark's: $C_A/C_F=3/(4/3)=9/4=2.25$. A gluon
couples to a gluon with two and a quarter times the weight with which it couples to a quark, and that ratio is a tree
number the corner cannot delete.

**What it refuses.** It refuses the word "Maxwell". It refuses superposition, because the classical equations are
nonlinear and two solutions do not add. It refuses a free Fock space, because a free Fock space is built from a
quadratic density and this one is not quadratic. And it refuses the vacuum of the abelian theory, in which the field
carries no charge and therefore cannot source itself.

**The answer.**

$$
\boxed{\;\mathcal L_{\text{tree}}=-\tfrac14G_{a,\imath\jmath}G_{a,\imath\jmath}
\;=\;-\tfrac14(\partial_{\imath} A_{a,\jmath}-\partial_{\jmath} A_{a,\imath})^2
-g_sf_{abc}(\partial_{\imath} A_{a,\jmath})A_{b,\imath}A_{c,\jmath}
-\tfrac14g_s^2f_{abc}f_{ade}A_{b,\imath} A_{c,\jmath} A_{d,\imath}A_{e,\jmath},
\qquad \frac{C_A}{C_F}=\frac94\;}
$$

**Standing.** The structure constants are those of the imported $\mathfrak{su}(3)$ and every printed colour index is
imported. $C_A=3$ and $C_F=\tfrac43$ are the Casimirs of the adjoint and the triplet. The coupling is
$\alpha_s=g_s^2/4\pi=0.1179$ at $M_Z$, and at tree order it is a constant.

## The Density and the Action from the Force

**The expansion, term by term.** Write $G_{a,\imath\jmath}=\partial_{\imath} A_{a,\jmath}-\partial_{\jmath} A_{a,\imath}+g_sf_{abc}A_{b,\imath} A_{c,\jmath}$
and square it. The square has three kinds of term: the derivative squared, which is the kinetic term; the cross term
between the derivative and the bilinear, which is the three-gluon vertex; and the bilinear squared, which is the
four-gluon vertex. The counting is $1+2+1=4$ terms from a square of three, and the two interaction terms are the ones
the abelian case does not have.

**Why the abelian case has none.** In $\mathrm{U}(1)$ the structure constants vanish, so both interaction terms carry
a factor of $f_{abc}$ and both are zero. Maxwell's density is the first term alone, which is why the classical limit of
electrodynamics is a linear theory of one field with no self-interaction. The whole difference between the two
classical limits is one tensor: $f_{abc}$, nonzero for the imported colour group and zero for the imported
electromagnetic one.

**What the vertices cost at tree order.** The three-gluon vertex is order $g_s$ and the four-gluon vertex order
$g_s^2$. So a tree amplitude with one four-gluon vertex carries one power of the loop weight
$\alpha_s/\pi$ relative to a tree amplitude built from two three-gluon vertices, even though neither amplitude has a
loop. That is the precise sense in which the corner's tree theory already contains the corner's price: the price
appears as a coupling, not as a loop count.

**The colour weights.** Contracting the vertices with external gluons gives the adjoint Casimir $C_A=3$ for the
three-gluon vertex and $C_A$ again for the four-gluon vertex in the appropriate channel; contracting the quark–gluon
vertex gives $C_F=\tfrac43$. The ratio $9/4$ is therefore not a dynamical statement but a bookkeeping one: the
gluon's charge under its own group is larger than the quark's, and larger by a rational number.

**The current that sources the field.** Varying the tree action gives
$D_{\imath} G_{\imath\jmath,a}=g_s\left(i\bar q\,\vec e_{\jmath}\,T_a\,q\,\vec e_{\mathrm{spt}(\jmath)}\right)$ with $D_{\imath,ac}=\partial_{\imath}\delta_{ac}+g_sf_{abc}A_{b,\imath}$. Moving the
structure-constant term to the right-hand side produces an effective current
$j_{\jmath,a}=i\bar q\,\vec e_{\jmath}\,T_a\,q\,\vec e_{\mathrm{spt}(\jmath)}-f_{abc}G_{b,\jmath\imath}A_{c,\imath}$, whose second term is the gluon's own contribution. So the
field sources itself, and the statement "the source is the matter current" is false at tree order in this category and
true in the abelian one.

**What the action's variation does not produce.** It does not produce a mass term: a mass term $m^2A_{a,\imath} A_{a,\imath}$
would break the gauge invariance that the density's four pieces are built to have, and the Proca obstruction is the
category's first article's subject. It does not produce a theta term either; that term is a separate piece with its own
coefficient and its own article in this corner.

## The Field Equation

**The equation, and its nonlinearity.** The classical equation is $D_{\imath} G_{\imath\jmath,a}=g_s\left(i\bar q\,\vec e_{\jmath}\,T_a\,q\,\vec e_{\mathrm{spt}(\jmath)}\right)$, and
the covariant derivative contains the field. So the equation is nonlinear in $A$ even when the right-hand side is zero.
The vacuum equations of this category have nontrivial solutions, and that is a statement about the equation and not
about its quantization.

**Superposition, and why it fails.** In Maxwell's theory two solutions add because the equation is linear. Here they
do not: the sum of two solutions fails the equation by a term proportional to $g_sf_{abc}A_{b}A_{c}$. The failure is
first order in the coupling, so it is not a small correction to a linear law; it is the absence of the law.

**Gauss's law and the constraint.** The time component of the equation is a constraint,
$D_{\imath} G_{\imath0,a}=g_s\left(i\bar q\,\vec e_{0}\,T_a\,q\,\vec e_{\mathrm{spt}(0)}\right)$, and it is first class: its bracket with itself closes on the
structure constants. That closure is the classical statement of the non-abelianity, and it survives the corner. In
the abelian case the same bracket closes on zero and the constraint is a single abelian statement.

**What the equation says about a static source.** A static colour charge produces a Coulomb-like field only in the
linearised approximation. The nonlinear terms are of the same order as the linear one at distances where
$g_sA/\nabla A$ is of order one, and that distance is set by the size of the source and not by the action constant. The corner
therefore has no exact Coulomb solution for a coloured source, and this is the difference the corner 3 articles develop
into a whole ledger.

## The Solutions

**Plane waves do not solve it.** A plane wave $A_{a,\imath}\epsilon_{\imath} e^{ikx}$ solves the free equation and fails the
full one by a term quadratic in the amplitude. So the corner's solution set does not contain the free wave as an exact
element, only as a leading term of a nonlinear expansion. That is the classical face of the statement that the gluon
is not free.

**What does solve it.** The known exact classical solutions are special: the self-dual configurations, the
Wu–Yang monopole, the plane-wave solutions of the null-field type, and the instanton in Euclidean signature. Each
exists because a cancellation makes the nonlinear terms vanish or become total derivatives, and each is a solution of
the corner's equation with the corner's coupling.

**The energy of a static field, and the sign of the interaction.** For a static configuration the energy is
$\int\mathrm d^3x\,\tfrac12(E_{a,\imath})^2$ plus the magnetic part, and the cross terms between two separated colour
sources are not the abelian ones: the adjoint charges contract with $f_{abc}$ as well as with $\delta_{ab}$, so the
interaction of two colour sources depends on their colour orientations and not only on their magnitudes. The corner
prints this as a matrix of interactions rather than a product of charges.

**Why the classical solution set is small.** A nonlinear equation with a non-compact symmetry group has few closed-form
solutions, and the corpus's solution article collects them. The corner's point is the converse: the smallness of the
closed-form set is a consequence of the self-coupling the corner kept, so a reader who expects Maxwell's solution
inventory here has misidentified the corner's density.

## The Applications

**Plane waves that precess.** The classical equations admit plane-wave solutions, and the colour vector of a wave
rotates as it propagates: the precession's rate is $g_s$ times the amplitude, so over one wavelength the phase is
$g_sA\lambda$. At $\alpha_s(M_Z)=0.1179$, $g_s=\sqrt{4\pi\alpha_s}=1.22$; at $6.54\times10^{-20}$, $g_s=1.83$. A classical wave
whose amplitude makes $g_sA\lambda=1$ is nonlinear by order one, and the corner's coupling makes that amplitude small
in energy units but not in field units.

**Superposition fails by a computable amount.** Two solutions do not add. The field of the sum carries cross terms from
$G^2$ whose coefficients are $g_s$ for the three-field piece and $g_s^2$ for the four-field one. At $g_s=1.22$,
$g_s^2=1.48$: the contact interaction between two waves is of the same order as the waves' own energy density, and
there is no regime in which it is a correction.

**What the applications establish.** A classical limit whose coupling is $1.22$ and whose nonlinearity is order one,
against a Maxwell limit whose coupling is $0.086$ and whose nonlinearity is a $10^{-4}$ correction. The corner is the
same cut in both theories; the difference is the size of what the cut leaves behind.

## The Diagram and the Cross Section

**Two tree vertices, no loop.** The density's expansion carries a three-gluon vertex of weight $g_s f_{abc}$ and a
four-gluon vertex of weight $g_s^2 f_{abe}f_{cde}$. Both are tree: neither is a loop correction, and neither is deleted
by $\varepsilon_{\mathrm{cls}}\to0$. The four-gluon vertex's colour weight is $C_A=3$, so the contact interaction is not suppressed
relative to exchange.

**The counting that follows.** A tree amplitude with $n$ external gluons carries $g_s^{n-2}$ and a colour factor of
order $C_A^{n/2}$. At $n=4$ the weight is $g_s^2C_A=1.48\times3=4.44$, larger than one: the four-gluon amplitude is not
a small perturbation of anything, it is the leading classical scattering, and the corner prints it as such.

**What the corner refuses here.** A tree-level cross section small in $g_s$. The expansion parameter of the classical
theory is $g_s$ itself, $1.22$ at the pole, and an expansion in $1.22$ is not an expansion. The loop weight of the
first article is small; the tree coupling is not, and the two numbers are different objects.

## The Particular Cases

**Pure Yang–Mills, where the corner is the whole theory.** At $N_f=0$ the quark rows are deleted and the tree density
is the curvature square alone. The classical limit is then exactly the classical Yang–Mills theory, self-coupled, with
one parameter $g_s$. The case is the corner's clean statement, and it is the one place where the corner's tree theory
is a named theory in its own right.

**The de-gauging case, where the corner becomes free.** Sending $g_s\to0$ deletes both vertices, and what remains is
the quadratic piece: a free vector field with $2$ polarisations, eight times over. The de-gauged case is the corner's
opposite: the corner keeps the vertices and deletes the loops, and de-gauging deletes the vertices and keeps the loops
of a free theory, which are trivial. The two operations commute, and the composite is the free layer.

**The quenched case, which does not touch the vertices.** Quenching removes the fermion determinant and keeps the
valence lines, so it changes the loop content and leaves the tree vertices alone. The corner and the case are therefore
independent on this axis, which is why the previous article could price one against the other without double counting.

**What the corner cannot borrow from QED.** A reader may try to import Maxwell's superposition, its Coulomb solution,
or its statement that the field carries no charge. All three fail here, and each fails for the same reason: the
structure constant is not zero. The import is not an approximation with an error; it is a different tensor's algebra.

## Checks

1. **The term count.** Squaring a three-term curvature gives $1+2+1=4$ structures, of which $2$ are interactions,
   against $1+0+0=1$ structure in the abelian case.
2. **The coupling orders.** The three-gluon vertex is $\mathcal O(g_s)$ and the four-gluon vertex $\mathcal O(g_s^2)$,
   so two three-gluon vertices and one four-gluon vertex differ by $1$ power of $g_s$, not by a loop.
3. **The charge ratio.** $C_A/C_F=3/(4/3)=9/4=2.25$.
4. **The coupling's value.** $\alpha_s=g_s^2/4\pi$ gives $g_s=\sqrt{4\pi\times0.1179}=1.218$ at the $Z$ pole, and
   $g_s^2=1.482$.
5. **The superposition failure.** Two solutions' sum misses the equation by $g_sf_{abc}A_{b}A_{c}$, which is first order
   in $g_s$; at $g_s=1.218$ and unit fields the defect is $1.218$ times the structure constant, which is not small.
6. **The de-gauged polarisation count.** $2$ transverse polarisations per adjoint direction times $8$ directions give
   $16$ gluon degrees of freedom, the number the thermodynamics uses.

## Summary

Corner 1 deletes the loop's correction to the curvature square's coefficient and keeps the curvature square's
vertices, so its classical limit is self-coupled Yang–Mills and not Maxwell. The three-gluon vertex is order $g_s$ and
the four-gluon vertex order $g_s^2$, both with no action constant, and the gluon's charge under its own group is
$C_A/C_F=9/4$ times the quark's.

The corner refuses superposition, an exact Coulomb solution for a coloured source, a free Fock space, and the abelian
statement that the field carries no charge. Each refusal has the same cause: the structure constant is nonzero, so the
classical equations are nonlinear.

That nonlinearity is what makes the rest of this plan necessary. Corner 2's non-relativistic limit has to work with a
potential that is only Coulombic in a controlled approximation, corner 3's double cut has to keep a precessing colour
vector, and corner 6 lives entirely in the region where the nonlinear terms are as large as the linear one.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $G_{a,\imath\jmath}$ | the field strength, with the structure-constant term |
| $A_{a,\imath}$ | the gluon field, adjoint index imported |
| $f_{abc}$ | the structure constants, nonzero here and zero abelian |
| $g_s$ | the strong coupling, $1.218$ at $M_Z$ |
| $C_A$, $C_F$ | the adjoint and triplet Casimirs, $3$ and $\tfrac43$ |
| $j_{\jmath,a}$ | the effective current, matter plus gluon |
| $N_f$ | the flavour number, zero in pure Yang–Mills |

## Further Reading

- [The Density and the Action of QCD](../articles_physics/the-density-and-the-action-of-qcd-the-gauge-invariant-terms-and-the-theta-term.html). The four pieces and the theta normalisation.
- [The Field Equation of QCD](../articles_physics/the-field-equation-of-qcd-the-yang-mills-equation-with-a-colour-current.html). The equation this article's density varies to.
- [The Solutions of QCD](../articles_physics/the-solutions-of-qcd-instantons-the-theta-vacuum-and-the-solitons.html). The small set of closed-form solutions.
- [The Sixteenfold Weight](../articles_physics/the-sixteenfold-weight-alpha-s-over-pi-and-the-worst-classical-limit-in-the-corpus.html). The price of the cut this article takes.
- [The Particular Cases of QCD](../articles_physics/the-particular-cases-of-qcd-pure-yang-mills-the-chiral-limit-and-heavy-quarks.html). Pure Yang–Mills and de-gauging.
