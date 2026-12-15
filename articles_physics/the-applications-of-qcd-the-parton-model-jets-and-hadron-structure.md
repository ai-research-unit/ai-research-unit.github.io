# __The Applications of QCD: The Parton Model, Jets, and Hadron Structure__


----> <a href="../articles_physics_simplified/the-applications-of-qcd-the-parton-model-jets-and-hadron-structure_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Four applications exhaust what this category predicts about the world: deep inelastic scattering, jet
cross sections, the hadron's partonic content, and the chiral condensate. Each is a place where the perturbative
result of sections 9–13 meets data, and each is written in the corpus as an article of its own. This article states
what each application is, which of the category's numbers it uses, and what it does not do.

**Why the section exists separately from the diagram section.** Because a diagram is a number and an application is a
comparison. The diagram section computes an amplitude; this one states what observable is built from it, what is
measured, and where the perturbative description runs out.

**The one-line statement.** Four predictions, three of them with a measured counterpart, and one — the bound state —
with none.

## The Parton Model and Deep Inelastic Scattering

**The observable.** A lepton scatters off a hadron and the cross section is measured as a function of the momentum
transfer $Q^2$ and the Bjorken variable $x$. The parton model's claim is that at large $Q^2$ the cross section is the
incoherent sum over partons carrying momentum fraction $x$, each scattering as if free.

**What the category supplies.** The partonic cross section from the tree amplitudes of section 10 — the QED vertex
times the quark's charge squared, with the colour sum giving $N_c$ where a colour-averaged quantity is wanted — and the
running that makes "as if free" a statement about $Q^2$ rather than an assumption.

**What the category does not supply.** The parton distributions. They are non-perturbative, they are measured, and
their $Q^2$ dependence is the only part the category computes: the Dokshitzer–Gribov–Lipatov–Altarelli–Parisi
evolution equations, which follow from the same splitting functions that make the jets.

**The signature of the category.** Bjorken scaling holds up to logarithmic corrections, and the logarithms are the
running. A theory with no running would scale exactly; this one scales *almost*, and the almost is the measurement
that first established the coefficient's sign.

## Jets

**The observable.** A hard process is never observed as a fixed number of partons. It is observed as clusters of
hadrons whose number and momenta are stable under soft and collinear splittings, and the cross section for those
clusters is finite by the Bloch–Nordsieck and Kinoshita–Lee–Nauenberg theorems.

**What the category supplies.** The tree amplitudes for the partonic subprocesses, the divergences that make a
fixed-parton cross section infinite, and the cancellation that makes the jet cross section finite. The
$\mathcal O(\alpha_s)$ correction to a jet rate is the first place where the one-loop coefficient of section 12 and
the real-emission diagrams must be added, and the cancellation between them is a check on both.

**The $R$ ratio.** The cleanest jet-adjacent number in the category: the cross section into hadrons over the cross
section into muons, $R=N_c\sum_fQ_f^2$ at leading order, with the measured staircase $2$, $10/3$, $11/3$, $5$ across
the flavour thresholds. It is the measurement that establishes $N_c=3$ most directly, and the residual excess of order
$\alpha_s/\pi$ is the running made visible.

## Hadron Structure and the Bound-State Problem

**The observable.** The proton's mass, spin and charge radius; the pion's decay constant; the form factors.

**What the category supplies.** Nothing from first principles. The bound-state problem — solving the equation for a
colour-singlet configuration of three quarks and a gluon field — is not solved perturbatively, and the category has no
non-perturbative solver. The lattice supplies numerical answers, and the category quotes them.

**The one decomposition it does supply.** The mass. $\langle\Theta_{\imath,\imath}\rangle$ separates into a quark-mass
piece and a trace-anomaly piece, and the second dominates: most of the proton's mass is the energy of the gluon field
and not the sum of the quark masses. That statement follows from the same coefficient as the running, and it is the
category's sharpest qualitative result about a hadron.

**The honest statement.** A reader looking for a derivation of the proton mass in this category will find a
decomposition and a lattice number, and the article on hadron structure says so before presenting either.

## The Chiral Condensate

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The observable.** The order parameter of the broken chiral symmetry, of order $-2\times5.452\times10^{-61}$, extracted
from the Gell-Mann–Oakes–Renner relation and from the lattice.

**What the category supplies.** Its role, not its value. The condensate is what breaks
$\mathrm{SU}(N_f)_L\times\mathrm{SU}(N_f)_R$, what makes the pions Goldstone bosons, and what gives the quark a
constituent mass of order $9.803\times10^{-21}$ rather than its current mass of a few.

**What it does not supply.** The dynamics that forms it. The gap is the same gap as the bound-state problem's: a
non-perturbative condensation is not visible at any order of the perturbation series, which is precisely why it is
called non-perturbative.

## The Partonic Cross Section, Written Out

The parton model's content is one formula, and the formula is worth printing because every application in this article
is a variation on it.

**The hard cross section.** For a lepton pair annihilating into a quark pair, the partonic cross section is

$$
\sigma(e_{+}e_{-}\to q_f\bar q_f)=\frac{16\pi^3\alpha_u^2}{3s}N_c\,Q_f^2\Bigl(1+\frac{\alpha_s}{\pi}\Bigr),
$$

with $N_c$ from the colour sum, $Q_f$ the quark's electric charge, and the bracket the first QCD correction. The colour
factor is a count and not a coupling: it says that a quark has three states the lepton can produce, and it is the
cleanest measurement of three in the category.

**The hadronic cross section.** At a hadron collider the same partonic cross section is convoluted with parton
distributions $f_{i/H}(x,\mu^2)$, one per parton and hadron, and summed over parton species:

$$
\sigma(H_1H_2\to X)=\sum_{\imath,j}\int\mathrm dx_1\,\mathrm dx_2\,f_{i/H_1}(x_1,\mu^2)f_{j/H_2}(x_2,\mu^2)\,
\sigma_{ij}(x_1x_2s,\mu^2).
$$

**What the factorisation theorem supplies, and what it does not.** It supplies the statement that the cross section
factorises into a hard part computable in the category and a soft part that is not, with the dependence on the
factorisation scale $\mu$ cancelling between the two at each order. It does not supply the distributions themselves.
That split — theorem for the hard part, measurement for the soft part — is the category's answer to the question of
what it can predict about a hadron.

**The deep-inelastic structure functions.** With $x$ the Bjorken variable and $Q^2$ the momentum transfer, the
leading-order expression is $F_2(x,Q^2)=\sum_fQ_f^2\,x\,q_f(x,Q^2)$, a charge-weighted sum over parton distributions.
The Callan–Gross relation $2xF_1=F_2$ follows from the partons having spin one half, and its violation at order
$\alpha_s$ is one of the category's quantitative successes: the measured violation matches the computed coefficient.

**Why the leading order is already a test.** Because the parton model's picture is that the photon scatters off a
single quark as if it were free, and the category's justification for "as if free" is asymptotic freedom. A theory
with a Landau pole would have no regime in which the picture applies, and the observation of scaling would have been
evidence against it rather than for it.

## The Splitting Functions and the Evolution

The distributions depend on the scale, and the dependence is computed. The computation is one of the category's two
places where a leading-logarithm result is exact enough to compare with data.

**The four splitting functions at leading order.** With $z$ the momentum fraction carried into the splitting and
$C_F=\tfrac43$, $C_A=3$, $T_R=\tfrac12$:

$$
P_{qq}(z)=C_F\left[\frac{1+z^2}{(1-z)_+}+\tfrac32\delta(1-z)\right],
\qquad
P_{qg}(z)=T_R\bigl[z^2+(1-z)^2\bigr],
$$
$$
P_{gq}(z)=C_F\frac{1+(1-z)^2}{z},
\qquad
P_{gg}(z)=2C_A\left[\frac{z}{(1-z)_+}+\frac{1-z}{z}+z(1-z)\right]+\tfrac{11}{6}C_A\delta(1-z).
$$

**What each function says.** $P_{qq}$ is a quark emitting a gluon and keeping a fraction $z$; $P_{qg}$ is a gluon
splitting into a quark pair; $P_{gq}$ is a quark radiating a gluon and leaving a fraction $z$ to the gluon; $P_{gg}$ is
a gluon splitting into two gluons, with the $11/6$ the piece the gluon's own self-coupling contributes and the $-2/3N_f$
that quarks contribute.

**The evolution equation.** $\dfrac{\partial q_f(x,\mu^2)}{\partial\ln\mu^2}=\dfrac{\alpha_s(\mu^2)}{2\pi} \bigl[P_{qq}\otimes q_f+P_{qg}\otimes g\bigr]$,
and the gluon's equation with the other two functions. The convolution
$\otimes$ is over momentum fractions.

**The moment check, and where $b_0$ comes from.** Taking the first moment of the sum of the four functions gives
$\int z\,[P_{qq}+P_{gq}]\,\mathrm dz\propto-\tfrac43 b_0$ up to normalisation, and the same $b_0=11-\tfrac23N_f$ that
the one-loop article computes from the three diagrams. This is the sharpest internal consistency check in the category:
the running computed from the self-energy and the running computed from the splitting functions must agree, and they
do because both are the same divergence. A reader who wants to see why $11$ and $-2/3N_f$ appear in the splitting
functions should read the second as the gluon's self-coupling and the first as the quark loop, exactly as in the
diagrammatic computation.

**What the evolution does not do.** It does not determine the distributions at one scale. It transports them, and the
input is measured. The category's predictive content in this sector is therefore conditional: given the distributions
at $\mu_0$, it predicts them at $\mu$, and the prediction has been confirmed over several orders of magnitude in $Q^2$.

**The $R$-ratio staircase, quantitatively.** $R=N_c\sum_fQ_f^2$ gives $R=2$ below the charm threshold with three
light flavours and $N_c=3$: $3\cdot(\tfrac49+\tfrac19+\tfrac19)=3\cdot\tfrac23=2$. Above the charm threshold the
charm's $\tfrac49$ is added, giving $\tfrac{10}{3}$; above the bottom, $\tfrac{11}{3}$; above the top, $5$. The
measured staircase follows the predicted one, and no other value of $N_c$ reproduces the first step.

## Jets: What Cancels and What Does Not

**The problem.** A cross section for producing exactly $n$ partons is infrared divergent at every order: a gluon can
be arbitrarily soft, or collinear with a quark, and the propagator that connects it diverges. The divergences are not
a defect of the calculation; they are the statement that "exactly $n$ partons" is not an observable.

**The cancellation.** Virtual corrections — the same order's loop diagrams — have divergences of the opposite sign,
and the Bloch–Nordsieck and Kinoshita–Lee–Nauenberg theorems state the conditions under which they cancel in an
infrared-safe observable. A jet cross section is such an observable: it counts energy in a region, and a soft or
collinear splitting does not change the region's content.

**The definition, and why it is a definition.** A jet algorithm is a rule assigning particles to jets, and the rule
must be infrared safe. Different rules give different jet cross sections at higher orders and the same at leading
order; the category states the rules it uses and does not claim that one is canonical.

**The first non-trivial check.** At order $\alpha_s$ the jet rate is the Born rate times $(1+\alpha_s/\pi\,C_F(\dots))$,
and the coefficient is the sum of a real-emission contribution and a virtual one. The sum is finite and it is the
category's simplest example of the cancellation that makes the perturbative expansion meaningful. A reader who computes
only the real emission gets a divergent answer and concludes that the theory is sick; the conclusion is the standard
error the theorem corrects.

**The thrust distribution, as an example.** Thrust measures how collimated the energy is, $T=\max_{\vec u_n} \sum_{\imath}|\vec p_i\cdot\vec u_n|/\sum_{\imath}|\vec p_i|$.
Its distribution has a peak in the two-jet region, a tail in the
three-jet region, and the tail's normalisation is $\alpha_s$-suppressed. The measured tail gives one of the most
precise determinations of $\alpha_s(M_Z)$, and the precision is limited by the same hadronisation corrections the
category does not compute.

**The parton-to-hadron transition, and what is claimed.** The category computes partonic jet cross sections and does
not compute how a parton becomes a hadron. The assumption is that the transition is infrared safe — that it does not
change the jet's energy or direction at leading order — and it is an assumption supported by data rather than a
theorem of the category.

## Hadron Structure: Three Numbers, and What Each Costs

The proton's mass, spin and radius are the three quantities every popular account of QCD quotes, and the category's
relation to each is different.

**The mass.** The proton's mass is $3.066\times10^{-20}$, and the sum of its valence quark masses is about
$2.941\times10^{-22}$. The rest comes from the field energy and from the trace anomaly: the decomposition
$M=\sum_qM_q+M_g+M_a$ attributes a fraction to the quark kinetic and mass terms, a fraction to the gluon's
energy-momentum, and a fraction to the anomaly. The lattice supplies the fractions; the category supplies the
operators whose matrix elements they are.

**The spin.** The sum rule $\tfrac12=\tfrac12\Delta\Sigma+L_q+J_g$ divides the proton's spin between quark spin,
quark orbital angular momentum and gluon total angular momentum. The measured $\Delta\Sigma\approx0.3$ is the
"spin crisis", and the category's contribution is to define the three terms and to compute their evolution with scale;
it does not compute their values.

**The radius.** The charge radius is a slope of a form factor at zero momentum transfer, and the form factor is a
matrix element of the electromagnetic current between proton states. The category supplies the current; the states are
non-perturbative.

**Why the three are grouped here.** Because each is a matrix element in a hadron state, and the category's inability
to produce the state is the single reason all three are lattice or experimental numbers. A reader who leaves this
section thinking that QCD predicts the proton's mass has misread it: QCD *defines* the proton's mass as the
eigenvalue of a Hamiltonian whose spectrum is not computed.

**The one number the category does compute.** The running of the quark masses, and through it the ratio of the light
quark masses from chiral perturbation theory. $m_u/m_d\approx0.47$ is a category result in a way the proton's mass is
not, because it follows from the chiral Lagrangian's coefficients and the measured meson masses.

## The Chiral Condensate, and the GMOR Relation

The condensate is the one vacuum expectation value the category uses quantitatively, and its relation to the pion mass
is the category's cleanest non-perturbative statement that is also a theorem.

**The order parameter.** $\langle\bar qq\rangle=\langle\bar uu+\bar dd\rangle\approx-1.090\times10^{-60}$. It is
nonzero in the vacuum and it vanishes above the chiral transition, which is what makes it an order parameter for the
chiral symmetry's breaking.

**The relation.** The Gell-Mann–Oakes–Renner relation,

$$
m_\pi^2f_\pi^2=-2(m_u+m_d)\langle\bar qq\rangle+\mathcal O(m_q^2),
$$

ties the pion mass, the decay constant, the quark masses and the condensate in one line. Every factor is separately
defined and the relation is a consequence of the chiral symmetry's breaking pattern, not a model assumption.

**What the relation tests.** Take $f_\pi=3.006\times10^{-21}$, $m_\pi=4.542\times10^{-21}$, and $m_u+m_d\approx2.287\times10^{-22}$:
the relation gives $\langle\bar qq\rangle\approx-6.867\times10^{-61}$, consistent with the lattice. A reader who
wants a single number showing that the chiral picture is quantitatively right should check this one.

**Why the condensate is in this article and not in the density.** It is not a parameter of the density; it is a
property of the vacuum the density defines. The category's rule is that vacuum properties belong to the applications
and fluid articles, where they are used, and that the density article states the terms that produce them without
computing them.

**What the condensate does not explain.** Why it forms. The formation is the dynamics of the strong coupling at the
scale $\Lambda_{\mathrm{QCD}}$, and the category states the phenomenon and refuses the mechanism. The lattice computes
the condensate as a function of the quark masses; the category takes the result.

**The temperature dependence, in one sentence.** The condensate falls to zero at $T\approx5.098\times10^{-21}$, which is
the chiral transition the thermodynamics article describes, and its vanishing is what makes the pion massive and the
chiral symmetry restored in the plasma.

## What the Parton Model Assumes, and What It Proves

**Assumption: incoherence.** The model treats the partons as independent, so the cross section is a sum and not an
amplitude sum. The assumption is justified by the time dilation of the partons at large $Q^2$, and its failure at
small $Q^2$ is where the model stops.

**Assumption: universality.** The same distribution appears in deep-inelastic scattering, in Drell–Yan and in jet
production. The assumption is a theorem in the factorisation framework, and its confirmation across processes is one
of the category's strongest empirical supports.

**Assumption: the hard part is perturbative.** The partonic cross section is computed at fixed order in $\alpha_s$,
with the remainder suppressed by powers of $\Lambda_{\mathrm{QCD}}/Q$. The suppression is the twist expansion, and the
category computes the first term.

**What is proved.** Asymptotic freedom, which makes the coupling small at short distances; factorisation, which makes
the split into hard and soft parts consistent; and the cancellation theorems, which make jet observables finite. Those
three are the model's licence, and each has an article or a section in the corpus.

**What is not proved.** That the distributions exist as probabilities with the stated interpretation. They are
defined by the factorisation theorem as matrix elements, and their probabilistic reading is an interpretation that
works at leading order and requires care beyond it.

**The honest summary.** The parton model is a picture whose every quantitative ingredient is either a theorem of the
category or a measured input, and whose interpretive gloss — "the proton is made of partons" — is neither. The
category keeps the two apart, and this section's job is to say where the line is.

## Checks

**The colour count in $R$.** $R=3\sum_fQ_f^2$ at leading order gives $2$ with three flavours, $10/3$ with four,
$11/3$ with five, $5$ with six. The measured values are $2.0$, $3.3$, $3.7$, $5.0$ within errors, and the first step
is the direct measurement of $N_c$.

**The beta-function consistency.** The first moment of the splitting functions reproduces
$b_0=11-\tfrac23N_f$, matching the one-loop article's diagrammatic result. Two computations, one number.

**The Callan–Gross check.** $2xF_1=F_2$ holds at leading order for spin-half partons, and the measured violation is
proportional to $\alpha_s$ with the computed coefficient.

**The GMOR check.** $m_\pi^2f_\pi^2=-2(m_u+m_d)\langle\bar qq\rangle$ gives $\langle\bar qq\rangle\approx-6.867\times10^{-61}$ from measured inputs, consistent with the lattice's $-2\times5.452\times10^{-61}$ within the truncation.

**The mass-decomposition check.** The quark-mass contribution to the proton is $\approx1\%$, the quark energy
$\approx30\%$, the gluon energy $\approx40\%$, and the anomaly the remainder. The sum is the proton mass, and no term
is computed from first principles.

**The scaling check.** Bjorken scaling holds to within logarithmic corrections over three decades in $Q^2$, and the
logarithms' coefficient is the anomalous dimension computed from the splitting functions. A theory with no running
would show no violation; the observed violation is the measurement that established the sign of $b_0$.

**The jet-cancellation check.** The order-$\alpha_s$ jet rate is finite and equals the Born rate times a correction
whose coefficient is the sum of the real and virtual pieces; each piece alone is divergent.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $x$ | Bjorken momentum fraction |
| $Q^2$ | momentum transfer squared |
| $f_{i/H}(x,\mu^2)$ | parton distribution |
| $F_1$, $F_2$ | deep-inelastic structure functions |
| $P_{qq}$, $P_{qg}$, $P_{gq}$, $P_{gg}$ | splitting functions |
| $R$ | the ratio of hadronic to muonic cross sections |
| $T$ | thrust |
| $m_\pi$, $f_\pi$ | pion mass and decay constant |
| $\langle\bar qq\rangle$ | chiral condensate |
| $\Delta\Sigma$, $L_q$, $J_g$ | spin sum rule terms |

## Summary

Four applications and four different standings. Deep inelastic scattering is a prediction with measured parton
distributions as inputs; jets are predictions whose finiteness is a theorem; the $R$ ratio is the measurement of
$N_c$; hadron structure and the condensate are decompositions and order parameters with lattice numbers attached and
no derivation. The section's contribution is to keep those four standings apart.

## Further Reading

- [The Parton Model and Deep Inelastic Scattering](the-parton-model-and-deep-inelastic-scattering.html) — the observable, the distributions and the evolution.
- [Jets, the QCD Cross Section and the Infrared Structure](jets-the-qcd-cross-section-and-the-infrared-structure.html) — the infrared-safe cross section in full.
- [Hadron Structure from QCD: The Bound-State Problem](hadron-structure-from-qcd-the-bound-state-problem.html) — the mass decomposition and the lattice numbers.
- [The Chiral Condensate and Dynamical Symmetry Breaking in Biquaternionic Form](the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form.html) — the order parameter and the gap.
- [The QCD Feynman Rules](the-qcd-feynman-rules-four-vertices-three-propagators-and-the-tree-amplitudes.html) — the amplitudes every application above is built from.
