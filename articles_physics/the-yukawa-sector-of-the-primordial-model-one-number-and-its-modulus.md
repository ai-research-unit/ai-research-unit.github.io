# __The Yukawa Sector of the Primordial Model: One Number and Its Modulus__

----> <a href="../articles_physics_simplified/the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

One operator, one number, one ratio, and no phase. The Yukawa sector of this model is $\mathcal{L}_{Y}=\sum_{\alpha,\beta}y\,\bar\xi_{\alpha}^{\dagger}Ξ\,\xi_{\beta}+\text{h.c.}$, with $y$ a single complex number and the sum over the quartet index. **That is the whole sector**: no second Higgs, no second condensate, and no matrix at all.

What it fixes and what it cannot.

- It fixes the fermion masses up to one number. $y$ has a phase that no vertex can see, so the sector carries one real parameter, $|y|$.
- It ties the lepton mass to the quark mass, with a ratio of three. The vacuum value is $v\operatorname{diag}(-3,1,1,1)$, so a fermion on the lepton line is three times heavier than a fermion on a spatial line with the same $|y|$. $m_{\ell}=3m_{q}$, and that is the sector's one quantitative statement.
- It cannot produce a mixing angle or a phase. One number, and no connection vertex that could rotate anything.
- It cannot produce a hierarchy among the three generations, because the model has no generation index. The three generations are not in this model.

The honest verdict, stated first. $m_{e}=3m_{d}$ is wrong by a factor $27$, so the model's Yukawa sector is its sharpest falsifiable statement — and the statement, taken as a prediction, is falsified. The qualifier matters and is not a rescue: $3{:}1$ is the ratio of $D$'s entries, so it is the ratio *at a traceless condensate*, and [The Trace Direction](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html) shows that the potential reaches the traceless point only for $\lambda_{5}=-\lambda_{1}$ and that its stable region otherwise contains the measured ratio, at a tuning of about three percent in $\mu_{s}$. So the sector predicts nothing about the ratio: it can match it, by tuning, and it cannot derive it. That is not an arithmetic error either — it is the boundary of the model, drawn one step later than it looked.

## Why No Bare Mass Term Is Written

A Dirac mass needs a field and its conjugate of the same charge, and the eight supply them in pairs. So a mass term $m\bar\xi\xi$ is allowed by the local symmetry — **and it is not written.** The reason is a choice of the model's ledger and not a theorem: $Ξ$ is what gives the eight their masses, and a bare mass would be a second source that the ledger does not carry.

The consequence is the one that matters downstream. Every fermion is massless while the scalar vanishes, the mass ratios are set by the eigenvalues of $\Xi$ alone, and there is no see-saw within the matrix content, because the matrix gives no gauge-singlet mass to a right-handed neutrino. With the stage doublet $\Delta_R$ the heavy sector's Majorana term exists, and the see-saw is that sector's, not this one's.

What replaces the usual "no mass term" argument. In the Standard Model the mass term is forbidden because $\bar Q_L H d_R$ and $\bar Q_L\tilde\omicron_{\mathrm{hgs}} u_R$ are the only renormalisable options. Here the argument is different and weaker: the term is allowed and omitted, and the article says so rather than pretending the group forbids it.

## The One Operator, and Its Parameter Count

The operator, written with the indices visible.

$$
\mathcal{L}_{Y}=\sum_{\alpha}y\,\bar\xi_{\alpha}^{\dagger}\,Ξ_{\alpha\beta}\,\xi_{\beta}+\text{h.c.},
\qquad \alpha,\beta\in\{t,x,y,z\}.
$$

It is invariant and the invariance is one line of representation arithmetic. $\xi$ is a $\mathbf 4$, $\bar\xi$ a $\bar{\mathbf4}$, and $Ξ$ a Hermitian $4\times4$, which is $\mathbf{15}\oplus\mathbf1$. $\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$ contains the identity, so the product contracts to a singlet, and the contraction is the matrix product read in the quartet index.

The number $y$ multiplies that contraction and carries nothing else. It cannot carry an index (invariance), it cannot carry a momentum (locality), and it cannot carry a generation label (there is none). So the sector's whole freedom is one complex number, and the next paragraph counts what of it is physical.

| step | real parameters | what removes them |
| --- | --- | --- |
| $y$ as written | $2$ | — |
| rephasing $\xi$ and $\bar\xi$ | $-1$ | one relative phase between the two halves |
| physical | $\mathbf 1$ | the modulus, $\lvert y\rvert$ |

The count is $2-1=1$, and the removed phase is not approximate: a common rotation of $\xi$ and the opposite rotation of $\bar\xi$ moves $y\to e^{i\xi}y$, which no vertex can see because no vertex compares the two halves' phases.

That one number is a mass and nothing else. A mixing angle would need a second number to mix with, and there is none.

## The Mass Matrix and the Factor Three

When the scalar takes its value, $Ξ\to v\operatorname{diag}(-3,1,1,1)$, and the mass of a fermion is the Yukawa number multiplied by the entry of the diagonal it sits on.

$$
M_{\alpha\beta}=y\,v\,D_{\alpha}\,\delta_{\alpha\beta},
\qquad D=\operatorname{diag}(-3,1,1,1).
$$

The matrix is diagonal in the quartet index and proportional to $y$. That sentence is the whole structure of the sector, and it has three consequences.

The first is the factor three. A fermion on the lepton line gets $-3v\,y$ and one on a spatial line gets $+v\,y$: the same number, multiplied by three on the lepton line. Nothing in $y$ can undo it, because $y$ multiplies both.

The second is the spatial degeneracy. The three spatial lines have the same entry $+v$, so the three lines of a quark are exactly degenerate. That is a prediction and it is exact: the diagonal does not break the strong group, so no block-split mass can appear at this level.

The third is that the four Dirac masses of one generation are two numbers from one.

| field | line | mass |
| --- | --- | --- |
| the lepton | $t$ | $3v\,\lvert y\rvert$ |
| the three quarks | $x,y,z$ | $v\,\lvert y\rvert$ |

Four Dirac fermions, two distinct values, one parameter, and a ratio of three fixed by the diagonal.

## Diagonalisation, and Why No Phase Survives

There is nothing to diagonalise: $M$ is already diagonal, and its only freedom is the modulus of one complex number.

$$
y=|y|\,e^{i\xi},
\qquad e^{i\xi}\ \text{removable by rephasing},
$$

**so the sector is one real number.** No unitary factor survives, because there is no basis to rotate and no vertex that could see one.

So the mixing matrix is absent rather than unobservable, and with it the phase. In the quark sector of the Standard Model a matrix $W_{u}^{\dagger}W_{d}$ survives because the up and the down masses come from two different matrices. **Here there is one number**, so nothing can disagree with anything, and a phase would have to be put in by hand.

**The $CP$ statement, exactly.** The sector is real in this basis (the structure constants are integers and the generators are real or $i$ times real), and the Yukawa sector is one real number. So the model conserves $CP$ exactly in both sectors, and the reason is a count: one number, not two matrices. That is a statement about this model and not about the world.

The Jarlskog invariant does not exist rather than vanishing: $J$ needs two matrices to form a commutator, and there is one number.

## What This Predicts, and the Factor $27$

The sector makes exactly one ratio prediction, and the measurement rejects it.

| quantity | the model | the measurement | verdict |
| --- | --- | --- | --- |
| $m_{e}/m_{d}$ | $3$ | $0.109$ | wrong by $27$ |
| $m_{\nu}/m_{u}$ | $3$ | below $10^{-6}$ | wrong by more than $10^{6}$ |
| $m_{u}/m_{d}$ | $1$, degenerate | $0.47$ | wrong |
| $m_{u}/m_{c}$ | no generation index | $0.0022$ | absent |
| spatial degeneracy | exact | exact | holds |
| $CP$ violation | $0$ | $J\approx3\times10^{-5}$ | absent |

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The first row is the one to quote. $m_{e}=1.670\times10^{-23}$ and $m_{d}\simeq1.536\times10^{-22}$ at $6.535\times10^{-20}$ give $0.109$; the model gives $3$; the ratio of the two is $27.4$. The arithmetic is three lines and the conclusion is not negotiable.

The reason is structural and cannot be repaired inside the model. The factor three is the ratio of the condensate's entries, $-3$ against $+1$, and it is the same number that makes the leptoquark heavy.

**Correction: the factor is conditional.** The ratio $-3$ is the traceless point $\kappa=\ell/q=-3$ of the condensate, and the vacuum is traceless only for the quartic relation $\lambda_{5}=-\lambda_{1}$; with the corpus's own $\lambda_{5}=0$ the vacuum sits at a $\tau<0$, so $\kappa=(\tau-3)/(\tau+1)<-3$: further from the data, not closer. The factor three is therefore the value a declared coefficient produces, not a consequence of the trace mass. [The Trace Direction](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html) states it. The falsification stands either way, and the sign of the correction makes it worse. A model whose lepton and quark masses differ by a fixed factor has no freedom left to fix them, and that is the definition of the boundary this sector hits.

What a remedy would have to add, stated as a requirement and not as a promise. A second condensate, so that the lepton line and the spatial lines can receive different factors; a second Yukawa number, so that a phase can survive; and a generation index, so that a hierarchy can exist. None of the three is in this model, and the article's claim is only that the three are necessary.

## Neutrinos

The neutrino is a Dirac fermion here and its mass is tied to the up quark's. The lepton line of the conjugate quartet at $B-L=+1$ is the right-handed neutrino's slot, so the neutrino gets a Dirac mass $3v|y|$ and no Majorana mass from $\Xi$: a term $\Xi\xi\xi$ would need $\mathbf4\otimes\mathbf4\supset\mathbf1$, which fails. The stage doublet $\Delta_R$ can supply the singlet; that is the heavy sector's operator, not this matrix's.

There is no see-saw within the matrix content and no light neutrino from it. $m_{\nu}=3m_{u}$ is the sector's statement, and the measurement makes it the sector's worst failure. The corpus's position is that the fault is in the number of condensates and not in the group, which is the same diagnosis the lepton–quark ratio receives. With $\Delta_R$ the see-saw exists at $M_{\mathrm{VR}}$; this article does not compute it, and the heavy sector's Majorana mass is the term that changes the neutrino's fate.

**What is not claimed.** No PMNS matrix, no mass ordering, no absolute scale: **all three need structure this model does not contain**.

## What the Sector Does Not Do

**No three generations.** The model has four lines and no family label. The three generations are not in this model, and a sentence about $m_{\mu}/m_{e}$ has no referent here.

No loop and no running. The masses above are tree-level and defined at the scale of the condensate. A comparison with $m_{d}(6.535\times10^{-20})$ imports a renormalisation-group evolution the model does not contain, and the factor $27$ survives it: the evolution moves $m_d$ by tens of per cent, not by a factor of thirty.

**No hadronic physics.** $m_{d}$ is a Lagrangian parameter and no lattice input is used. The comparison is at the level of parameters, which is the only level at which the model makes a statement.

## The Checks

| check | computation | result |
| --- | --- | --- |
| parameters in $y$ | $1$ complex | $2$ real |
| removed by rephasing | $1$ | $1$ |
| physical parameters | $2-1$ | $1$ |
| the operator's invariance | $\bar{\mathbf4}\otimes\mathbf4\supset\mathbf1$ | $\mathbf{15}\oplus\mathbf1$ |
| lepton-line mass | $3v\,\lvert y\rvert$ | $3\times$ the spatial case |
| spatial degeneracy | three lines, one entry | exact |
| distinct masses per generation | one lepton, three quarks | $2$ values from $1$ number |
| the mixing matrix | there is none | absent |
| the Jarlskog invariant | needs two matrices | undefined, hence $0$ |
| $m_{e}/m_{d}$ predicted | $3$ | $3$ |
| $m_{e}/m_{d}$ measured | $0.511/4.7$ | $0.109$ |
| disagreement | $3/0.109$ | $27.4$ |
| Majorana term from $\Xi$ | $\mathbf4\otimes\mathbf4\not\supset\mathbf1$ | forbidden; $\Delta_R\nu_R\nu_R$ is the stage's separate operator |

## Summary

One operator, one number, one ratio, no phase. The Yukawa sector is a single complex number multiplying the singlet of $\bar{\mathbf4}\otimes\mathbf4$, reduced by rephasing to one real modulus, and the diagonal multiplies it by $-3v$ on the lepton line and $+v$ on the spatial lines.

The factor three is the sector's only prediction, and $m_{e}=3m_{d}$ is wrong by $27$. That failure is structural: it comes from the same ratio that makes the leptoquark heavy, and no choice of $y$ can repair it.

$CP$ is conserved exactly, because one number cannot disagree with itself. A phase needs two numbers, the model has one, and the observed $CP$ violation is therefore not in this sector.

No see-saw in this sector. The matrix's operator gives a Dirac mass only. With the stage doublet $\Delta_R$ the heavy sector supplies $\nu_R\nu_R\Delta_R$, and the see-saw is that sector's computation.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $y$ | the Yukawa coupling, one complex number on the quartet contraction |
| $\xi_{\alpha}$, $\bar\xi_{\alpha}$ | the eight Weyl fields, quartet index $\alpha\in\{t,r,g,b\}$ |
| $Ξ$ | the Hermitian $4\times4$ scalar, $\mathbf{15}\oplus\mathbf1$, $16$ real components |
| $\Delta_R$ | the stage doublet $(\mathbf4,\mathbf1,\mathbf2)$; its vacuum supplies the $\nu_R$ Majorana mass |
| $D=\operatorname{diag}(-3,1,1,1)$ | the diagonal the scalar takes |
| $v$ | its scale, $v^{2}=-\mu^{2}/2\lambda$ |
| $\lvert y\rvert$ | the one physical parameter after rephasing |

## Further Reading

- [The Primordial Model](the-primordial-model-four-lines-fifteen-generators-one-declaration.html). The content, the scalar, and the ledger this sector sits in.
- [The Classification of the Fermions](classification-of-the-fermions-in-the-primordial-model-eight-weyl-fields-closed-under-c-and-cp.html). Why the model is closed under $C$ and $CP$.
- [The Fermion–Connection vertex in the Quartet Basis](the-fermion-connection-vertex-in-the-quartet-basis-the-fifteen-read-on-the-sixteen.html). The matrices of the fifteen on the eight, and what they forbid.
- [The Feynman Rules](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html). The Lagrangian this sector is one line of.
- [An Introduction to Flavour](an-introduction-to-flavour.html). What a generation index would have to supply, and why this model has none.
