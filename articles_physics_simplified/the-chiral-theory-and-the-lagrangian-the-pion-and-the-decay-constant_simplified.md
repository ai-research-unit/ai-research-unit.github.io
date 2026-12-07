# __The Chiral Theory and the Lagrangian: The Pion and the Decay Constant (simplified)__

----> <a href="../articles_physics/the-chiral-theory-and-the-lagrangian-the-pion-and-the-decay-constant.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The pion is the Goldstone boson of the spontaneously broken chiral symmetry $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R\to\mathrm{SU}(2)_V$, and in the biquaternion framework it is the adjoint of the compact $\mathrm{SU}(2)$ inside the material sector, carried by the unit real quaternion

$$
\tilde{U}=\exp\!\left(\frac{\vec{\pi}}{f_\pi}\right),\qquad \langle\tilde{U}\rangle_\natural=\tilde{U}\tilde{U}^{\natural}=e_t,\qquad \vec{\pi}=\sum_{\imath\in\{x,y,z\}}\pi_{\imath}\vec{e}_{\imath}\in\mathfrak{su}(2)\subset\mathbb{B}_\Phi,
$$

with $f_\pi$ the pion decay constant and $\langle\cdot\rangle_\natural$ the Minkowski norm — so the chiral Lagrangian is the framework's principal chiral model with the decay constant of two-flavour QCD.

## The Load-Bearing Ideas

### 1. The kinetic term, and where its coefficient comes from

$$
\mathcal{L}_\pi^{(2)}=-\frac{f_\pi^2}{2}\sum_{\imath}\mathrm{Sc}\!\left(\frac{\partial\tilde{U}}{\partial R_{\imath}}\frac{\partial\tilde{U}^{\natural}}{\partial R_{\imath}}\right),
$$

with $\mathrm{Sc}$ the scalar part, and it gives the canonical pion kinetic term $\tfrac12\sum_{\imath\in\{x,y,z\}}\bigl((\partial\pi_{\imath}/\partial r'_t)^2-(\vec{\nabla}_\Phi\pi_{\imath})^2\bigr)$ with coefficient exactly one.

The normalisation is read from the plain weight of the units, $\mathrm{Sc}(\vec{e}_j\vec{e}_{\imath})=-\delta_{j\imath}$ and $\mathrm{Sc}(T_jT_{\imath})=\tfrac14\delta_{j\imath}$, so the framework contributes the normalisation in which $f_\pi$ appears — and hence the normalisation in which the Gell-Mann–Oakes–Renner relation and the PCAC matrix element are stated. The isovector assignment is likewise not imposed: it is the adjoint of the framework's compact group.

### 2. The mass term and the Gell-Mann–Oakes–Renner relation

The symmetry-breaking term is the one transforming like the quark mass element, at lowest order in the derivative expansion and first order in $M$:

$$
\mathcal{L}_{\pi,\text{mass}}=f_\pi^2B_0\,\mathrm{Sc}\bigl(M\tilde{U}+M^{*}\tilde{U}^{*}\bigr),\qquad M=\frac{m_u+m_d}{2}e_t+i\frac{m_u-m_d}{2}\vec{e}_z,\qquad B_0=-\frac{\langle\bar{q}q\rangle}{f_\pi^2},
$$

with $B_0$ a mass-dimensioned constant setting the condensate scale, fixed so that the constant term $2f_\pi^2B_0\mathrm{Sc}(M)$ is the vacuum energy shift of the quark masses, and $\langle\bar{q}q\rangle$ the quark condensate.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Since $\tilde{U}+\tilde{U}^{*}=2\cos\frac{|\pi|}{f_\pi}e_t$ is central, the vector part of $M$ does not enter the mass term at any order in $|\pi|$: the leading-order Lagrangian is blind to $m_u-m_d$, and the isospin splitting is a next-order and electromagnetic effect. Hence $m_{\pi_\pm}^2=m_{\pi_0}^2=B_0(m_u+m_d)$ — the three masses exactly degenerate in the mass term and not merely as an isospin limit, since the term depends only on $|\pi|$ — while the observed splitting $m_{\pi_\pm}-m_{\pi_0}\approx1.5031\times10^{-22}$ is the electromagnetic-plus-next-order effect this Lagrangian does not capture.

Eliminating $B_0$ gives the GOR relation,

$$
m_\pi^2f_\pi^2=-(m_u+m_d)\langle\bar{q}q\rangle,
$$

the standard statement that the pion mass-squared is the product of the explicit breaking $m_u+m_d$ and the condensate scale.

The numerical check, with $m_\pi=4.5624\times10^{-21}$, $f_\pi=3.0098\times10^{-21}$ and $m_u+m_d=2.2876\times10^{-22}$: the relation defines $B_0=m_\pi^2/(m_u+m_d)=9.0972\times10^{-20}$ and hence $-\langle\bar{q}q\rangle=B_0f_\pi^2=8.2527\times10^{-61}$$, whose cube root is $9.3758\times10^{-21}$.

### 3. The vector current is a Noether current; the axial one is not

The unbroken isospin current is the Noether current of the diagonal $\mathrm{SU}(2)_V$ acting as $\tilde{U}\mapsto g_V\tilde{U}g_V^{*}$, built from the Maurer–Cartan form:

$$
j_{\imath\imath}=-\frac{f_\pi^2}{2}\mathrm{Sc}\!\left(\frac{\partial\tilde{U}^{\natural}}{\partial R_{\imath}}\bigl[\vec{e}_{\imath},\tilde{U}\bigr]\right)+\cdots=-\sum_{j,l}\epsilon_{\imath jl}\,\pi_j\frac{\partial\pi_l}{\partial R_{\imath}}+\cdots,
$$

the standard isovector current of the pion triplet, the two minus signs from $\partial\tilde{U}^{\natural}/\partial R_{\imath}=-\partial\tilde{U}/\partial R_{\imath}$ and $\mathrm{Sc}(\vec{e}_j\vec{e}_{\imath})=-\delta_{j\imath}$ cancelling to give the conventional normalisation.

The axial current is *not* the Noether current of a symmetry of the algebra: it is the quark axial current of the underlying theory, which fixes its nature and its anomalous divergence, and what the framework contributes is the product of elements carrying the vertex — the frame basis operator with the right multiplier $\vec{e}_z\vec{e}_{\mathrm{spt}(\imath)}$, obtained as the product $C_{\imath}\xi$ where $\xi:\tilde{Q}\mapsto-i\tilde{Q}\vec{e}_z$ is the fifth basis operator, the two central imaginaries multiplying to one.

In the isospin limit its divergence is the mass bilinear and, at the level of the chiral Lagrangian, proportional to the pion field itself,

$$
\langle\tilde{\nabla}_\Phi,\tilde{J}_{\Phi,5k}\rangle_\natural=f_\pi\,m_\pi^2\pi_{\imath}+\cdots,\qquad \langle0|j_{5\imath\imath}(0)|\pi_l(p)\rangle=if_\pi\,p_{\imath}\delta_{\imath l},
$$

which is PCAC and the defining matrix element of the decay constant.

And because every pion coupling is a derivative, the amplitude with an extra soft pion is proportional to its momentum and vanishes as that momentum goes to zero — the Adler zero — while the axial coupling to the nucleon obeys the Goldberger–Treiman relation $g_A m_N=f_\pi\,g_{\pi\,NN}$, connecting the axial charge, the nucleon mass and the pion–nucleon coupling.

### 4. What the framework establishes, interprets, and leaves as a gap

| Item | Status |
|---|---|
| the pion triplet as the adjoint of the compact $\mathrm{SU}(2)$ | established and recomputed — the isovector assignment is not imposed |
| the chiral field as a unit real quaternion | established — $\tilde{U}\tilde{U}^{\natural}=e_t$, the unbroken isospin being conjugation by a single rotor |
| the kinetic normalisation, and hence $f_\pi$'s placement | established — from the plain weight of the units |
| the GOR relation and the PCAC matrix element | standard, recomputed in the framework's normalisation |
| the axial half of the chiral group | a gap, left visible — the centre is vector-like, and no axial generator of the centre acts on the triplet |

The gap is the article's sharpest statement: the algebra supplies the diagonal isospin $\mathrm{SU}(2)_V$ and its adjoint action on the pion triplet, but no axial generator of the centre does; the fifth basis operator is an operator of the frame and not an element of the centre, so it can carry the vertex but cannot make the axial symmetry a symmetry of the algebra.

## Five-Sentence Summary

1. The pion is the Goldstone boson of $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R\to\mathrm{SU}(2)_V$, realised in the framework as the material-sector adjoint carried by the rotor $\tilde{U}=\exp(\vec{\pi}/f_\pi)$.
2. The two-derivative Lagrangian gives the canonical pion kinetic term with coefficient exactly one, the normalisation coming from the plain weight of the units.
3. The mass term yields $m_{\pi_\pm}^2=m_{\pi_0}^2=B_0(m_u+m_d)$ with exact degeneracy and the GOR relation $m_\pi^2f_\pi^2=-(m_u+m_d)\langle\bar{q}q\rangle$, checked numerically to $B_0=9.0972\times10^{-20}$.
4. The vector current is the Noether current of the diagonal isospin, while the axial current is imported from the quark theory and appears through the frame's fifth basis operator, giving PCAC, the Adler zero and the Goldberger–Treiman relation.
5. The framework supplies the field and the normalisation of $f_\pi$ but not the axial generator, so the chiral group's axial half is a gap left visible.

## One-Sentence Version

The biquaternion chiral Lagrangian reproduces the pion's kinetic term with coefficient one and the GOR relation with exact isospin degeneracy, supplies the normalisation of $f_\pi$, and fails to supply the axial generator of the chiral group.

## What This Simplification Omits

- The introduction's companion-article list, the fermionic derivation of chiral symmetry and its breaking, the pion-adjoint derivation, the frame-basis-operator algebra in full, the two-sided chiral-pair equations, the biquaternion-reading section, the open questions, the legacy Pauli gamma formulation, the summary, the notation table and the further reading.

Kept: the claim with the chiral field and its two constraints; the framework's established/interpreted/gap framing; the kinetic Lagrangian with its coefficient-one result and both trace normalisations; the mass term with $M$, $M^*$, $B_0$ and the condensate; the $|\pi|$ argument for exact degeneracy and $1.5031\times10^{-22}$; the GOR relation; every numerical input and output including $8.2527\times10^{-61}$$ and the cube root; the vector current with its sign cancellation; the axial current's non-Noether status with $C_{\imath}\xi$ and $\xi$; PCAC with both formulae; the Adler zero; Goldberger–Treiman; and the four-row status table with the vector-like-centre gap.
