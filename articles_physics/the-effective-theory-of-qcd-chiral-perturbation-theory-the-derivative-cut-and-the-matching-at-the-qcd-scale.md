# __The Effective Theory of QCD: Chiral Perturbation Theory, the Derivative Cut, and the Matching at the QCD Scale__

----> <a href="../articles_physics_simplified/the-effective-theory-of-qcd-chiral-perturbation-theory-the-derivative-cut-and-the-matching-at-the-qcd-scale_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Below the confinement scale the category's own fields stop being the right variables. The right
variables are the composite ones — the pion, the sigma, the baryon — and the theory written in them is an effective
field theory obtained by integrating out the quarks and gluons. This article states the cut, the matching, and the four
effective theories the corpus writes.

**Why a category that ends at dimension four has an effective-theory section.** Because the truncation is not the same
as the low-energy description. The display keeps operators of dimension at most four; the effective theory keeps
operators of any dimension but orders them by powers of $p/\Lambda$. The two cuts are different, and a reader who
conflates them will think the effective theory is a truncation of the display, when it is a truncation of the
*correlations* below a scale the display does not contain.

**The one-line statement.** Integrate out at $\Lambda_{\mathrm{QCD}}$, match at the confinement scale, and every
coefficient you get is measured.

## The Derivative Cut

**The expansion parameter.** $p/\Lambda$, with $p$ the momentum of the process and $\Lambda$ the scale of the physics
removed. At $p\ll\Lambda$ each additional power of $p/\Lambda$ is a small correction, and the effective Lagrangian is a
series whose terms are ordered by it.

**What "integrating out" means here, concretely.** The path integral over the quark and gluon fields is performed in
the sector where they are heavy and cannot be excited; what remains is a functional of the light composite fields, with
coefficients that are functions of the removed scale. The operation is exact as a statement about the generating
functional and approximate as a statement about the series.

**Where the cut sits.** At the confinement scale, of order $10^{-21}$. Below it the quark and gluon fields are
not asymptotic and the composite ones are; above it the reverse. The category therefore has two descriptions with a
crossover region in which neither is systematic, and no article pretends the crossover is sharp.

## Chiral Perturbation Theory

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The symmetry that organises it.** With $N_f$ massless flavours the quark kinetic term has an
$\mathrm{SU}(N_f)_L\times\mathrm{SU}(N_f)_R$ symmetry that the vacuum breaks to the diagonal $\mathrm{SU}(N_f)_V$ by
the quark condensate. The broken generators are the pions: $N_f^2-1$ of them, eight for three flavours.

**The field.** $U=\exp(2i\boldsymbol{\pi}/f_\pi)$ with $\boldsymbol{\pi}$ the pion octet and $f_\pi$ the decay constant; $U$ takes values in
$\mathrm{SU}(N_f)$ and transforms as $U\mapsto LUR^\dagger$.

**The Lagrangian at leading order.**

$$
\mathcal L_{\chi}=\frac{f_\pi^2}{4}\sum_{\imath}\mathrm{Tr}\big(\partial_{\imath} U\,\partial_{\imath} U^\dagger\big)
+\frac{f_\pi^2}{4}\mathrm{Tr}\big(\chi U^\dagger+U\chi^\dagger\big),
$$

with $\chi$ proportional to the quark mass matrix. The first term is the nonlinear sigma model; the second is what the
quark masses do, and it is the only place they enter at this order.

**The two numbers that follow.** $f_\pi\simeq3.01\times10^{-21}$, measured, and the Gell-Mann–Oakes–Renner relation
$m_\pi^2=-2(m_u+m_d)\langle\bar qq\rangle/f_\pi^2$, which converts a measured pion mass into a statement about the
condensate. The relation is a prediction of the *form*; its content is the measured condensate.

**What is measured and not derived.** Every coefficient of the next order — the four-derivative terms, ten of them for
three flavours — is measured. The effective theory predicts relations among observables, not the coefficients.

## The Other Three Effective Theories

**The nonlinear sigma model as a theory in its own right.** Without the pion-mass term, the model is the
$\mathrm{SU}(2)$ or $\mathrm{SU}(3)$ chiral theory at leading order, and its solutions include the flat connection. Its
status in the corpus is a solution of the field equation on a stated background, which is why it appears in the
solutions section as well as here.

**The Skyrme model.** Add the four-derivative term that stabilises a soliton and the theory has a topological
excitation whose winding number is baryon number. The soliton's size and mass are fixed by $f_\pi$ and the Skyrme
parameter, both measured; the identification of the winding number with baryon number is the model's assumption and not
a theorem of QCD.

**The axion.** The theta angle promoted to a field with a periodic potential, whose minimum sets $\theta$ to zero. The
coupling is the axial anomaly's, and the mass is $m_a\sim\Lambda^2/f_a$; $f_a$ is the one new scale and it is bounded
from below by stellar cooling and from above by cosmology.

## The Matching, and What It Costs

**The matching conditions.** At the scale where the two descriptions meet, the correlation functions must agree. That
statement fixes the effective coefficients in terms of the underlying parameters, order by order in $p/\Lambda$; the
fixing is the matching, and each order of it is a calculation.

**What matching does not do.** It does not derive the size of the condensate, the value of $f_\pi$, or the mass of the
sigma. Those are outputs of the strong dynamics, and the effective theory takes them as inputs. The chain of
explanation stops at the confinement scale, and the category says so rather than hiding it in a coefficient.

**The double counting that must be avoided.** A process computed both in the full theory and in the effective one must
not be added twice; the matching subtracts the low-energy part of the full-theory result. This is the same subtraction
that the regulator section performs for divergences, applied to a finite scale separation.

## What This Also Does Not Cover

**The heavy-quark expansion.** A quark much heavier than $\Lambda$ can be integrated out to give a static colour source
with $1/m_Q$ corrections. The corpus names this as an extension and does not develop it.

**The operator product expansion.** A similar expansion for a product of currents at short distance. Named, not
developed.

**The chiral limit and its corrections.** The limit $m_f\to0$ is a particular case of the category, and it is treated
there; the corrections away from it are what the mass term of the chiral Lagrangian encodes.

## The Chiral Lagrangian, Written Out

**The field.** $U=\exp(2i\boldsymbol{\pi}/f_\pi)$ with $\boldsymbol{\pi}=\tfrac12\sum_{a=1}^{8}\pi_a\lambda_a$ the pion octet and $f_\pi$ the decay
constant. $U$ takes values in $\mathrm{SU}(N_f)$ and transforms as $U\mapsto LUR^\dagger$ under the chiral group.

**The leading order.** With $N_f=2$ or $3$ and the mass matrix $\mathcal M=\mathrm{diag}(m_u,m_d,m_s)$,

$$
\mathcal L_{\chi}=\frac{f_\pi^2}{4}\mathrm{Tr}\bigl(\partial_{\imath} U\,\partial_{\imath} U^\dagger\bigr)
+\frac{f_\pi^2}{4}\mathrm{Tr}\bigl(\chi U^\dagger+U\chi^\dagger\bigr),
\qquad \chi=2B_0\mathcal M,
$$

with $B_0=-\langle\bar qq\rangle/f_\pi^2$ the condensate's normalisation. The first term is the sigma model; the second
is the mass term, and it is the only place the quark masses enter.

**The parameter count.** Two: $f_\pi$ and $B_0$, plus the three quark masses. Everything else — the pion masses, their
scattering lengths at leading order, the $\eta'$'s absence — follows.

**The masses.** Expanding to second order in the pion field gives
$m_{\pi_{\pm}}^2=B_0(m_u+m_d)$, $m_{K_{\pm}}^2=B_0(m_u+m_s)$, $m_{K_{0}}^2=B_0(m_d+m_s)$,
$m_{\pi_{0}}^2=B_0(m_u+m_d)$ up to the mixing. The Gell-Mann–Okubo relation
$4m_K^2=3m_\eta^2+m_\pi^2$ follows from the same expansion and is satisfied to a few per cent.

**Why $B_0$ and not the condensate.** Because the two are related by $f_\pi$, and the Lagrangian's coefficient is
$B_0$. A reader who quotes the condensate quotes a derived quantity, and the derivation is the GMOR relation the
applications article states.

**The next order.** Ten coefficients at $\mathcal O(p^4)$ for $N_f=3$ — the Gasser–Leutwyler constants
$L_1,\dots,L_{10}$ — plus the mass-dependent ones. Each is a measured number, and each absorbs a divergence of the
one-loop chiral expansion.

## Power Counting, and Why the Expansion Terminates Usefully

**The rule.** A diagram with $L$ loops, $N_d$ vertices of order $d$ and $E$ external lines contributes at order
$p^{2L+2+\sum_{\imath}(d_i-2)N_{d_i}}$. The statement is Weinberg's, and it is what makes the effective theory predictive: at
each order only finitely many terms contribute.

**The leading order.** $L=0$, all vertices of order two: $p^2$. One diagram per process at this order, and the
coefficients are $f_\pi$ and $B_0$.

**The next order.** $L=0$ with one order-four vertex, or $L=1$ with order-two vertices. Both are $p^4$, and the
statement that they must be combined is the reason the $L_i$ are scale-dependent: the loop's divergence is absorbed
into the coefficient.

**Why the expansion is in $p/\Lambda$ and not in $p/f_\pi$.** The two are numerically similar for the pion, and the
formal expansion is in $p/\Lambda$ with $\Lambda\approx4\pi f_\pi$ the chiral scale. The numerical coincidence
$m_\pi/f_\pi\approx1$ is why the expansion converges slowly for the pion and quickly for processes at higher momentum.

**What the counting forbids.** A term with an odd number of Goldstone fields and no derivative, which would break the
shift symmetry; a term with the $\eta'$ in the octet, which would require the anomaly's suppression; and a term with
the quark masses at order $p^0$, which would give the Goldstones a mass in the chiral limit.

**The one place the counting fails.** Near the chiral limit with $m_u=m_d=0$, the pion becomes massless and the
expansion's infrared behaviour requires resummation. The category states the failure and the resummation's form
without carrying it out.

## Matching, Worked at One Loop

**The statement.** At the scale $\mu=\Lambda_{\mathrm{QCD}}$ the correlation functions of the effective theory must
equal those of the full theory. Matching fixes the effective coefficients order by order in the expansion.

**What is matched.** The two-point function of the axial current, which defines $f_\pi$; the two-point function of the
pseudoscalar density, which defines $B_0$; and the four-point functions, which define the $L_i$.

**What the matching gives.** $f_\pi$ at one loop in the full theory is a logarithm of $m_\pi$ plus a constant; the
effective theory reproduces the logarithm, and the constant is the matching's output. That the logarithm's coefficient
agrees is the non-trivial check, and it holds because the chiral anomaly's coefficient and the loop's are the same
number.

**Why matching does not derive $f_\pi$.** Because $f_\pi$ is a non-perturbative matrix element of the full theory. The
matching relates it to a low-energy constant and the constant is measured.

**The resonance-saturation picture.** The $L_i$ are reproduced, within their errors, by integrating out the light
resonances — the $\rho$, the $\sigma$, the $a_1$ — at tree level. The picture is not a derivation and it is a useful
guide: a reader who wants an estimate of an $L_i$ before it is measured uses it.

**What the matching costs.** The truncation's error is the first omitted term's size, estimated by the chiral scale.
At order $p^4$ the error is of order $(m_\pi/4\pi f_\pi)^2\approx2\%$ for the pion's observables, and it grows with
the momentum.

## The Heavy-Quark Expansion

**The idea.** A quark with $m_Q\gg\Lambda_{\mathrm{QCD}}$ moves slowly in the rest frame of the hadron, and its
dynamics is a static colour source dressed by corrections in $1/m_Q$. The expansion is the non-relativistic limit taken
inside the gauge theory.

**The field.** $h_v(x)$ with $v$ the quark's four-velocity and $i\sum_{\imath}v_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,h_v=h_v$. The propagator is
$i(1+i\sum_{\imath}v_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}})/2(v\cdot k+i\epsilon)$: no mass in the denominator, and the residual momentum $k$ is small.

**The Lagrangian.** $\mathcal L_{\mathrm{HQET}}=\bar h_v(iv\cdot D)h_v+\dfrac{1}{2m_Q}\bar h_v(\mathbf{D}_\perp)^2h_v +\dfrac{g_s}{4m_Q}\bar h_vS_{\imath\jmath}G_{\imath\jmath}h_v+\dots$,
with the first correction the kinetic energy
and the second the chromomagnetic moment.

**What the expansion explains.** That the heavy quark's spin and the light degrees of freedom decouple at leading
order, which is the statement that the heavy hadrons form degenerate doublets. The $B$ and $B^*$ are degenerate at
leading order and split at order $1/m_b$.

**The Isgur–Wise function.** A single function $\xi(v\cdot v')$ describes the semileptonic form factors of all heavy
quarks in the infinite-mass limit. Its normalisation at zero recoil is fixed by the symmetry, and the deviation from one
is a $1/m_Q$ correction.

**What the expansion does not do.** It does not compute $\Lambda_{\mathrm{QCD}}/m_Q$'s coefficients beyond the first
few, and it does not apply to the charm with the same accuracy as to the bottom. The category states both limitations.

## The Operator Product Expansion

**The idea.** A product of two currents at short distance is expanded in local operators with coefficients that are
functions of the separation. The coefficients are perturbative; the matrix elements are not.

**The statement.** $J(x)J(0)=\sum_iC_i(x)O_i(0)$ up to terms vanishing as $x\to0$, with $C_i$ computed in the full
theory and $O_i$ the local operators of the appropriate quantum numbers.

**The application.** Deep-inelastic scattering's moments: the structure function's $n$-th moment is a sum of
coefficients times matrix elements of twist-two operators, with the corrections suppressed by powers of $1/Q^2$. The
leading term is the parton model, and the corrections are the higher-twist terms.

**The condensates.** The matrix elements of the operators are the vacuum condensates: $\langle\bar qq\rangle$ of
dimension three, $\langle G^2\rangle$ of dimension four, and so on. Each is a non-perturbative number, and the
expansion's usefulness depends on their hierarchy.

**What the expansion explains.** The scaling violations, the $1/Q^2$ corrections to the parton model, and the
existence of a systematic expansion in $1/Q$. What it does not explain is the size of any condensate.

**The relation to the effective theory.** The two expansions are the same idea applied to different kinematics: the
effective theory integrates out heavy fields at fixed external momenta, the operator expansion integrates out short
distances at fixed external states. The category's article on the first names the second as its sibling, and this
section states the relation.

## What the Effective Theory Inherits and Loses

**Inherits: the symmetries.** The chiral symmetry, the discrete symmetries and the gauge invariance of the underlying
theory, realised nonlinearly. The realisation's form is the effective theory's content, and the pattern of breaking is
the same.

**Inherits: the anomalies.** The chiral anomaly is not a symmetry of the measure, and the effective theory must
reproduce it. It does, through the Wess–Zumino–Witten term, which is the one term in the chiral Lagrangian not built
from $U$ and its derivatives alone but from the topology of the field space. Its coefficient is quantised, and the
quantisation is the anomaly's.

**Inherits: the theta dependence.** The vacuum angle enters through the same topological term, and its coefficient in
the effective theory is fixed by the anomaly's normalisation. The $\eta'$'s mass is the place the effective theory
cannot reach, because the $\eta'$ is not a Goldstone boson of the broken symmetry.

**Loses: the quark and gluon fields.** The effective theory has no quarks and no gluons, so no statement about them can
be made in it. A reader who asks what the gluon does inside a pion has left the effective theory's domain.

**Loses: the short-distance physics.** The coefficients' values encode it, and the encoding is a finite number of
parameters. What is lost is the ability to compute those parameters from the underlying theory.

**Loses: the high-energy behaviour.** The effective theory is an expansion in $p/\Lambda$, and above $\Lambda$ it is
not a theory. The statement is the expansion's definition and not a limitation of ingenuity.

## Checks

**The counting check.** Two leading constants plus ten next-order ones for $N_f=3$; the numbers match the
Gasser–Leutwyler list and the category's parameter counts elsewhere.

**The mass-relation check.** $m_{\pi_{\pm}}^2=B_0(m_u+m_d)$ with $B_0\approx8.82\times10^{-20}$ and
$m_u+m_d\approx2.29\times10^{-22}$ gives $m_\pi\approx4.54\times10^{-21}$. The check is the GMOR relation read as a
prediction for the mass ratio.

**The Gell-Mann–Okubo check.** $4m_K^2=3m_\eta^2+m_\pi^2$ holds to a few per cent with the measured masses, and the
deviation is the next order's.

**The anomaly check.** The Wess–Zumino–Witten term's coefficient is $N_c/48\pi^2$ times an integer, and the
$\pi_{0}\to2\gamma$ rate follows. The measured rate fixes $N_c=3$ independently of the $R$ ratio, and the two
determinations agree.

**The heavy-quark check.** The $B$–$B^*$ splitting is of order $1/m_b$ and its measured value matches the
chromomagnetic term's coefficient. The check is the expansion's first correction.

**The operator-expansion check.** The moments of $F_2$ scale as predicted with $1/Q^2$ corrections whose coefficients
are the condensates, and the higher-twist corrections are consistent with the lattice's condensate values.

**The consistency check with the applications article.** The GMOR relation, the condensate's value and the pion decay
constant appear in both articles with the same numbers, and the two articles' derivations agree.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $U$ | chiral field, $\exp(2i\boldsymbol{\pi}/f_\pi)$ |
| $\boldsymbol{\pi}$ | pion octet |
| $f_\pi$ | decay constant |
| $B_0$ | $-\langle\bar qq\rangle/f_\pi^2$ |
| $\chi$ | $2B_0\mathcal M$ |
| $L_i$ | Gasser–Leutwyler constants |
| $h_v$ | heavy-quark field |
| $v$ | heavy quark's velocity |
| $C_i$, $O_i$ | Wilson coefficients and local operators |
| $\Lambda_\chi$ | chiral scale, $\approx4\pi f_\pi$ |

## Summary

Below the confinement scale the category's fields are replaced by composites, and the replacement is an expansion in
$p/\Lambda$ whose coefficients are measured. Chiral perturbation theory is the systematic version, organised by the
broken chiral symmetry, with $f_\pi$ and the condensate as its two inputs and the Gell-Mann–Oakes–Renner relation as
its form. The sigma model, the Skyrme soliton and the axion are the other three effective theories the corpus writes,
and the matching at the confinement scale is where the explanation stops and the measurement begins.

## Further Reading

- [The Chiral Theory and the Lagrangian: The Pion and the Decay Constant](the-chiral-theory-and-the-lagrangian-the-pion-and-the-decay-constant.html) — the construction in full.
- [The Lagrangian and the Nonlinear Sigma Model](the-lagrangian-and-the-nonlinear-sigma-model.html) — the leading-order theory as a model of its own.
- [The Lagrangian and the Skyrme Model](the-lagrangian-and-the-skyrme-model.html) — the four-derivative term and the topological baryon.
- [The Lagrangian and the Axion](the-lagrangian-and-the-axion.html) — the periodic potential and Peccei–Quinn.
- [The Chiral Condensate and Dynamical Symmetry Breaking in Biquaternionic Form](the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form.html) — the order parameter the expansion is built on.
