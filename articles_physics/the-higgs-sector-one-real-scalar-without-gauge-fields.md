# __The Higgs Sector: One Real Scalar Without Gauge Fields__

----> <a href="../articles_physics_simplified/the-higgs-sector-one-real-scalar-without-gauge-fields_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The Higgs sector is the bosonic electroweak model with all gauge connections deleted. It keeps one real scalar $h$ with a quartic potential, two parameters $m_h$ and $v$ (equivalently $m_h$ and $\lambda=m_h^2/(2v^2)$), and no Goldstones, since without gauge fields there is no local symmetry to eat them. It is renormalisable and has no spin-half or colour content.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{Higgs}}
=\frac12\partial_{\imath} h\,\partial_{\imath} h
-\frac12m_h^2h^2
-\frac{m_h^2}{2v}h^3
-\frac{m_h^2}{8v^2}h^4
+\text{constant},\qquad
\lambda=\frac{m_h^2}{2v^2} .\;}
$$

The quadratic term gives the mass $m_h$; the cubic and quartic terms are fixed by $v$ and $m_h$.

## The Density

In the Standard Model the scalar doublet potential is

$$
V(H)=\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2 .
$$

Writing the neutral component as $H=(0,(v+h)/\sqrt2)$ and deleting the three Goldstone directions and all gauge fields gives

$$
V(h)=\frac{\lambda}{4}(h^2+2vh)^2
=\frac12m_h^2h^2+\frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4,
\qquad m_h^2=2\lambda v^2 .
$$

The constant term is $V(0)=\lambda v^4/4=m_h^2v^2/8$; it is the vacuum energy and drops out of the equations of motion. The density is

$$
\mathcal L_{\mathrm{Higgs}}
=\frac12\partial_{\imath} h\,\partial_{\imath} h
-\frac12m_h^2h^2
-\frac{m_h^2}{2v}h^3
-\frac{m_h^2}{8v^2}h^4 .
$$

The parameters are two: $m_h$ and $v$; the quartic $\lambda$ is fixed by $m_h^2/(2v^2)$. There is one real degree of freedom, no Goldstone, no gauge field, no spin-half field and no colour.

## The Field Equation and the Solutions

The equation of motion is

$$
\Box h+m_h^2h+\frac{3m_h^2}{2v}h^2+\frac{m_h^2}{2v^2}h^3=0 .
$$

The vacuum is $h=0$ with $V'(0)=0$. The linearised equation is $(\Box+m_h^2)h=0$, giving the free scalar mode of mass $m_h$; the propagator is $i/(p^2-m_h^2+i\varepsilon)$.

Two simple solutions:

- **Homogeneous oscillation.** For spatially constant $h(t)$, $\ddot h+V'(h)=0$. Small oscillations around $h=0$ have frequency $m_h$; finite oscillations are anharmonic because of the cubic and quartic terms.
- **Static kink (1+1 dimensions).** With $V=\lambda/4(h^2-v^2)^2$, the static solution connecting $h=-v$ at $x\to-\infty$ to $h=+v$ at $x\to+\infty$ is $h(x)=v\tanh(\sqrt{\lambda/2}\,vx)$, with energy $M_{\mathrm{kink}}=\frac{2\sqrt2}{3}\sqrt\lambda\,v^3$ per unit transverse area. It exists only in the one-dimensional spatial reduction considered here.

The potential is bounded below for $\lambda>0$ and has its minimum at $h=0$ in the shifted field; the unshifted field has minima at $h=\pm v$.

## Renormalisability and Quantum Content

The Higgs sector is a one-component real scalar with a cubic and quartic potential. All divergences are absorbed by the two parameters $m_h$ and $v$ (mass and quartic/cubic normalization) and the wave-function renormalisation; the theory is renormalisable. In the one-loop beta function the quartic runs as

$$
\beta_\lambda=\frac{9\lambda^2}{8\pi^2}=\frac{18\lambda^2}{16\pi^2},
$$

the one-real-scalar value: the gauge and top-Yukawa contributions of the Standard Model are absent. The only physical particle is the neutral scalar $h$; there is no $W$, $Z$, photon, Goldstone, fermion or gluon.

The Feynman rules are one propagator and two vertices: the cubic $h^3$ in the convention above the cubic vertex is $-i\,3m_h^2/v$ (three legs) and the quartic vertex is $-i\,3m_h^2/v^2$ (four legs). No gauge or colour indices attach.

## From the Doublet to the Real Scalar

The scalar doublet potential is

$$
V(H)=\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2
=\lambda\left(\frac{(v+h)^2}{2}-\frac{v^2}{2}\right)^2
=\frac{\lambda}{4}(h^2+2vh)^2,
$$

after setting $H=(0,(v+h)/\sqrt2)^T$ and deleting the three Goldstone directions. Expanding gives

$$
V(h)=\frac{\lambda}{4}(h^2+2vh)^2
=\lambda v^2h^2+\lambda vh^3+\frac{\lambda}{4}h^4
=\frac12m_h^2h^2+\frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4,
$$

with $m_h^2=2\lambda v^2$. The constant vacuum energy is $V(0)=\lambda v^4/4=m_h^2v^2/8$ and is dropped. The Lagrangian is

$$
\mathcal L_{\mathrm{Higgs}}
=\frac12\partial_{\imath} h\,\partial_{\imath} h
-\frac12m_h^2h^2-\frac{m_h^2}{2v}h^3-\frac{m_h^2}{8v^2}h^4.
$$

The independent parameters are two, $m_h$ and $v$; the quartic $\lambda=m_h^2/(2v^2)$ is fixed by them. There is one real degree of freedom; there are no Goldstones because there is no local gauge symmetry to eat them, no gauge fields and no spin-half or colour fields. If one instead keeps the unshifted field $\varphi$ with minima at $\pm v$, the potential is the double-well form $\lambda(\varphi^2-v^2)^2/4$; the shifted field $h=\varphi-v$ is the one with the physical mass $m_h$ and the cubic coupling.

## Field Equation, Quantisation and Renormalisation

The equation of motion is

$$
\Box h+m_h^2h+\frac{3m_h^2}{2v}h^2+\frac{m_h^2}{2v^2}h^3=0.
$$

The linearized equation is $(\Box+m_h^2)h=0$ with the free scalar propagator $i/(p^2-m_h^2+i\varepsilon)$. The cubic vertex is obtained from the term $-m_h^2h^3/(2v)$: the functional derivative gives $-i\,3m_h^2/v$ for three external legs. The quartic vertex is obtained from $-m_h^2h^4/(8v^2)$: the functional derivative gives $-i\,3m_h^2/v^2$ for four external legs. There is one propagator and two interaction vertices; no gauge, colour or spinor indices attach to them.

The model is renormalisable with two parameters plus the field wave-function renormalisation. The divergences are the scalar self-energy, the $h^3$ vertex and the $h^4$ vertex; the mass counterterm, cubic counterterm and quartic counterterm are related by the symmetry-breaking origin of the potential, so the independent counterterms are the two parameters $m_h$ and $v$ and the wave function. The one-loop beta function of the quartic in this normalization is

$$
16\pi^2\beta_\lambda=18\lambda^2,
\qquad\text{i.e.}\qquad
\beta_\lambda=\frac{9\lambda^2}{8\pi^2},
$$

which is the one-real-scalar value. The factor follows from the normalization $\lambda$ in $\lambda/4(h^2+2vh)^2$; in the convention $V=\lambda\varphi^4/4$ of a single real scalar, the standard beta function is $3\lambda^2/(16\pi^2)$ for the coefficient of $\varphi^4/4!$, and converting to the $\lambda(\varphi^2-v^2)^2/4$ normalization gives $18\lambda^2/(16\pi^2)$. There are no gauge-boson loops, no top-Yukawa loops and no colour factors. The model has a Landau pole at high scale, as any single scalar quartic does, and is trivial in the continuum limit without a cutoff; within its cutoff it is a consistent renormalisable effective description.

## Solutions and Classical Structure

Two simple classical solutions illustrate the dynamics:

- **Homogeneous oscillations.** For spatially constant $h(t)$, the equation is $\ddot h+V'(h)=0$. Small oscillations around $h=0$ have frequency $m_h$; finite oscillations are anharmonic because of the cubic and quartic terms, and the period depends on the amplitude.
- **Static kink in one spatial dimension.** With the unshifted field and potential $V=\lambda(\varphi^2-v^2)^2/4$, the static solution connecting $\varphi=-v$ at $x\to-\infty$ to $\varphi=+v$ at $x\to+\infty$ is

$$
\varphi(x)=v\tanh\left(\sqrt{\frac{\lambda}{2}}\,vx\right),
$$

with energy per unit transverse area

$$
M_{\mathrm{kink}}=\frac{2\sqrt2}{3}\sqrt{\lambda}\,v^3 .
$$

The kink exists in the (1+1)-dimensional reduction of the scalar theory; in four dimensions it is a domain wall with tension equal to the kink mass. It is a classical solution of the real scalar sector, not a particle of the four-dimensional spectrum; the four-dimensional spectrum contains the single scalar $h$ of mass $m_h$.

The potential is bounded below for $\lambda>0$; the shifted vacuum $h=0$ is the minimum. There is no spontaneous symmetry breaking of a gauge symmetry and no Goldstone theorem because there is no continuous global symmetry in the potential (the double well has at most a discrete $\mathbb Z_2$ symmetry in the unshifted field, which is explicitly broken by the cubic term in the shifted field). The scalar sector therefore has one massive particle and no massless mode.

## Additional Structural Notes

## Further Remarks on the Scalar Sector

The one-real-scalar model is the gauge-field-free limit of the bosonic electroweak scalar sector. Its potential has the double-well form before shifting and a single minimum in the shifted field; the cubic and quartic self-couplings are not independent parameters but are fixed by the same $m_h$ and $v$ that determine the mass and vacuum expectation value. This relation is a consequence of the original symmetry-breaking potential and is preserved by renormalisation: the one-loop divergences of the cubic and quartic vertices are absorbed by the same counterterms that renormalise $m_h$ and $v$, up to the field wave-function renormalisation. The model is therefore predictively fixed once $m_h$ and $v$ are specified, with no independent scalar self-coupling beyond the quartic $\lambda=m_h^2/(2v^2)$. The beta function $16\pi^2\beta_\lambda=18\lambda^2$ is the one-real-scalar value in the normalization $V=\lambda/4(h^2+2vh)^2$; the positive sign means the quartic grows toward a Landau pole in the ultraviolet, where the one-loop description fails. The classical kink solution of the unshifted potential has tension $2\sqrt2\sqrt\lambda v^3/3$ and illustrates the domain-wall structure of the double well, while the four-dimensional spectrum contains only the single neutral scalar of mass $m_h$. There are no gauge fields, no Goldstones, no spin-half fields and no colour, so the model has no gauge anomaly, no Yukawa coupling and no mixing parameter; it is the minimal renormalisable scalar sector of the bosonic electroweak category.

## Checks on the Higgs Sector

First, there is one real scalar $h$ with two parameters $m_h$ and $v$ and $\lambda=m_h^2/(2v^2)$. Second, the cubic coefficient is $m_h^2/(2v)$ and the quartic coefficient is $m_h^2/(8v^2)$; the vacuum energy is $m_h^2v^2/8$. Third, the equation of motion is $\Box h+m_h^2h+3m_h^2h^2/(2v)+m_h^2h^3/(2v^2)=0$. Fourth, the model is renormalisable with two parameters plus wave-function renormalisation, and its quartic beta function is $18\lambda^2/(16\pi^2)$. Fifth, there are no gauge fields, no Goldstones, no spin-half fields and no colour. Sixth, the physical spectrum is one neutral scalar of mass $m_h$. These checks verify that the Higgs sector is the consistent gauge-field-free limit of the bosonic electroweak model.

## Additional Structural Notes

## Renormalisation and the Scalar Potential

The one-real-scalar sector has a single quartic coupling and a single mass parameter, and its renormalisation is minimal: the divergent diagrams are the tadpole, the self-energy, the cubic vertex and the quartic vertex. In the shifted field the cubic and quartic couplings are not independent; both are fixed by $m_h$ and $v$, which is the remnant of the original symmetry-breaking potential. The one-loop counterterms can be chosen to absorb the divergences into $m_h$, $v$ and the field wave function, leaving no independent cubic counterterm. The one-loop beta function in the normalization $V=\frac{\lambda}{4}(h^2+2vh)^2$ is $16\pi^2\beta_\lambda=18\lambda^2$; the corresponding mass anomalous dimension and the wave-function renormalisation are also fixed by $\lambda$. The model is perturbatively renormalisable and unitary at tree level, with a Landau pole at high scale where the quartic becomes strong. The potential is bounded below for $\lambda>0$; for $\lambda<0$ it is unbounded and the vacuum is unstable. There is no gauge field, no Goldstone, no spin-half field and no colour, so there are no gauge anomalies, no Yukawa couplings and no mixing parameters. The classical kink solution of the unshifted double-well potential has tension $2\sqrt2\sqrt\lambda v^3/3$ and is a domain-wall configuration of the (1+1)-dimensional reduction; in four dimensions the only physical state is the neutral scalar $h$ of mass $m_h$.

## Standing

The sector is the second particular case of [The Particular Cases of the Bosonic Electroweak Model](the-particular-cases-of-the-bosonic-electroweak-model-charged-proca-the-higgs-sector-and-the-free-bosonic-layer.html). The scalar doublet is [The Two Vector Masses and the Higgs Potential](the-two-vector-masses-and-the-higgs-potential-one-doublet-four-parameters-and-the-tadpole-condition.html). The free limit is [The Free Bosonic Layer](the-free-bosonic-layer-maxwell-proca-and-klein-gordon.html).

## Checks

1. One real scalar $h$; two parameters $m_h$ and $v$; $\lambda=m_h^2/(2v^2)$.
2. Cubic coefficient $m_h^2/(2v)$, quartic $m_h^2/(8v^2)$; vacuum energy $m_h^2v^2/8$.
3. Equation of motion $\Box h+m_h^2h+3m_h^2 h^2/(2v)+m_h^2 h^3/(2v^2)=0$.
4. Renormalisable with two parameters plus wave-function renormalisation; $\beta_\lambda=18\lambda^2/(16\pi^2)$.
5. No gauge fields, no Goldstones, no spin-half, no colour.
6. Physical spectrum: one neutral scalar of mass $m_h$.

## Summary

The Higgs sector is one real scalar with the potential $\lambda(H^\dagger H-v^2/2)^2$ restricted to the radial direction. It has two parameters, $m_h$ and $v$, and a cubic and quartic self-coupling fixed by them.

It is renormalisable, has one physical scalar, and has no gauge fields, Goldstones, spin-half fields or colour. Its one-loop quartic beta function is the one-real-scalar value $18\lambda^2/(16\pi^2)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $h$ | Real Higgs scalar |
| $m_h$ | Higgs mass |
| $v$ | Vacuum expectation value |
| $\lambda$ | Quartic coupling, $m_h^2/(2v^2)$ |

## Further Reading

- [The Particular Cases of the Bosonic Electroweak Model](the-particular-cases-of-the-bosonic-electroweak-model-charged-proca-the-higgs-sector-and-the-free-bosonic-layer.html). The three cases.
- [The Two Vector Masses and the Higgs Potential](the-two-vector-masses-and-the-higgs-potential-one-doublet-four-parameters-and-the-tadpole-condition.html). The doublet potential.
- [The Free Bosonic Layer](the-free-bosonic-layer-maxwell-proca-and-klein-gordon.html). Free Klein–Gordon limit.
