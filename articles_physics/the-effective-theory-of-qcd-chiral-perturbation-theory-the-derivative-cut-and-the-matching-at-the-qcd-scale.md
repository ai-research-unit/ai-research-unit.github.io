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

**Where the cut sits.** At the confinement scale, of order a few hundred MeV. Below it the quark and gluon fields are
not asymptotic and the composite ones are; above it the reverse. The category therefore has two descriptions with a
crossover region in which neither is systematic, and no article pretends the crossover is sharp.

## Chiral Perturbation Theory

**The symmetry that organises it.** With $N_f$ massless flavours the quark kinetic term has an
$\mathrm{SU}(N_f)_L\times\mathrm{SU}(N_f)_R$ symmetry that the vacuum breaks to the diagonal $\mathrm{SU}(N_f)_V$ by
the quark condensate. The broken generators are the pions: $N_f^2-1$ of them, eight for three flavours.

**The field.** $U=\exp(2i\Pi/f_\pi)$ with $\Pi$ the pion octet and $f_\pi$ the decay constant; $U$ takes values in
$\mathrm{SU}(N_f)$ and transforms as $U\mapsto LUR^\dagger$.

**The Lagrangian at leading order.**

$$
\mathcal L_{\chi}=\frac{f_\pi^2}{4}\sum_\imath\mathrm{Tr}\big(\partial_\imath U\,\partial_\imath U^\dagger\big)
+\frac{f_\pi^2}{4}\mathrm{Tr}\big(\chi U^\dagger+U\chi^\dagger\big),
$$

with $\chi$ proportional to the quark mass matrix. The first term is the nonlinear sigma model; the second is what the
quark masses do, and it is the only place they enter at this order.

**The two numbers that follow.** $f_\pi\simeq92\ \mathrm{MeV}$, measured, and the Gell-Mann–Oakes–Renner relation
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
