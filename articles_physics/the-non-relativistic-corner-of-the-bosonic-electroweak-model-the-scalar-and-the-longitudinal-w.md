# __The Non-Relativistic Corner of the Bosonic Electroweak Model: The Scalar and the Longitudinal $W$__


----> <a href="../articles_physics_simplified/the-non-relativistic-corner-of-the-bosonic-electroweak-model-the-scalar-and-the-longitudinal-w_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** In the non-relativistic corner the bosonic electroweak model has two heavy modes with a particle-like slow limit: the real Higgs scalar and the longitudinal component of the massive vector. The scalar obeys a non-relativistic Schrödinger equation with a quartic/cubic potential; the longitudinal $W$ inherits the Goldstone mode's derivative coupling and is not a slowly varying Galilean field once its energy reaches $M_W$. There are no spin-half carriers, so the Pauli Hamiltonian and the Thomas half of spin precession are absent.

**The answer.**

$$
\boxed{\;
h(\mathbf x,t)=\frac{1}{\sqrt{2m_h}}\Bigl(e^{-im_ht}\psi_h+e^{+im_ht}\psi_h^*\Bigr),\qquad
i\partial_t\psi_h=-\frac{\nabla^2}{2m_h}\psi_h+V_{\mathrm{nl}}(\psi_h,\psi_h^*);
\;}
$$

for the longitudinal vector, the equivalence theorem replaces $W_L$ by the eaten Goldstone $\phi$ at energies $E\gg M_W$; the non-relativistic expansion of a Proca field keeps the spatial polarisation and the constraint $\partial_iW_{i}=0$ at leading order.

## The Scalar Corner

For a real scalar with mass $m_h$, the Klein–Gordon equation $(\Box+m_h^2)h=0$ in the non-relativistic limit $E=m_h+\epsilon$, $|\epsilon|\ll m_h$ becomes

$$
i\partial_t\psi_h=-\frac{\nabla^2}{2m_h}\psi_h+\cdots ,
$$

with $\psi_h$ the positive-frequency envelope. The cubic and quartic self-interactions of [The Higgs Sector](the-higgs-sector-one-real-scalar-without-gauge-fields.html) generate the non-relativistic potential

$$
V_{\mathrm{nl}}(\psi_h,\psi_h^*)
=\frac{m_h^2}{2v}\frac{1}{\sqrt{2m_h}}\left(\psi_h e^{-im_ht}+\psi_h^*e^{im_ht}\right)^3
+\frac{m_h^2}{8v^2}\frac{1}{2m_h}\left(\psi_h e^{-im_ht}+\psi_h^*e^{im_ht}\right)^4 .
$$

In the non-relativistic regime the rapidly oscillating factors average out; the leading term is the quartic contact interaction of order $m_h^2/v^2$, while the cubic term averages to zero over a period. The scalar has one real degree of freedom and no spin.

## The Longitudinal $W$

A massive vector field has three polarisations. In the rest frame the longitudinal polarisation is the spatial direction along the momentum; its equation is the Proca equation

$$
\partial_{\imath} W_{\imath\jmath}+M_W^2W_{\jmath}=0,\qquad
\partial_{\imath} W_{\imath}=0 .
$$

At energies $E\gg M_W$ the longitudinal polarisation is dominated by the eaten Goldstone direction. The equivalence theorem states

$$
\mathcal M\bigl(W_L(p_1),\ldots\bigr)
=\mathcal M\bigl(\phi(p_1),\ldots\bigr)
+O\!\left(\frac{M_W}{E}\right),
$$

so the high-energy behaviour of longitudinal $W$'s is that of the corresponding Goldstone scalars of the doublet. In the non-relativistic corner $p\ll M_W$ the longitudinal mode is not separated from the vector; the full Proca constraint and three polarisations must be kept. The non-relativistic expansion of the Proca field gives a Galilean kinetic term $p^2/(2M_W)$ for the spatial vector components at leading order, with the longitudinal component constrained by $\partial_iW_{i}=0$ in the absence of sources.

The longitudinal $W$ is not a stable non-relativistic particle once interactions are turned on at energies above $M_W$; its production and scattering are governed by the equivalence theorem and by the Higgs sector that unitarises the amplitudes.

## The Absence of Spin-Half Thomas Precession

In the parent Electroweak Model the non-relativistic corner contains the spin-half carriers (quarks and charged leptons) and their Thomas–BMT precession. In the bosonic model there are no spin-half fields: the scalar is spin-zero and the massive vectors are spin-one with no Pauli spinor.

Consequently:

- there is no Pauli Hamiltonian and no spin–orbit term from a two-component spinor;
- there is no Thomas half multiplying a spin–orbit coupling of a spin-half carrier;
- there is no anomalous magnetic moment $a=(g-2)/2$ of a spin-half field;
- the only slow mode of the scalar is its envelope $\psi_h$; the vector's polarisation is not a spin-half two-state system.

A spin-one Proca field has a polarisation vector and a magnetic dipole coupling, but the spin-half Thomas–BMT structure of the parent is absent. The bosonic non-relativistic corner is therefore the scalar envelope plus the constrained longitudinal vector mode.

## The Non-Relativistic Scalar Envelope

For a free real scalar of mass $m_h$, the mode expansion is

$$
h(\mathbf x,t)
=\int\frac{d^3p}{(2\pi)^3\sqrt{2\omega_p}}
\left[a(\mathbf p)e^{-i\omega_pt+i\mathbf p\cdot\mathbf x}
+a^\dagger(\mathbf p)e^{i\omega_pt-i\mathbf p\cdot\mathbf x}\right],
\qquad
\omega_p=\sqrt{\mathbf p^2+m_h^2}.
$$

In the non-relativistic regime $|\mathbf p|\ll m_h$ and $\omega_p=m_h+\mathbf p^2/(2m_h)+\cdots$, the positive-frequency part can be written as $e^{-im_ht}$ times a slowly varying envelope $\psi_h(\mathbf x,t)$:

$$
h(\mathbf x,t)=\frac{1}{\sqrt{2m_h}}
\left(e^{-im_ht}\psi_h(\mathbf x,t)+e^{im_ht}\psi_h^*(\mathbf x,t)\right).
$$

Substituting into the Klein–Gordon equation and dropping the rapidly oscillating second-derivative terms gives the Schrödinger equation

$$
i\partial_t\psi_h=-\frac{\nabla^2}{2m_h}\psi_h+\cdots.
$$

The scalar has no conserved particle number in the relativistic theory (it is a real field, so its antiparticle is itself), so the non-relativistic envelope is a complex field only as a convenient packaging of the real field; for the free scalar the envelope satisfies the Schrödinger equation with the mass $m_h$ and no potential.

With the cubic and quartic self-interactions, the potential becomes

$$
V_{\mathrm{nl}}(\psi_h,\psi_h^*)
=\frac{m_h^2}{2v}\frac{1}{\sqrt{2m_h}}
\left(\psi_he^{-im_ht}+\psi_h^*e^{im_ht}\right)^3
+\frac{m_h^2}{8v^2}\frac{1}{2m_h}
\left(\psi_he^{-im_ht}+\psi_h^*e^{im_ht}\right)^4.
$$

The cubic term oscillates at frequencies $\pm m_h,\pm3m_h$ and averages to zero over a period in the leading non-relativistic approximation; the quartic term has a non-oscillating piece proportional to $|\psi_h|^4$, giving a contact interaction of order $m_h^2/v^2$ (with the appropriate $1/m_h^2$ normalization). The scalar is spin zero; there is no spinor index and no magnetic coupling.

## The Longitudinal Vector Mode

A free massive vector of mass $M_W$ has the Proca equation

$$
\partial_{\imath} W_{\imath\jmath}+M_W^2W_{\jmath}=0,
\qquad
\partial_{\imath} W_{\imath}=0.
$$

The constraint removes one of the four components, leaving three polarisations. In the rest frame the three polarisations are the three spatial directions; the longitudinal polarisation relative to a momentum $\mathbf p$ is the one with polarisation vector pointing along $\mathbf p$. At energies $E\gg M_W$ the longitudinal polarisation vector is approximately $p_{\imath}/M_W$ plus corrections, and the Goldstone equivalence theorem states that the amplitude with an external longitudinal $W$ equals the amplitude with the corresponding eaten Goldstone $\phi$ up to corrections of order $M_W/E$:

$$
\mathcal M(W_L(p_1),\ldots)
=\mathcal M(\phi(p_1),\ldots)+O\left(\frac{M_W}{E}\right).
$$

In the non-relativistic corner $E\ll M_W$ (or $|\mathbf p|\ll M_W$), the longitudinal and transverse polarisations are on the same footing and the full Proca field with its three polarisations and the constraint must be retained. The non-relativistic limit of the Proca field gives a Schrödinger-like equation for the spatial polarisation components with the kinetic term $\mathbf p^2/(2M_W)$; the constraint $\partial_{\imath} W_{\imath}=0$ relates the time component $W_{0}$ to the divergence of the spatial components, and in the stationary or source-free non-relativistic limit it reduces to the transversality condition $\nabla\cdot\mathbf W\simeq0$ at leading order in $|\mathbf p|/M_W$. The longitudinal mode is not an independent Galilean scalar particle; it is part of the constrained vector field, and at high energy it is equivalent to the Goldstone scalar.

The longitudinal $W$ is unstable once decays are kinematically allowed; in the purely bosonic model the allowed decay channels are into other bosons if the mass permits. Its production and scattering at high energy are governed by the equivalence theorem and by the Higgs exchange that unitarises the amplitudes. There are no fermion decay channels.

## Absence of Spin-Half Thomas Precession

In the parent Electroweak Model the non-relativistic corner contains spin-half quarks and leptons; their two-component Pauli spinors have a spin–orbit coupling and exhibit Thomas–BMT precession in an external electromagnetic field, with the Thomas half arising from composing Lorentz boosts. In the bosonic electroweak model there are no spin-half fields:

- there is no Pauli spinor and no Pauli Hamiltonian;
- there is no spin–orbit term of a spin-half carrier and hence no Thomas half;
- there is no anomalous magnetic moment $a=(g-2)/2$ of a spin-half field;
- the only slow scalar mode is the envelope $\psi_h$ of the real Higgs; the vector polarisations are not a two-state spin-half system.

A spin-one Proca field has a polarisation vector and a magnetic dipole coupling; its precession in a magnetic field is a spin-one effect, not the Thomas–BMT precession of a spin-half two-component spinor. The bosonic non-relativistic corner is therefore the scalar envelope plus the constrained vector modes, with no spin-half Thomas precession and no colour carriers.

## Additional Structural Notes

## Corrections to the Non-Relativistic Expansion

The non-relativistic expansion of the real scalar is controlled by $|\mathbf p|/m_h$ and by the amplitude of the field relative to $v$. The leading Schrödinger equation for the envelope $\psi_h$ receives corrections at order $\mathbf p^4/m_h^3$ from the expansion of $\omega_p=\sqrt{\mathbf p^2+m_h^2}$, at order $m_h/v$ from the cubic interaction and at order $m_h^2/v^2$ from the quartic. The cubic term oscillates at frequency $m_h$ and averages to zero in the leading non-relativistic approximation; it can contribute through virtual exchanges or in a background with a slow time dependence, but it does not generate a static contact potential at leading order. The quartic term generates the contact interaction $|\psi_h|^4$ with strength of order $m_h^2/v^2$ after the appropriate $1/(2m_h)^2$ normalization. The vector field expansion is controlled by $|\mathbf p|/M_W$; the constraint $\partial_{\imath} W_{\imath}=0$ expresses the time component in terms of the divergence of the spatial components, and in the non-relativistic limit the spatial components obey a Schrödinger-like equation with mass $M_W$ and a constraint that removes one longitudinal component in the source-free case. At energies above $M_W$ the longitudinal polarization is replaced by the eaten Goldstone through the equivalence theorem, so the high-energy behaviour is scalar-like while the low-energy behaviour is that of a constrained massive vector. There are no spin-half fields, so no Pauli spinor, no spin–orbit Thomas half, no anomalous spin-half magnetic moment and no colour Thomas term appear; the only slow modes are the scalar envelope and the vector polarisations.

## Checks on the Non-Relativistic Corner

First, the scalar non-relativistic limit is the Schrödinger equation for $\psi_h$ with mass $m_h$; the cubic term averages out and the quartic contact survives. Second, the longitudinal $W$ is a constrained Proca mode with $\partial_{\imath} W_{\imath}=0$, and at $E\gg M_W$ it is described by the Goldstone through the equivalence theorem. Third, there is no spin-half carrier, no Pauli Hamiltonian, no Thomas half and no spin-half anomalous magnetic moment. Fourth, the physical modes are the one real scalar envelope and the constrained vector polarisations. Fifth, there is no colour carrier or colour Thomas term. These checks confirm that the non-relativistic corner contains only the bosonic scalar envelope and massive-vector modes and that the spin-half Thomas precession of the parent is absent.

## Checks

1. Scalar non-relativistic limit: Schrödinger equation for $\psi_h$ with mass $m_h$; cubic averages out, quartic contact survives.
2. Longitudinal $W$: Proca field with constraint $\partial_{\imath} W_{\imath}=0$; equivalence theorem at $E\gg M_W$.
3. No spin-half carrier, no Pauli Hamiltonian, no Thomas half, no anomalous spin-half magnetic moment.
4. Physical modes: one real scalar envelope and the constrained vector polarisations.
5. No colour carrier or colour Thomas term.

## Summary

In the non-relativistic corner the bosonic electroweak model has a Schrödinger envelope for the Higgs scalar and a constrained longitudinal $W$ mode. At high energy the longitudinal $W$ is described by the Goldstone via the equivalence theorem.

There are no spin-half carriers, so there is no Pauli spin–orbit term, no Thomas half and no spin-half anomalous magnetic moment. The corner contains only the scalar envelope and the vector polarisations.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\psi_h$ | Non-relativistic scalar envelope |
| $W_L$ | Longitudinal vector mode |
| $\phi$ | Eaten Goldstone |
| $M_W$ | Vector mass |
| $m_h$ | Scalar mass |

## Further Reading

- [The Non-Relativistic Corner of the Electroweak Model](the-non-relativistic-corner-of-the-electroweak-model-thomas-precession-and-the-charged-carriers.html). The parent with spin-half Thomas precession.
- [The Short-Wavelength Corner of the Bosonic Electroweak Model](the-short-wavelength-corner-of-the-bosonic-electroweak-model-the-scalar-the-longitudinal-mode-and-the-equivalence-theorem.html). The equivalence theorem.
- [The Higgs Sector](the-higgs-sector-one-real-scalar-without-gauge-fields.html). The scalar potential.
