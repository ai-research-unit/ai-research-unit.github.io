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
+\sum_f\bar q_f\Big(-i\sum_\imath\varepsilon_\imath\gamma_\imath D_\imath-m_f\Big)q_f
+\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
$$

with $D_\imath=\partial/\partial R_\imath-ig_sG_{a,\imath}T_a$ and
$G_{a,\imath\jmath}=\partial G_{a,\jmath}/\partial R_\imath-\partial G_{a,\imath}/\partial R_\jmath+g_sf_{abc}G_{b,\imath}G_{c,\jmath}$.

**What is particular about it.** This is not a new Lagrangian. It is the parent's colour block, with the parent's
electroweak covariant derivative replaced by the strong one, the scalar block dropped, and the quark written as a
Dirac field. A reader who has the parent's density can obtain this one by deleting rows; a reader who does not can
obtain it from the two definitions above and the four-term list of the previous article.

## The Curvature and the Connection

**The connection.** One field per generator, $G_{a,\imath}$ with $a=1,\dots,8$, assembled as
$\mathcal G_\imath=g_sG_{a,\imath}T_a$ in the triplet representation. The coupling sits in the connection, not in the
curvature's definition, which is why every vertex in the theory carries the same $g_s$.

**The curvature.** The commutator of covariant derivatives, written in components,

$$
G_{a,\imath\jmath}=\frac{\partial G_{a,\jmath}}{\partial R_\imath}-\frac{\partial G_{a,\imath}}{\partial R_\jmath}+g_sf_{abc}G_{b,\imath}G_{c,\jmath}.
$$

The first two terms are the abelian curl and are what the electromagnetic field strength is. The third is the whole
difference between this category and the electromagnetic one: it is the statement that the group does not commute, and
it produces every self-interaction the gluon has.

**The sign rule.** Every four-index sum in this article obeys $\sum_\imath X_\imath Y_\imath=-X\cdot Y$, and every
index is written low. A display copied into a text with a mostly-minus metric differs by the sign of every summed
pair; the physics does not change and the intermediate lines do.

**The Bianchi identity.** $\sum_\imath D_\imath\tilde G_{a,\imath\jmath}=0$, with $D$ acting on the octet through
$-if_{abc}$. It is an identity and not an equation of motion, and it is what makes the colour current's conservation
a consequence rather than a postulate.

## The Four Pieces

**The curvature square.** $-\tfrac14\sum G G$. Expanding it produces three kinds of term: quadratic in $G$ with two
derivatives (the gluon propagator's inverse), cubic with one derivative (the three-gluon vertex), and quartic with no
derivative (the four-gluon vertex). The coefficient $-\tfrac14$ is the normalisation that makes the quadratic part
canonical once $T_a$ is normalised by $\mathrm{Tr}(T_aT_b)=\tfrac12\delta_{ab}$.

**The quark kinetic term.** $\sum_f\bar q_f(-i\sum_\imath\varepsilon_\imath\gamma_\imath D_\imath)q_f$, one per
flavour, with $D$ in the triplet. Expanding $D$ gives the free Dirac term plus the quark–gluon vertex; there is no
second term to add, which is the content of the statement that the gauge principle fixes minimal coupling.

**The quark mass term.** $-\sum_f m_f\bar q_f q_f$. It is allowed here because the quark is vector-like after the
projection: both chiralities sit in the same $\mathrm{SU}(3)$ representation, so a bilinear that couples them is
invariant. The six masses are parameters of this category and inputs from the parent's Yukawa sector.

**The theta term.** $\theta_{\mathrm{QCD}}g_s^2/(32\pi^2)\sum G\tilde G$, with
$\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\jmath'\imath'}\epsilon_{\imath\jmath\imath'\jmath'}G_{a,\imath'\jmath'}$.
It is a total derivative: $\sum G\tilde G=\sum_\imath\partial_\imath K_\imath$ for the Chern–Simons current $K$.
Because it is a total derivative it contributes to no perturbative amplitude, and because the integral of the density
is $32\pi^2$ times an integer it is a genuine parameter of the theory and not a surface term that can be discarded.
The normalisation is fixed so that the action is $\theta_{\mathrm{QCD}}\varkappa$ with $\varkappa\in\mathbb Z$.

**Why the theta term is not optional.** It can be removed from the classical density by an axial rotation of the quark
fields, and that rotation is not a symmetry of the measure. The term therefore reappears, either as an angle or as a
phase in the fermion determinant, and the choice is a choice of bookkeeping rather than of physics. This is the
content of the section on strong CP in the gauge-identity article of this category.

## What Is Not in the Density

**The fixing term.** $-\tfrac1{2\zeta}\sum_{a,\imath}(\partial G_{a,\imath}/\partial R_\imath)^2$. It is not a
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
