# __The Broken-Phase Content of the Bosonic Electroweak Model: Four Vectors, Three Goldstones and One Higgs__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-broken-phase-content-of-the-bosonic-electroweak-model-four-vectors-three-goldstones-and-one-higgs_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** In the broken phase the bosonic electroweak model contains four vector fields, three Goldstone fields and one physical scalar. The doublet's four real components are exactly the three Goldstones plus the Higgs, and the degree-of-freedom count balances before and after symmetry breaking.

**The answer.**

$$
\boxed{\;
4\ \text{vectors}:\ A,\ Z,\ W_{+},\ W_{-};\qquad
4\ \text{real scalars}=3\ \text{Goldstones}+1\ \text{Higgs }h;\qquad
12\ \text{d.o.f. before}=12\ \text{after}\;}
$$

Before breaking: four massless vectors carry $4\times2=8$ polarisations and the doublet carries $4$ real scalars, total $12$. After breaking: three massive vectors carry $3\times3=9$, the photon carries $2$, and the Higgs carries $1$, total $12$.

## The Four Vectors

| Field | Mass | Polarizations | Charge |
|---|---:|---:|---:|
| $A_{\imath}$ | $0$ | $2$ | $0$ |
| $Z_{\imath}$ | $M_Z$ | $3$ | $0$ |
| $W_{+,\imath}$ | $M_W$ | $3$ | $+1$ |
| $W_{-,\imath}$ | $M_W$ | $3$ | $-1$ |

The masses are $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$. The photon mass is zero because the vacuum is invariant under $Q=T_3+Y$. The two charged vectors are conjugates and count as two real fields; with the two neutral fields the total is four.

## The Scalar Doublet and Its Four Real Components

The doublet is $H=(H_{+},H_{0})^T$ with $H^\dagger H=(v+h)^2/2$ in the unitary chart. Its four real components split as

| Component | After breaking | Where it goes |
|---|---|---|
| Charged real parts | $H_{\pm}$ | two charged Goldstones $\xi_\pm$ |
| Neutral real part | $H_{0}$ | one neutral Goldstone $\xi_0$ |
| Remaining radial direction | $h$ | physical Higgs of mass $m_h$ |

The three Goldstones are not extra physical particles. They are the longitudinal polarisations of $W_{\pm}$ and $Z$: three massive vectors each acquire one extra polarisation, giving $3\times1=3$ eaten directions. The remaining scalar is the Higgs.

## Degree-of-Freedom Balance

| Stage | Vectors | Scalars | Total |
|---|---:|---:|---:|
| Symmetric phase | $4\times2=8$ | $4$ | $12$ |
| Broken phase | $3\times3+1\times2=11$ | $1$ | $12$ |

No degree of freedom is lost: the three Goldstones become the longitudinal modes of the three massive vectors.

## What Is Not in the Content

There are no spin-half fields, no colour fields and no gluons. There is no second scalar doublet and no additional scalar multiplet. The content has exactly four vector fields, four real scalar components and the three eaten Goldstones.

## From the Symmetric Phase to the Broken Content

The symmetric-phase field content is four massless connections $W_{1},W_{2},W_{3},B$ and one complex doublet $H=(H_{+},H_{0})^T$. The connections are real Lorentz vectors, each with two transverse polarisations after the free Maxwell/Yang–Mills gauge redundancy is fixed, so the vector content carries $4\times2=8$ polarisations. The doublet has four real scalar components, which can be written as

$$
H=\frac{1}{\sqrt2}\begin{pmatrix}\phi_1+i\phi_2\\ \phi_3+i\phi_4\end{pmatrix}.
$$

The classical scalar kinetic term has eight first-order derivative degrees of freedom, equivalent to four real scalar fields; the count of real components is four. The total symmetric-phase content is therefore $8+4=12$ real degrees of freedom. No constraint removes a physical scalar in the symmetric phase because the scalar potential at the origin is quadratic with positive mass-squared; the doublet is a genuine four-component real scalar multiplet.

When the neutral component acquires a vacuum expectation value, the doublet is expanded as

$$
H=\frac{1}{\sqrt2}\begin{pmatrix}\pi_2+i\pi_1\\ v+h+i\pi_3\end{pmatrix},
$$

where the three $\pi_a$ are the Goldstone fields and $h$ is the radial fluctuation. The phase direction of the charged component and the two neutral directions orthogonal to the vacuum are the three Goldstone modes. In a covariant gauge they remain in the Lagrangian as unphysical scalar ghosts of the gauge transformations; in unitary gauge they are set to zero and reappear as the longitudinal polarisations of the three massive vectors. The radial field $h$ has a positive mass-squared $m_h^2=2\lambda v^2$ and remains a physical scalar.

The gauge-field sector reorganises at the same time. The charged combinations

$$
W_{\pm,\imath}=\frac{W_{1,\imath}\mp iW_{2,\imath}}{\sqrt2}
$$

have mass $M_W=\hat g\,v/2$. The neutral combinations are rotated by

$$
\begin{pmatrix}Z_{\imath}\\ A_{\imath}\end{pmatrix}
=
\begin{pmatrix}\cos\theta_W & -\sin\theta_W\\ \sin\theta_W & \cos\theta_W\end{pmatrix}
\begin{pmatrix}W_{3,\imath}\\ B_{\imath}\end{pmatrix},
\qquad
\tan\theta_W=\frac{g_{\mathrm Y}}{g},
$$

with $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $M_A=0$. The photon is the unbroken combination associated with $Q=T_3+Y$; the $Z$ is the massive orthogonal combination. The four connections are the same four fields before and after the rotation, but the mass eigenbasis is the natural basis for the broken-phase content.

## Counting Polarizations and the Little Group

A massless vector in four dimensions has two physical polarisations because the little group is $\mathrm{SO}(2)$; a massive vector has three because the little group is $\mathrm{SO}(3)$. This distinction is the source of the degree-of-freedom balance. Before breaking, each of the four connections is massless, so the vector count is $4\times2=8$. After breaking, $W_{+}$, $W_{-}$ and $Z$ are massive and each carries three polarisations; the photon remains massless and carries two. Thus the vector count is $3\times3+2=11$, and one physical scalar $h$ remains, for a total of $12$.

The three Goldstones account for the three longitudinal polarisations gained by the massive vectors. In the high-energy limit $E\gg M_W$, the longitudinal polarisation vector of a massive vector behaves as $\epsilon_{L,\imath}(p)\simeq p_{\imath}/M_W+\cdots$; the Goldstone equivalence theorem relates the amplitude with external longitudinal vectors to the amplitude with external Goldstone fields. This is why the scalar doublet has four real components before breaking and why only one physical scalar remains after breaking: three scalar components are absorbed, one stays. The count is not a bookkeeping convention; it is the matching of physical polarisations across the phase transition.

The photon masslessness is protected by the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ and by the vacuum alignment $QH_0=0$. In the neutral mass matrix the determinant is proportional to $g^2g_{\mathrm Y}^2-g^2g_{\mathrm Y}^2=0$, so one eigenvalue is exactly zero for any $g,g_{\mathrm Y}$ and any $v$. The massless eigenvector is $A_{\imath}=\sin\theta_W W_{3,\imath}+\cos\theta_W B_{\imath}$, and its coupling to the charged $W_{\pm}$ is $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. No spin-half field is needed to protect the photon mass; the protection is the residual gauge symmetry of the scalar vacuum.

## What Is Physical Content and What Is Bookkeeping

The broken-phase content contains four vector fields, one complex doublet written in components, and the potential. It does not contain a separate Goldstone particle: the Goldstones are the would-be Nambu–Goldstone modes of the spontaneously broken global part of the gauge group, and in a gauge theory they are eaten. It does not contain a second scalar doublet, a scalar singlet, an axion or a pseudoscalar; the scalar sector is exactly one complex doublet. It does not contain any spin-half field, any colour field or any gluon. The field-content list is therefore shorter than the parent Standard Model's list, where twelve spin-half species with colour multiplicity three, eight gluons and the associated antiparticles enlarge the content enormously.

The vector masses are properties of the broken field content, not additional fields. The two mass parameters $M_W$ and $M_Z$ are functions of $g,g_{\mathrm Y},v$; they do not add parameters to the four-parameter ledger. The same is true of the Higgs mass and the Higgs self-couplings: $m_h$ is the curvature of the potential at the vacuum, and the cubic and quartic couplings are fixed by $m_h$ and $v$. The only independent masses in the model are the vector masses generated by the scalar kinetic term and the scalar mass generated by the potential; there is no fermion mass because there is no spin-half field.

## Comparison with the Symmetric Content and the Parent

In the symmetric phase the four connections are massless and the scalar has four real components; in the broken phase the three massive vectors, the photon and the Higgs exhaust the same twelve degrees of freedom. The broken-phase content is thus not a new field content; it is the same content in a different vacuum and a different field basis. The two unbroken neutral generators are rotated into the photon and the $Z$, and the four real scalar components are split into three eaten Goldstones and one radial Higgs.

The parent Standard Model has the same broken electroweak content plus the QCD sector. Its vector content includes the eight gluons, which remain massless and carry two polarisations each in the confined phase; its matter content includes the twelve spin-half species and their antiparticles, with colour multiplicity three on quarks. In the bosonic category all of those fields are absent, so the total content is exactly four vectors, one complex doublet and nothing else. The absence of spin-half fields means there are no Yukawa couplings, no fermion masses and no mixing matrices; the absence of colour means there is no gluon, no colour index and no theta angle. These absences do not remove any of the electroweak vector or scalar degrees of freedom: the four connections and the doublet are retained with the same normalisations as in the parent.

## Checks on the Broken Content

First, the vector field count is four: $A$, $Z$, $W_{+}$ and $W_{-}$. Second, the massive vector count is three and the massless vector count is one. Third, the scalar content is one complex doublet, equivalently four real components, of which three are eaten and one remains. Fourth, the degree-of-freedom count is $8+4=12$ before breaking and $9+2+1=12$ after breaking. Fifth, the photon is exactly massless because $QH_0=0$ and the neutral mass matrix has a zero eigenvalue. Sixth, there is no spin-half field, no colour field and no second scalar multiplet. These checks can be made directly from the field list and the mass matrix; they do not depend on any loop calculation or on the value of $\lambda$. The broken-phase content is therefore fixed entirely by the gauge group, the scalar representation and the choice of vacuum.

## Standing

This is the broken-phase content of the Standard Model's electroweak sector with the colour and spin-half blocks deleted. The parent count is [The Broken-Phase Content: Twelve Gauge Fields, One Scalar, Twelve Species in Twenty-Four Fields](the-broken-phase-content-twelve-gauge-fields-one-scalar-twelve-species-in-twenty-four-fields.html). The breaking is [Bosonic Electroweak Symmetry Breaking](bosonic-electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html).

## Checks

1. Four vectors: $A,Z,W_{+},W_{-}$.
2. Three massive vectors and one massless photon.
3. One complex doublet, four real components.
4. Three Goldstones eaten, one Higgs remains.
5. Before: $8+4=12$; after: $11+1=12$.
6. No spin-half, colour or gluon field in the content.
7. No second doublet or extra scalar.

## Summary

The broken-phase content is four vector fields, three Goldstones and one physical Higgs. The doublet's four real components are the three Goldstones plus the radial Higgs; the three Goldstones become the longitudinal polarisations of $W_{\pm}$ and $Z$.

The degree-of-freedom count is $12$ before and $12$ after. The model contains no spin-half, colour or gluon content.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $A_{\imath}$, $Z_{\imath}$, $W_{\pm,\imath}$ | Broken-basis vectors |
| $H$ | Complex scalar doublet |
| $h$ | Physical scalar |
| $\xi_\pm$, $\xi_0$ | Goldstone fields |
| $12$ | Degree-of-freedom count on both sides |

## Further Reading

- [Bosonic Electroweak Symmetry Breaking](bosonic-electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The mass matrix and the counting in detail.
- [The Fields and Admissible Terms of the Bosonic Electroweak Model](the-fields-and-admissible-terms-of-the-bosonic-electroweak-model-four-vectors-one-doublet-and-the-dimension-four-list.html). The symmetric-phase content.
- [The Higgs Mechanism in Biquaternionic Form](the-higgs-mechanism-in-biquaternionic-form.html). The parent treatment of the eaten directions.
