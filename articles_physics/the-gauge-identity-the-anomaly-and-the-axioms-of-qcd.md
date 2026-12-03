# __The Gauge Identity, the Anomaly, and the Axioms of QCD__

----> <a href="../articles_physics_simplified/the-gauge-identity-the-anomaly-and-the-axioms-of-qcd_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Three statements hold the quantised category together, and none of them is an equation of motion. The
gauge identity relates the renormalisations and makes the gauge parameter unphysical. The anomaly says that one
symmetry of the classical density is not a symmetry of the measure, and it is the reason the ninth Goldstone boson does
not exist. The axioms say what kind of object the measure is, and where the construction stops. This article states
all three, and states the one place where they meet: the theta angle.

**Why these belong in one article.** Because they are the same computation read three ways. The triangle diagram's
coefficient is the anomaly's; the anomaly's integral is the topological charge's normalisation; and the theta angle is
the coefficient that the anomalous rotation moves. A reader who meets them in three places will not see that they are
one number, and a reader who meets them here will.

## The Gauge Identity

**The Slavnov–Taylor identities.** The non-abelian generalisation of the Ward identity: for every Green function, a
relation between the divergence of a gluon leg and a difference of ghost-inserted functions. The derivation is the
BRST invariance of the gauge-fixed action, and the content is that the longitudinal part of every gluon amplitude
cancels against the ghost contribution.

**What they protect.** The transversality of the vacuum polarisation, hence the gauge-independence of the one-loop
coefficient; the equality of the renormalisation constants, $Z_1/Z_3=\tilde Z_1/\tilde Z_3$, which is what makes a
single coupling renormalise the three- and four-gluon vertices consistently; and the decoupling of the unphysical
polarisations from every physical amplitude.

**What breaks without them.** If the identity failed, the theory would have as many couplings as vertices after
renormalisation and would not be a gauge theory at all. The check that it holds is one of the strongest internal
consistency tests of any QCD calculation, and a numerical disagreement with it is a bug and not a discovery.

**The physical-state condition.** A physical state is a class of the BRST cohomology at ghost number zero. This is the
non-abelian replacement for the Gupta–Bleuler condition, and it is what implements the quartet mechanism: the
longitudinal gluon, the timelike gluon, the ghost and the antighost form a quartet whose members cancel, so no
combination of them is physical.

## The Anomaly

**The classical statement.** With $N_f$ massless quarks the density has the chiral symmetry of the previous section's
effective theory, $\mathrm{SU}(N_f)_L\times\mathrm{SU}(N_f)_R$, and in addition a singlet axial symmetry
$\mathrm{U}(1)_A$ that rotates all flavours together. The singlet current
$j^{5}_\imath=\sum_f\bar q_f\varepsilon_\imath\gamma_\imath\gamma_5q_f$ is conserved classically.

**The quantum statement.** It is not conserved:

$$
\sum_\imath\frac{\partial j^{5}_\imath}{\partial R_\imath}
=\frac{g_s^2N_f}{16\pi^2}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
$$

up to the normalisation convention, with the coefficient of the topological density fixed by the triangle diagram and
therefore by the same trace that normalises the theta term. The divergence is a total derivative, so the charge
$Q_5=\int j^5_0$ changes only when the configuration's winding number changes: an instanton absorbs the charge.

**Why the ninth Goldstone boson is absent.** If $\mathrm{U}(1)_A$ were spontaneously broken along with the chiral
$\mathrm{SU}(N_f)_A$, the spectrum would contain a light pseudoscalar singlet in addition to the octet. The anomaly
breaks the symmetry explicitly, so no Goldstone boson is required, and the would-be boson — the $\eta'$ — acquires a
mass from the topological susceptibility. Its mass is large, of order the QCD scale, and that is the anomaly's most
direct experimental signature.

**Why the vector current is safe.** The colour current is anomaly-free because the quark content is vector-like: the
triangle coefficient is a difference between the left-handed and right-handed contributions, and a Dirac quark
contributes equally to both. The axial current has no such cancellation. This asymmetry between the vector and the
axial case is the whole content of the statement that QCD is a consistent gauge theory while its axial symmetry is
broken.

**The trace anomaly.** $\Theta^\imath_\imath=(\beta_{g_s}/2g_s)\sum GG+\sum_fm_f(1+\gamma_{m_f})\bar q_fq_f$, the
quantum trace of the energy-momentum tensor. The same beta coefficient appears here as in the running, and it is what
makes the proton's mass a strong-interaction number rather than a sum of quark masses.

## The Theta Angle

**Where it sits.** $\theta_{\mathrm{QCD}}$ multiplies the topological density; an axial rotation of the quarks shifts it
by the rotation angle while leaving the physics unchanged, and the rotation also shifts the phase of the mass
determinant. Only the combination
$\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$ is physical.

**The bound.** A nonzero $\bar\theta$ induces a neutron electric dipole moment of order
$d_n\sim e\bar\theta m_\pi^2/m_N^3$, and the measurement bounds $|\bar\theta|\lesssim10^{-10}$. The smallness is a
statement about the *measure* and not about the equations: nothing in the density sets $\bar\theta$ to zero, and the
category therefore records it as a parameter whose value is unexplained.

**The two readings the category offers.** Either $\bar\theta$ is zero by a mechanism the category does not contain —
the axion, which promotes the angle to a field and relaxes it — or it is a fine-tuned initial condition. The axion
reading is developed in the effective-theory section; the fine-tuning reading is recorded in the neighbouring-objects
shelf as an external programme.

## The Axioms

**What the axioms are.** The Osterwalder–Schrader conditions: a set of properties a Euclidean correlation function
must satisfy for a quantum field theory to exist. Reflection positivity, Euclidean invariance, the cluster property and
the growth bound.

**How QCD measures against them.** Perturbatively, every condition can be verified order by order. Non-perturbatively,
the lattice formulation provides a measure — the compact link variables with the Haar measure — and the continuum limit
is a subsequential limit of correlations. The corpus states the limit as a limit and not as the definition of an
integral, because no measure on the continuum configuration space has been constructed in four dimensions.

**Where the construction stops.** At the Gribov horizon and at the continuum limit. The first says the perturbative
representative is local and not global; the second says the non-perturbative definition is a limit of lattice theories
rather than a measure. Both are honest boundaries, and neither is a defect of this category in particular.

## Summary

The gauge identity ties the renormalisations together and makes the gauge parameter unphysical; the anomaly breaks the
singlet axial symmetry, removes the ninth Goldstone boson and gives the $\eta'$ its mass; the axioms say what the
measure is and where the construction stops. The theta angle is the point where all three meet: it is moved by the
anomalous rotation, its coefficient is the triangle's, and its smallness is a fact about the measure that the category
records and does not explain.

## Further Reading

- [The Gauge Identity, the Anomaly, and the Axioms of Electrodynamics](the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics.html) — the same three statements in the abelian case, where the ghost is absent.
- [Anomalies and Anomaly Cancellation](anomalies-and-anomaly-cancellation.html) — the triangle coefficient, the singlet current and the cancellation conditions.
- [The Trace Anomaly: The Same Coefficient Read as a Quantum Trace](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html) — the beta coefficient in the energy-momentum trace.
- [The Theta Parameter and Strong CP in Biquaternionic Form](the-theta-parameter-and-strong-cp-in-biquaternionic-form.html) — the angle, its periodicity, and the bound.
- [Continuum Yang–Mills Without a Measure](continuum-yang-mills-without-a-measure-correlations-reconstruction-and-the-subsequential-limit.html) — the axioms and the limit stated carefully.
