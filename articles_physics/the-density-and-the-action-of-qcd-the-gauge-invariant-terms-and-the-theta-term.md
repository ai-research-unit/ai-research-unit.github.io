# __The Density and the Action of QCD: The Gauge-Invariant Terms and the Theta Term__

----> <a href="../articles_physics_simplified/the-density-and-the-action-of-qcd-the-gauge-invariant-terms-and-the-theta-term_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The QCD Lagrangian is a single line, and it is the Standard Model's colour block written out: the
curvature square of the octet, the covariant kinetic term of the triplet, the mass term of each flavour, and the theta
term. This article writes that line, defines every symbol in it, splits it into the free part and the vertices, and
states precisely which object does *not* belong to it — the gauge-fixing and ghost terms, which are the promotion's and
not the density's.

**The one-line statement.**

$$
\mathcal L_{\mathrm{QCD}}
=-\tfrac14\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
+\sum_f\bar q_f\Big(\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}-m_f\Big)q_f
+\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
$$

with $D_{\imath}=\partial/\partial R_{\imath}-ig_sG_{a,\imath}T_a$ and
$G_{a,\imath\jmath}=\partial G_{a,\jmath}/\partial R_{\imath}-\partial G_{a,\imath}/\partial R_{\jmath}+g_sf_{abc}G_{b,\imath}G_{c,\jmath}$.

**What is particular about it.** This is not a new Lagrangian. It is the parent's colour block, with the parent's
electroweak covariant derivative replaced by the strong one, the scalar block dropped, and the quark written as a
Dirac field. A reader who has the parent's density can obtain this one by deleting rows; a reader who does not can
obtain it from the two definitions above and the four-term list of the previous article.

## The Curvature and the Connection

**The connection.** One field per generator, $G_{a,\imath}$ with $a=1,\dots,8$, assembled as
$\mathcal G_{\imath}=g_sG_{a,\imath}T_a$ in the triplet representation. The coupling sits in the connection, not in the
curvature's definition, which is why every vertex in the theory carries the same $g_s$.

**The curvature.** The commutator of covariant derivatives, written in components,

$$
G_{a,\imath\jmath}=\frac{\partial G_{a,\jmath}}{\partial R_{\imath}}-\frac{\partial G_{a,\imath}}{\partial R_{\jmath}}+g_sf_{abc}G_{b,\imath}G_{c,\jmath}.
$$

The first two terms are the abelian curl and are what the electromagnetic field strength is. The third is the whole
difference between this category and the electromagnetic one: it is the statement that the group does not commute, and
it produces every self-interaction the gluon has.

**The sign rule.** Every four-index sum in this article obeys $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$, and every
index is written low. A display copied into a text with a mostly-minus metric differs by the sign of every summed
pair; the physics does not change and the intermediate lines do.

**The Bianchi identity.** $\sum_{\imath} D_{\imath}\tilde G_{a,\imath\jmath}=0$, with $D$ acting on the octet through
$-if_{abc}$. It is an identity and not an equation of motion, and it is what makes the colour current's conservation
a consequence rather than a postulate.

## The Four Pieces

**The curvature square.** $-\tfrac14\sum G G$. Expanding it produces three kinds of term: quadratic in $G$ with two
derivatives (the gluon propagator's inverse), cubic with one derivative (the three-gluon vertex), and quartic with no
derivative (the four-gluon vertex). The coefficient $-\tfrac14$ is the normalisation that makes the quadratic part
canonical once $T_a$ is normalised by $\mathrm{Tr}(T_aT_b)=\tfrac12\delta_{ab}$.

**The quark kinetic term.** $\sum_f\bar q_f(\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath})q_f$, one per
flavour, with $D$ in the triplet. Expanding $D$ gives the free Dirac term plus the quark–gluon vertex; there is no
second term to add, which is the content of the statement that the gauge principle fixes minimal coupling.

**The quark mass term.** $-\sum_f m_f\bar q_f q_f$. It is allowed here because the quark is vector-like after the
projection: both chiralities sit in the same $\mathrm{SU}(3)$ representation, so a bilinear that couples them is
invariant. The six masses are parameters of this category and inputs from the parent's Yukawa sector.

**The theta term.** $\theta_{\mathrm{QCD}}g_s^2/(32\pi^2)\sum G\tilde G$, with
$\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\jmath'\imath'}\epsilon_{\imath\jmath\imath'\jmath'}G_{a,\imath'\jmath'}$.
It is a total derivative: $\sum G\tilde G=\sum_{\imath}\partial_{\imath} K_{\imath}$ for the Chern–Simons current $K$.
Because it is a total derivative it contributes to no perturbative amplitude, and because the integral of the density
is $32\pi^2$ times an integer it is a genuine parameter of the theory and not a surface term that can be discarded.
The normalisation is fixed so that the action is $\theta_{\mathrm{QCD}}\varkappa$ with $\varkappa\in\mathbb Z$.

**Why the theta term is not optional.** It can be removed from the classical density by an axial rotation of the quark
fields, and that rotation is not a symmetry of the measure. The term therefore reappears, either as an angle or as a
phase in the fermion determinant, and the choice is a choice of bookkeeping rather than of physics. This is the
content of the section on strong CP in the gauge-identity article of this category.

## What Is Not in the Density

**The fixing term.** $-\tfrac1{2\zeta}\sum_{a,\imath}(\partial G_{a,\imath}/\partial R_{\imath})^2$. It is not a
physical term: it depends on the gauge parameter $\zeta$, it vanishes for a physical configuration read in a physical
representative, and its only function is to make the quadratic kernel invertible. A density that contained it would
be a density that depended on a choice.

**The ghost term.** $\sum_a\bar c_a(-\partial^2)c_a+\mathcal L_{cG}$, with the ghost in the adjoint and coupling
through $f_{abc}$. It is not a field of the theory; it is the Jacobian of the representative condition, and its
existence is a statement about the path integral.

**Why the boundary sits here.** Both terms exist because the quadratic kernel of the connection alone is not
invertible: the gauge orbit is a flat direction of the curvature square, and a propagator cannot be defined along a
flat direction. Lifting the flat direction requires choosing a representative, and choosing one requires a
determinant. Every step of that argument is a statement about an integral over configurations, not about the integrand
of a single one. The density of this article is what the force writes; the gauge-fixed action is what the quantisation
writes, and it belongs to
[The Promotion of the Gluon–Quark System](the-promotion-of-the-gluon-quark-system-mode-expansions-the-gauge-fixed-action-and-the-ghost.html).

**The four-piece count, stated honestly.** The category's density has four pieces. The *quantum* action used in
perturbation theory has five or six, depending on how the ghost–gluon term is counted. The difference is the
classical/quantum boundary, and a reader who counts pieces in two different articles and finds different numbers has
found the boundary and not an error.

## The Action and the Parameter Count

**The action.** $S=\int\mathrm d^4r\,\mathcal L_{\mathrm{QCD}}$, the integral of the density over the four-volume, with
the corpus's measure.

**The eight numbers.** $g_s$; the six masses $m_u,m_d,m_s,m_c,m_b,m_t$; and $\theta_{\mathrm{QCD}}$. The gauge
principle fixes minimal coupling and leaves the value of $g_s$ free — it says how the gluon couples, not how strongly.
The masses are inputs. The angle is a coefficient the equations do not fix.

**What the gauge principle does not do.** It does not fix $N_c$, it does not fix the value of $g_s$, and it does not
select the theta angle. Two of the eight numbers, and the number three itself, come from outside; the other
six are the parent's Yukawa sector read after the projection.

**The scale is not among the eight.** The classical density has no dimensionful parameter except the masses; the
quantum theory generates $\Lambda_{\mathrm{QCD}}$ from $g_s$ by dimensional transmutation, and the scale is a
consequence of the running and not an input. A reader who counts nine parameters has counted the scale and should not
have.

## What the Density Already Contains

**The equation of motion, unstated.** Varying the action gives the Yang–Mills equation with the quark current and the
quark equation; both are the next section's, and neither needs a new term.

**The vertices, unexpanded.** The three-gluon, four-gluon and quark–gluon couplings are already in the two expanded
terms; the Feynman rules are a rewriting, not an addition.

**The anomaly, latent.** The theta term's coefficient and the axial anomaly's coefficient are the same number read in
two places; that identity is not visible in the density and becomes visible in the measure.

## The Curvature Expanded, Term by Term

The one display that holds the whole non-abelian content is the square of the curvature. Expanding it is the shortest
way to see where the four vertices of the next articles come from, and to see that none of them is a choice.

**Write the curvature as two parts.** With $\mathcal G_{\imath}=g_sG_{a,\imath}T_a$,
$G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_sf_{abc}G_{b,\imath}G_{c,\jmath}$,
split it as $G^{(1)}+G^{(2)}$ with $G^{(1)}$ the abelian curl and $G^{(2)}$ the commutator term. Then

$$
\tfrac14\sum_{a,\imath\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
=\tfrac14\sum G^{(1)}G^{(1)}+\tfrac12\sum G^{(1)}G^{(2)}+\tfrac14\sum G^{(2)}G^{(2)} .
$$

**The first piece** gives the inverse propagator: two derivatives, quadratic in $G$, with the tensor structure
$k^2\delta_{\imath\jmath}-k_{\imath} k_{\jmath}$ in momentum space. It is the same operator as the photon's, and it is the
reason the free gluon has two polarisations.

**The second piece** is the three-gluon vertex: one derivative inside $G^{(1)}$ and two fields inside $G^{(2)}$, so
the vertex carries the momentum of one leg and the colour tensor $f_{abc}$. Its coefficient is fixed by the
$\tfrac12$ from the cross term and the $g_s$ from the commutator, which is why the vertex is proportional to $g_s$ and
not to $g_s^2$.

**The third piece** is the four-gluon vertex: no derivatives and four fields, so the vertex is a pure number times the
colour tensor $f_{abc}f_{cde}$ summed appropriately. Its coefficient is $g_s^2$, and this is the reason the gluon's
self-interaction grows with energy in a way the photon's does not.

**Why the split is not a choice.** Each of the three pieces has a different mass dimension in the fields and a
different number of derivatives, so no field redefinition can move weight between them. The only freedom is the
overall normalisation of $G_{a,\imath}$, and that is fixed by the canonical normalisation of the quadratic term.

**The abelian limit as a term count.** Setting $f_{abc}=0$ deletes the second and third pieces and leaves the first,
which is Maxwell. The category's central comparison is therefore a comparison of term counts: three in the strong
case, one in the electromagnetic, with the same first term.

## The Trace Normalisation, and Why It Fixes the Whole Bookkeeping

The factor $-\tfrac14$ looks like the electromagnetic one and is not quite: in the non-abelian case the trace over
generators supplies a second factor of one half, and getting the two halves right is the difference between a
canonical kinetic term and one off by two.

**The convention.** $\mathrm{Tr}(T_aT_b)=\tfrac12\delta_{ab}$ with $T_a=\digamma_{\mathrm{gmn},a}/2$ and
$\digamma_{\mathrm{gmn},a}$ the eight Gell-Mann matrices. This is the fundamental-representation normalisation $T_R=\tfrac12$
and it is a convention: a rescaling $T_a\mapsto\lambda T_a$ would move the normalisation into $g_s$.

**Where the factor enters.** With $\mathcal G_{\imath}=g_sG_{a,\imath}T_a$,
$\mathrm{Tr}(\mathcal G_{\imath}\mathcal G_{\jmath})=\tfrac12g_s^2\sum_aG_{a,\imath}G_{a,\jmath}$, so
$-\tfrac12\mathrm{Tr}(G_{\imath\jmath}G_{\imath\jmath})=-\tfrac14g_s^2\sum_aG_{a,\imath\jmath}G_{a,\imath\jmath}$ if
the curvature is written with $\mathcal G$. Writing the density in terms of $G_{a,\imath}$ with the coupling extracted
therefore requires the $-\tfrac14$ and the $1/g_s^2$ to cancel, which is why the article's display has $-\tfrac14$ and
no visible $g_s$ in the kinetic term. Both conventions are in use in the literature, and a reader comparing two texts
should compare the vertex coefficients, which are convention-independent once $g_s$ is defined.

**Why the normalisation matters for the theta term.** The topological density is normalised by the same trace:
$\int\sum_aG\tilde G=4\int\mathrm{Tr}(G\wedge G)=32\pi^2\varkappa$. A different $T_R$ would change the $32\pi^2$, and
with it the periodicity of the angle. The angle's period $2\pi$ is therefore a statement about the trace normalisation
as much as about the topology, and the two cannot be adjusted independently.

**The Casimirs follow.** $C_A=N_c$ from $f_{acd}f_{bcd}=C_A\delta_{ab}$ and $C_F=(N_c^2-1)/2N_c$ from
$\sum_aT_{a,ij}T_{a,kl}=C_F(\delta_{il}\delta_{jk}-\tfrac1{N_c}\delta_{ij}\delta_{kl})$. Both are functions of $N_c$
and of the normalisation, and the ratio $C_A/C_F=2N_c^2/(N_c^2-1)$ is normalisation-independent. That ratio is the one
number in the bookkeeping that no convention can move.

## The Theta Term: Three Readings of One Coefficient

The theta term is one line of the density and it has three readings, which is why it appears in four articles of the
category under four different names.

**As a coefficient.** $\theta_{\mathrm{QCD}}$ multiplies the topological density, so it is a parameter of the same kind
as a mass: a number the equations do not fix and a measurement must supply. Its bound, $|\bar\theta|\lesssim10^{-10}$,
comes from the neutron's electric dipole moment, and it is the smallest dimensionless number in the Standard Model.

**As a total derivative.** $\sum_aG\tilde G=\sum_{\imath}\partial_{\imath} K_{\imath}$ with $K$ the Chern–Simons current,
so the term contributes nothing to the equations of motion and nothing to any perturbative amplitude. This is the
reading that makes it look removable, and it is correct at the level of the classical density.

**As a phase in the measure.** The removal of the term by an axial rotation of the quarks changes the fermion
measure, because the rotation is anomalous. The term therefore reappears in the determinant, and the combination
$\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$ is the invariant. This is the reading that makes the term physical, and
it is the only one that survives quantisation.

**Why the three readings are consistent.** A total derivative is invisible to perturbation theory but not to
topology: the integral over a configuration with winding number $\varkappa$ is $32\pi^2\varkappa$, so the term is a
total derivative locally and a boundary term globally, and on a compactified configuration space the boundary term is
the whole physics. The instanton of the solutions article is the configuration that makes the distinction visible.

**The sign, and what it means.** Reversing the sign of $\theta$ reverses the sign of the CP-odd observables and leaves
the spectrum alone at $\theta=0$. The angle is therefore the one coefficient in the density whose value is a statement
about a discrete symmetry rather than about a strength.

**What the density cannot say about it.** Whether the angle is zero, and why. The article on strong CP states the two
available readings — a mechanism outside the category, or a fine-tuned initial condition — and the density is
compatible with both.

## Gauge Invariance, Verified on Each Piece

A density is a claim of invariance, and the claim is worth verifying on each of the four pieces because the
verification is where the coefficient of the theta term is fixed.

**The curvature square.** Under $G_{\imath}\mapsto\Omega G_{\imath}\Omega^{-1}+\Omega\partial_{\imath}\Omega^{-1}$ the
curvature transforms as $G_{\imath\jmath}\mapsto\Omega G_{\imath\jmath}\Omega^{-1}$, so the trace of the square is
invariant. The proof uses the cyclicity of the trace and nothing else; in the algebra's language it is the statement
that the colour trace is a scalar.

**The quark kinetic term.** With $q\mapsto\Omega q$ and $D_{\imath} q\mapsto\Omega D_{\imath} q$, the bilinear
$+\sum_{\imath}i\bar q\,\vec e_{\imath}\,(D_{\imath}q)\,\vec e_{\mathrm{spt}(\imath)}$ is invariant because $\Omega^{-1}\Omega=1$. The invariance of the vertex is the same
statement read at first order in the parameter, and it is the reason the vertex's colour matrix is $T_a$ and not some
other combination.

**The mass term.** Invariant because the triplet index is contracted with its conjugate and no derivative appears. A
mass term is a singlet by construction, which is why it can be written at all.

**The theta term.** Invariant because $G\tilde G$ is the trace of a four-form and the transformation acts by
conjugation on both factors. Additionally it is a total derivative, and that is a second, stronger statement: an
invariant that integrates to a topological number.

**What fails and is therefore absent.** The gluon mass, the cubic term $G^3$ written as an independent monomial (it
is not invariant on its own; only the combination inside the curvature square is), the four-fermion operators, and any
term with an odd number of triplet indices uncontracted.

**The check that ties it to the vertices.** Invariance of the curvature square at second order in the parameter gives
the Ward-like identity that the three-gluon vertex's longitudinal part cancels against the ghost's. The density
therefore already contains the seed of the Slavnov–Taylor identity, and the regulator article harvests it.

## The Action, and What an Action Adds to a Density

**The integral.** $S=\int\mathrm d^4r\,\mathcal L_{\mathrm{QCD}}$ over the four-volume with the corpus's measure. The
density is local; the action is not, in the sense that it is an integral over a region and therefore depends on the
region's boundary.

**What the boundary does.** Varying the action produces a boundary term unless the variation vanishes there, and for
the curvature square the boundary term is the one that makes the theta term's integral a topological invariant. A
reader who varies the density alone gets the equation of motion and misses the boundary term that distinguishes a
winding-number sector from another.

**Why the action and not the density is exponentiated.** The path integral's weight is $e^{iS}$, so the object that
enters the quantum theory is the integral. This is why the theta term, whose density is a total derivative, can still
affect the quantum theory: its integral is not zero on a configuration with nonzero winding.

**What the action does not add.** No new parameter and no new term. The promotion article adds the fixing and ghost
terms, and those are the quantisation's, not the action's. The action of this article is exactly the integral of the
density above, and the difference between the two articles is the difference between an integrand and an integral
together with the measure.

**The units, stated once.** With $h=c=1$ the action is dimensionless and the density has dimension four. The
corpus writes the measure so that $S$ is dimensionless in these units; a reader restoring the action constant
multiplies the density by $2\pi$ and the exponent by $2\pi i$, which is the same statement.

## The Parameter Count, and the Three It Does Not Contain

The count is eight, and three numbers that a reader might expect are not in it. Each absence has a reason and the
reasons are different.

**$N_c$ is not a parameter.** It is a property of the group, and the group is imported. Counting it as a parameter
would be counting the algebra's dimension as a coupling.

**$\Lambda_{\mathrm{QCD}}$ is not a parameter.** It is generated by the running from $g_s$ and the renormalisation
scale, by dimensional transmutation. Its value is a consequence and it is scheme-dependent.

**$C_F$, $C_A$, $T_R$ are not parameters.** They are functions of $N_c$ and of the trace normalisation. Two of the
three are conventions once $N_c$ is granted and the third follows.

**The mass ordering is not a parameter either.** The six masses are six numbers; their ordering is a feature of the
values and not an independent input. The category can state the hierarchy and cannot explain it.

**What the count would be in the parent.** Nineteen, of which eleven are deleted by the projection. The two counts
are printed side by side in the origin article, and their difference is the projection's whole content.

**What the count would be with a scalar.** Eleven or more, depending on how many Yukawa couplings were kept. The
child has no scalar, so the count stops at eight, and this is the sharpest single difference between the child's
density and the parent's.

## Checks

**The term count.** Four pieces; three vertices inside the curvature square plus the quark–gluon vertex inside the
kinetic term; four independent vertices in all. The Feynman-rules article prints the same four, and the counts agree.

**The dimension count.** $[G]=1$, $[G_{\imath\jmath}]=2$, $[q]=\tfrac32$, $[g_s]=0$. Then $[G^2]=4$, $[\bar qDq]=4$,
$[\bar qq]=3$ with $m$ supplying one, $[G\tilde G]=4$. All four pieces are marginal or relevant, and none is
irrelevant at this order.

**The colour-tensor count.** The three-gluon vertex carries one $f_{abc}$; the four-gluon vertex carries a product of
two structure constants contracted in one of three ways, of which two are independent after the Jacobi identity. The
Feynman-rules article prints both, and the count of independent colour structures is two.

**The trace check.** $\mathrm{Tr}(T_aT_b)=\tfrac12\delta_{ab}$ gives $C_F=\tfrac43$ at $N_c=3$;
$f_{acd}f_{bcd}=C_A\delta_{ab}$ gives $C_A=3$; the ratio is $\tfrac94$. All three appear again in the one-loop
article, and the ratio's value is the reason antiscreening wins.

**The theta normalisation check.** $\int\sum G\tilde G=32\pi^2\varkappa$ with $\varkappa\in\mathbb Z$ gives a
periodicity of $2\pi$ in $\theta$ from the coefficient $\theta g_s^2/32\pi^2$. A different normalisation of the trace
would change $32\pi^2$ and the period with it, so the two are checked together.

**The invariance check.** Each piece is invariant on its own, as section 9 verifies; no piece requires a compensating
term elsewhere.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $G_{a,\imath}$ | the connection, eight components |
| $G_{a,\imath\jmath}$ | the curvature, $\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_sf_{abc}G_{b,\imath}G_{c,\jmath}$ |
| $\mathcal G_{\imath}$ | $g_sG_{a,\imath}T_a$, the connection in the triplet |
| $\tilde G_{a,\imath\jmath}$ | the dual curvature |
| $T_a=\digamma_{\mathrm{gmn},a}/2$ | the generators |
| $f_{abc}$ | the structure constants |
| $g_s$ | the strong coupling |
| $\theta_{\mathrm{QCD}}$, $\bar\theta$ | the vacuum angle and the invariant combination |
| $\varkappa$ | the winding number |
| $K_{\imath}$ | the Chern–Simons current |
| $\zeta$ | the gauge parameter, absent from the density |

## Summary

The density is one line in four pieces: the curvature square, the covariant quark kinetic term, the mass term per
flavour, and the theta term. The curvature's third term — the structure-constant product — is what makes the theory
non-abelian, and it is where the three- and four-gluon vertices live. The fixing and ghost terms do not belong here:
they exist because the quadratic kernel is not invertible on an orbit, which is a statement about the path integral.
Eight parameters remain, the scale is not one of them, and the one coefficient the equations cannot fix is the angle.

## Further Reading

- [The Fields and Admissible Terms of QCD: The Octet, the Triplet, and the Dimension-Four List](the-fields-and-admissible-terms-of-qcd-the-octet-the-triplet-and-the-dimension-four-list.html) — the four pieces derived from the census rule.
- [The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet, and the Feynman Rules](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html) — the same density with the fixing and ghost terms and the full vertex table.
- [The Yang–Mills Equation in Biquaternionic Form](the-yang-mills-equation-in-biquaternionic-form.html) — the variation of the first piece.
- [The Minimal Coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html) — why the covariant derivative has the form it has.
- [The Theta Parameter and Strong CP in Biquaternionic Form](the-theta-parameter-and-strong-cp-in-biquaternionic-form.html) — the angle's normalisation, periodicity and physical status.
