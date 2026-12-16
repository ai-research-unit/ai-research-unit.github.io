# __The Gauge Identity, the Anomaly and the Axioms of the Massless-Traceless Case: A Classical Trace That Vanishes__

----> <a href="../articles_physics_simplified/the-gauge-identity-the-anomaly-and-the-axioms-of-the-massless-traceless-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The gauge identity, the anomalies and the framework's axioms are the parent's. What does
$\mu_{\Xi}=0$ change in them?

**The answer.**

$$
\boxed{\;\text{the Ward identity and the gauge anomaly are untouched; and the scale anomaly becomes the *entire* trace of the stress tensor on the traceless hyperplane, because the classical trace vanishes there identically.}\;}
$$

**The three statements.** First, the BRST complex is the parent's: the gauge fixing, the ghosts, the
transformations and the Slavnov–Taylor identities do not refer to a scalar mass, so nothing in them moves.
Second, the gauge anomaly cancels exactly as in the parent, because the fermion content is vector-like and no
representation changed. Third, the scale anomaly is cleaner here than anywhere else in the corpus: on the
traceless hyperplane the classical stress tensor is traceless, so every nonzero trace is anomalous, and the
anomaly is the only carrier of the scale.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=0$, at one loop for the anomaly's coefficients.

**Position.** The identity article of *Biquaternion Universe Primordial Model Massless-Traceless*. It states the
three inherited objects and the one statement that the case makes sharper; it does not re-derive the BRST
complex or the anomaly's coefficient.

## The Gauge Identity

**The complex.** The gauge fixing $-\tfrac{1}{2\zeta}\operatorname{tr}(\partial A)^{2}$ and the ghost pair with
its kinetic term and its $A c\bar c$ vertex are the parent's. The BRST transformations are

$$
sA_{\imath}=D_{\imath}c,
\qquad
sc=\tfrac{i}{2}g_{4}\{c,c\},
\qquad
s\bar c=\frac{1}{\zeta}\partial_{\imath}A_{\imath},
\qquad
s\Xi=i[c,\Xi],
$$

and none of the four refers to $\mu_{\Xi}$. So the nilpotency, the ghost number and the physical subspace are the
parent's.

**The identities.** The Slavnov–Taylor identities and the Ward identities of the connection's longitudinal part
follow from the complex and from the gauge invariance of the measure. Both are the parent's statements, and the
scalar's mass parameter is not in them. The consequence the case needs is the one the parent uses: the
longitudinal part of the connection's self-energy is transverse-consistent, so the three-polarisation count in
the one-loop coefficient is legitimate.

**Why the case cannot break them.** A Ward identity is a statement about the gauge symmetry of the action. The
deletion removes an $\mathrm{SU}(4)$-invariant monomial, so the symmetry is intact and the identities are
intact. A case that broke the gauge symmetry — a fixed background, a constraint, a gauge-non-invariant
truncation — would have to re-derive them; this one does not.

## The Gauge Anomaly

**The statement.** The triangle anomaly cancels because the fermion content is one quartet and its conjugate:

$$
\sum_{\text{Weyl}}A(R)=\operatorname{tr}\bigl(T_{a}\{T_{b},T_{c}\}\bigr)\Big|_{\mathbf4}
-\operatorname{tr}\bigl(T_{a}\{T_{b},T_{c}\}\bigr)\Big|_{\bar{\mathbf4}}=0 .
$$

This is the parent's cancellation and the case inherits it character for character: the fermion content did not
move, and a scalar mass coefficient cannot enter a triangle of fermions.

**The consequences that carry over.** The angle $\theta_{4}$ is physical in the sense the parent establishes —
it is not removable by a chiral rotation — and its coefficient is quantised by the same argument. The
non-renormalisation of the $\theta$ term is the parent's and is not affected by a scalar's mass.

**What would have changed it.** A change in the fermion content, a chiral rotation with a nonzero anomaly
coefficient, or a case that deleted a fermion. None of those is this case.

## The Scale Anomaly

**The classical trace.** For a four-dimensional theory with a potential, the stress tensor's trace is

$$
T_{\imath,\imath}=4V-\sum_{\imath}\xi_{i}\frac{\partial V}{\partial\xi_{i}}
$$

on a constant background. For the case's potential, on the traceless hyperplane $s=0$,

$$
T_{\imath,\imath}\Big|_{s=0}=4\Bigl(\lambda_{1}\operatorname{tr}\Xi_{0}^{4}+\lambda_{2}(\operatorname{tr}\Xi_{0}^{2})^{2}\Bigr)
-4\Bigl(\lambda_{1}\operatorname{tr}\Xi_{0}^{4}+\lambda_{2}(\operatorname{tr}\Xi_{0}^{2})^{2}\Bigr)=0 .
$$

So the classical theory is *exactly* scale invariant in the fifteen's sector — not approximately, not up to the
mass, but identically, because there is no mass term to contribute the $2\mu_{\Xi}\operatorname{tr}\Xi^{2}$ that
the parent's trace carries. Off the hyperplane the trace is $2\mu_{s}s^{2}$, the trace mode's contribution, and
it vanishes with $s$.

**The anomaly.** At one loop the trace is nonzero:

$$
T_{\imath,\imath}=\frac{\beta(g_{4})}{2g_{4}}\operatorname{tr}F_{\imath\jmath}F_{\imath\jmath}
+\sum_{\imath}\beta_{\lambda_{i}}\mathcal O_{\lambda_{i}}
+\gamma_{\Xi}\,\operatorname{tr}\bigl(\Xi D^{2}\Xi\bigr)+\dots
$$

with the beta functions of the coupling and of the four quartics and the scalar's anomalous dimension. Every term
on the right is a loop effect, and every term is what generates the scale: $\beta_{g}\neq0$ gives the running,
$\beta_{\lambda}\neq0$ gives the quartic's drift, $\gamma_{\Xi}\neq0$ gives the wave-function's.

**Why the case's version is sharper.** In the parent the classical trace already has a piece,
$2\mu_{\Xi}\operatorname{tr}\Xi^{2}$, so "the trace is anomalous" is a statement about a correction. Here the
classical trace vanishes on the hyperplane, so the anomaly is the whole trace: the scale is anomalous in the
strict sense, and there is no classical piece for it to correct. That is the anomaly's version of the
transmutation statement, and the two are the same fact seen from the stress tensor and from the potential.

**The check.** The anomaly's integrated form relates the trace to the beta functions, and the same beta functions
appear in the running of $\alpha_{4}$ and in the coefficient $A$. A computation that found a nonzero classical
trace on the hyperplane would have to find a dimensionful parameter there; there is none.

## The Axioms

The framework's axioms are unchanged and the case touches none of them:

- **The $i$ of the commutator.** The canonical commutation relation's $i$ is an independent axiom of the
  framework, not a derived object. The case's promotion uses it as the parent does.
- **The trace form.** The invariant form on the algebra, $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$, is
  the one that normalises every trace in the case, including the $\operatorname{tr}\mathbb 1=4$ that gives the
  trace mass $4\mu_{s}$.
- **The dimension.** Four, with one time. The case's scale invariance is a four-dimensional statement and would
  read differently in another dimension.
- **One coupling, one angle, one scale.** The case has one coupling ($g_{4}$), one angle ($\theta_{4}$) and one
  classical scale ($\mu_{s}$), and the axioms do not add a fourth.

## The Ward Identity in Components

**The statement.** For an unbroken gauge theory the Slavnov–Taylor identity for the connection's two-point
function reads $k_{\imath}\Pi_{\imath\jmath,ab}(k)=0$, i.e. the self-energy is transverse in the adjoint, and the
connection stays massless at every order. The case's gauge group is $\mathrm{SU}(4)$, unbroken at $\Xi=0$, and
the identity is the parent's word for word: no coefficient in it carries $\mu_{\Xi}$, because $\mu_{\Xi}$ is a
scalar mass and the identity is a consequence of the gauge symmetry alone.

**What a scalar background would do.** At $\Xi=\xi\mathsf U_{\mathrm{dir}}\neq0$ the identity changes character: the fifteen
connections split into the unbroken ones and the broken ones, and for the broken ones the transverse projector
is replaced by $k_{\imath}k_{\jmath}/k^{2}-\delta_{\imath\jmath}$ plus a longitudinal piece proportional to the would-be
Goldstone's coupling. That is the standard Higgs mechanism and it is the parent's, not the case's — the case's
contribution is that at $\Xi=0$ there is no background to split anything. The point is worth stating because it
is the one place where "the case has no Higgs mechanism" can be read off an identity rather than a spectrum.

**The check.** $\Pi_{\imath\jmath,ab}(0)=0$ for an unbroken group, so the connection's mass is zero at every order
in the loop expansion; the identity is not a tree-level accident. In the case this is exactly the statement that
$\sum_{a}w_{a}=\text{const}$ in the coefficient article is the *sum* of the masses, not their vanishing: the
individual $w_{a}$ are zero at $\Xi=0$ and the identity is satisfied trivially.

## The Classical Trace on the Hyperplane

**The stress tensor's trace.** For a classically scale-invariant theory the trace of the stress tensor vanishes
on the equations of motion; for a theory with dimensionful couplings it does not. The case's dimensionful
parameters are $\mu_{s}$ (a mass) and the five quartics (dimensionless). So the classical trace is

$$
T_{\imath,\imath}=\mu_{s}\,\partial_{\imath}\bigl(\text{the trace's current}\bigr)+\text{(improvement terms)},
$$

and it does **not** vanish identically, because $\mu_{s}\neq0$. What vanishes is the *fifteen's* contribution:
with $\mu_{\Xi}=0$ the fifteen's part of the trace is a total derivative plus the improvement term of a
conformally coupled scalar, and on the hyperplane, where $s=0$, even $\mu_{s}$'s term is zero.

**The boxed claim, unpacked.** "The scale anomaly becomes the *entire* trace of the stress tensor on the
traceless hyperplane, because the classical trace vanishes there identically" — the qualifier is doing the work.
On the hyperplane $s=0$, so the $\mu_{s}$ term vanishes; off it, at $s\neq0$, the classical trace is nonzero and
the anomaly is a correction to it, not the whole. A reader who quotes the claim without the qualifier will
conclude that the case is classically conformal, which it is only on a submanifold of field space.

**The anomaly's coefficient.** It is $\beta(g_{4})/(2g_{4})\,F^{2}$ plus the scalar and fermion
contributions, and it is the parent's: the deletion removes a mass, and a mass does not enter a beta
function's one-loop coefficient for a dimensionless coupling. So the case's anomaly is the parent's anomaly, and
the case's novelty is entirely in the *classical* trace's vanishing on the hyperplane — a statement about
dimensions and not about loops.

## What the Article Does Not Do

It does not re-derive the BRST complex or the anomaly's coefficient, which are the parent's and the anomaly
article's. It does not compute the trace anomaly's numerical value, which the effective-action article does for
the gauge density. And it does not claim that the case's scale invariance survives the loop: the whole point is
that it does not.

## Checks

1. The BRST transformations and the identities contain no $\mu_{\Xi}$.
2. The gauge anomaly cancels by the quartet–conjugate pair, as in the parent.
3. $T_{\imath,\imath}=4V-\sum\xi\partial_{\xi}V$ vanishes on $s=0$ for the two-quartic potential.
4. Off the hyperplane the classical trace is $2\mu_{s}s^{2}$.
5. The one-loop trace is the sum of the beta functions' terms and the anomalous dimension's.
6. The case's classical trace vanishes identically, so the anomaly is the entire trace.
7. The axioms — the $i$, the trace form, the dimension, the one-coupling count — are untouched.

## Summary

The case inherits the gauge identity and the gauge anomaly without a change, because neither refers to a scalar
mass and the fermion content did not move. What it makes sharper is the scale anomaly: on the traceless
hyperplane the classical stress tensor is exactly traceless, so the entire trace is anomalous and the anomaly is
the only carrier of the scale — the stress-tensor face of the same transmutation that the effective potential
performs.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $s$ | the BRST operator |
| $T_{\imath,\imath}$ | the stress tensor's trace |
| $\beta_{g}$, $\beta_{\lambda_{i}}$, $\gamma_{\Xi}$ | the beta functions and the scalar's anomalous dimension |

## Further Reading

- [Anomalies and Anomaly Cancellation](anomalies-and-anomaly-cancellation.html). The triangle and the angle.
- [The Gauge Identity, the Anomaly and the Axioms of the Traceless-Yukawa Case](the-gauge-identity-the-anomaly-and-the-axioms-of-the-traceless-yukawa-case.html). The same three objects, one deletion over.
- [The Machinery Under the Primordial Action](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html). The trace, the ghosts and the loop.
