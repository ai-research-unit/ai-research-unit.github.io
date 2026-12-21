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
$j^{5}_{\imath}=\sum_f\varepsilon_{\imath}\bar q_f\,e_{\imath}q_f\,\vec e_z\vec e_{\mathrm{spt}(\imath)}$ is conserved classically.

**The quantum statement.** It is not conserved:

$$
\sum_{\imath}\frac{\partial j^{5}_{\imath}}{\partial R_{\imath}}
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

**The trace anomaly.** $\Theta_{\imath,\imath}=(\beta_{g_s}/2g_s)\sum GG+\sum_fm_f(1+\gamma_{m_f})\bar q_fq_f$, the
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

## The Ward Identity and Its Non-Abelian Replacement

**The abelian identity.** In QED the Ward identity $k_{\imath}\Gamma_{\imath}(p,p-k)=S^{-1}(p)-S^{-1}(p-k)$ follows from
the gauge invariance of the effective action, and its consequence is the transversality of the vacuum polarisation and
the equality $Z_1=Z_2$.

**The non-abelian replacement.** In QCD the identity acquires a ghost term:
$k_{\imath}\Gamma_{a,\imath}(p,p-k)=g_sT_a\bigl[S^{-1}(p)-S^{-1}(p-k)\bigr]+\text{ghost}$, because the gauge
transformation's parameter is a field. The extra term is not a correction; it is what restores the identity's
consequence.

**The identity for the three-gluon vertex.** $k_{\imath}\Gamma_{3g,\imath\jmath\rho}=g_sf_{abc}\bigl[\Sigma_{\jmath\rho}(k_2)-\Sigma_{\jmath\rho}(k_3)\bigr]$, with $\Sigma$ the transverse part of the inverse
propagator. The longitudinal part of the vertex is fixed by the propagator's transverse projection.

**Why the ghost is the price.** The non-abelian gauge transformation is $G\mapsto\Omega G\Omega^{-1}+\Omega\partial \Omega^{-1}$,
and the inhomogeneous term's derivative structure is not the same as the abelian one. The ghost carries
the difference, and its coupling through $f_{abc}$ is the statement.

**What the identities enforce.** That the four vertices' renormalisations are equal to the wavefunction's:
$Z_1/Z_3=Z_{3g,1}/Z_3=Z_{4g,1}/Z_3=1$ up to higher orders. The equality is why there is one coupling.

**What they do not enforce.** The gauge parameter's renormalisation is unphysical, and the ghost's wavefunction is
gauge-dependent. The identities relate the physical combinations and leave the rest free, which is the statement that
the gauge-fixing term is a choice.

**The consistency with the one-loop article.** The coefficient $b_0$ contains no $\zeta$, and the statement is the
identities' simplest consequence. A reader who computes $b_0$ in a general gauge and finds $\zeta$ has made an error in
the ghost's contribution.

## The Triangle Diagram, Computed

**The diagram.** One axial current and two vector currents at one loop, with a fermion circulating. Its divergence is
what the anomaly's coefficient is, and the computation is the category's one exact perturbative result that is not a
running.

**The result.** $\partial_{\imath} j^5_{\imath}=\dfrac{g_s^2N_f}{16\pi^2}\sum_aG_{a,\imath\jmath}\tilde G_{a,\imath\jmath} +2\sum_fm_f\left(-i\bar q_fi\,q_f\,\vec e_z\right)$,
and the first term is not multiplied by any coupling that could make it small.

**Why the coefficient is exact.** Adler and Bardeen showed that the anomaly's coefficient receives no corrections
beyond one loop: the diagram's divergence is fixed by the topology of the fermion triangle, and higher-loop diagrams
renormalise the currents but not the anomaly. The statement is the theorem that makes the anomaly a
non-perturbative statement accessible to a one-loop computation.

**The normalisation, and where $16\pi^2$ comes from.** From the trace over the loop momentum and the fermion's two
values: $1/(4\pi)^2=1/16\pi^2$. The factor $N_f$ is the number of flavours circulating; the factor $g_s^2$ is the
two vertices' coupling.

**Why the vector current is safe.** The triangle with three vector currents vanishes by the antisymmetry of the
trace, which is the statement that the colour current has no anomaly. QCD's fermion content is vector-like, so the
cancellation is automatic; in the full Standard Model it is a constraint on the content and it holds per generation.

**What the anomaly does to the axial $\mathrm{U}(1)$.** It breaks the symmetry that would have produced a ninth
Goldstone boson. The $\eta'$ is the would-be Goldstone, and its mass is the anomaly's measure — the subject of the next
section.

**The anomaly in the algebra's language.** The topological density is a total derivative, so the anomaly is the
statement that a classically conserved current's divergence is a total derivative with a nonzero integral. The algebra
writes the density; the topology supplies the integral; and the coefficient is the trace's.

## The $\mathrm{U}(1)$ Problem, and the $\eta'$

**The problem.** With $N_f$ massless flavours the chiral symmetry is $\mathrm{SU}(N_f)_L\times\mathrm{SU}(N_f)_R\times \mathrm{U}(1)_A$.
Spontaneous breaking of the first factor gives $N_f^2-1$ Goldstones; breaking of the $\mathrm{U}(1)_A$
would give one more, and the spectrum has none.

**The resolution.** The $\mathrm{U}(1)_A$ is not a symmetry of the quantum theory: the anomaly breaks it explicitly.
There is no Goldstone boson because there is no spontaneously broken symmetry, and the $\eta'$ is massive for that
reason.

**The mass relation.** The Witten–Veneziano relation,

$$
m_{\eta'}^2=\frac{2N_f}{f_\pi^2}\chi_t ,
$$

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

ties the $\eta'$'s mass to the topological susceptibility. With $N_f=3$, $f_\pi=3.0062\times10^{-21}$ and
$\chi_t\approx1.1968\times10^{-81}$, the relation gives $m_{\eta'}\approx3.1043\times10^{-20}$ against the measured
$3.1304\times10^{-20}$. The agreement is the category's one quantitative success in the topological sector.

**Why the relation works in the large-$N_c$ limit.** The derivation assumes that the anomaly's contribution is
suppressed by $1/N_c$, which is the large-$N_c$ counting. At $N_c=3$ the suppression is approximate and the relation
holds to about ten per cent.

**What the relation tells a reader.** That the $\eta'$'s mass is a topological quantity, not a quark-mass one. The
pions' masses come from the quark masses; the $\eta'$'s comes from the vacuum's topology. The two mechanisms are
different and the spectrum's pattern is the evidence.

**The $\mathrm{U}(1)_A$ restoration at high temperature.** Above the chiral transition the anomaly's effect is
expected to weaken, and the $\eta'$'s mass to fall. The statement is a prediction of the topological picture and the
lattice tests it.

## The Theta Angle, in Numbers

**The parameter.** $\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$, the invariant combination. Only $\bar\theta$ is
physical, because an axial rotation can move the angle between the two terms.

**The bound.** A nonzero $\bar\theta$ induces a neutron electric dipole moment
$d_n\approx\bar\theta\times2.5234\times10^{15}$. The measured bound
$|d_n|<1.5140\times10^{5}$ gives $|\bar\theta|<10^{-10}$.

**Why the bound is a problem.** Nothing in the category fixes $\bar\theta$; it is a parameter like a mass. The
parameter's value is smaller than any other dimensionless number in the Standard Model by eight orders of magnitude,
and the smallness is unexplained.

**The two readings.** Either a mechanism outside the category sets it to zero — the axion, which promotes the angle to
a field and relaxes it — or the initial condition is fine-tuned. The category states both and adopts neither.

**The experimental signature.** A nonzero $\bar\theta$ also shifts the $\eta'$'s mass and the nucleon's mass splittings,
but the electric dipole moment is the sharpest probe and the only one with a bound at the $10^{-10}$ level.

**What the angle does at $\bar\theta=\pi$.** The vacuum's CP symmetry is restored at $\theta=\pi$, and the spectrum
has a degeneracy that the $\theta=0$ vacuum does not. The statement is a consistency check on the theta vacuum's
construction and it is verified on the lattice.

**The lattice's contribution.** The topological susceptibility and the $\theta$-dependence are computed on the lattice,
and the results are the inputs to the axion's mass and to the $\eta'$ relation. The category's quantitative statements
in this sector are all lattice-mediated.

## The Axioms, Condition by Condition

**Analyticity.** The correlation functions are analytic in the external momenta away from the cuts. Perturbatively the
statement is trivial; non-perturbatively it is the spectral representation's existence and it is not proven.

**Invariance.** The correlation functions are invariant under the Euclidean group and under the internal symmetries,
with the anomalies understood as the measure's. The statement holds at every order and is expected non-perturbatively.

**Reflection positivity.** The correlation functions, reflected through a time-slice, define a positive inner product.
The lattice satisfies it exactly at finite spacing; the continuum's status is the reconstruction theorem's hypothesis.

**Clustering.** Widely separated regions are decorrelated. The statement is what the theta vacuum's superposition
supplies, since a single winding sector would not cluster.

**The mass gap.** Not an axiom, but the property whose absence would make the reconstruction trivial. QCD is expected
to have one and the proof is a Millennium Problem.

**What QCD satisfies and what it does not.** Perturbatively, all five; non-perturbatively, the first three are
expected and the last two — the reconstruction and the mass gap — are open. The article states the ledger, and the
ledger is the reason the non-perturbative sector is described by the lattice rather than by a theorem.

**Why the axioms are in this article.** Because they are the precise version of "the theory exists", and the
category's three structural statements — the anomaly, the gauge identity, the theta angle — are all statements that
presuppose a measure. The axioms are the measure's specification.

## Checks

**The identity check.** $Z_1/Z_3=1$ at one loop, and $Z_1/Z_2=\tilde Z_1/\tilde Z_3$. The check is the Slavnov–Taylor
identity's consequence and it is verified in the $\overline{\mathrm{MS}}$ scheme.

**The anomaly check.** The triangle's coefficient is $N_f/16\pi^2$ times $g_s^2$, with no higher-order correction. The
check is Adler–Bardeen's theorem and the agreement with the $\pi_{0}\to2\gamma$ rate.

**The $\eta'$ check.** $m_{\eta'}^2=(2N_f/f_\pi^2)\chi_t$ gives $m_{\eta'}\approx3.1043\times10^{-20}$ against the
measured $3.1304\times10^{-20}$, a ten per cent agreement consistent with the large-$N_c$ truncation.

**The theta check.** $|d_n|\lesssim\bar\theta\times2.5234\times10^{15}$ and
$|d_n|<1.5140\times10^{5}$ give $|\bar\theta|<10^{-10}$. The arithmetic is one multiplication.

**The vector-current check.** The triangle with three vector currents vanishes, so the colour current has no anomaly.
The check is the trace's antisymmetry and it holds for any vector-like content.

**The axiom check.** Reflection positivity holds exactly on the lattice at finite spacing; the other conditions are
verified order by order in perturbation theory. The check is the reconstruction theorem's hypothesis list.

**The consistency check with the solutions article.** The instanton's axial-charge violation is $2N_f$, matching the
anomaly's integral; the theta period is $2\pi$ in both articles; the $\eta'$ mass appears in both with the same value.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Gamma_{a,\imath}$ | quark–gluon vertex |
| $Z_1$, $Z_2$, $Z_3$ | renormalisation constants |
| $j^5_{\imath}$ | axial current |
| $\tilde G_{a,\imath\jmath}$ | dual field strength |
| $\bar\theta$ | the invariant vacuum angle |
| $\chi_t$ | topological susceptibility |
| $m_{\eta'}$ | the $\eta'$ mass |
| $d_n$ | neutron electric dipole moment |
| $f_\pi$ | pion decay constant |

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
