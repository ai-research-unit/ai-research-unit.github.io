# __The Mean-Field Corner of the Bosonic Electroweak Model: $N=2$ and the Doublet Gradient__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-mean-field-corner-of-the-bosonic-electroweak-model-n-2-and-the-doublet-gradient_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The mean-field corner treats the scalar doublet as an $N=2$ complex field (four real components) with the quartic interaction replaced by a self-consistent mass term, while retaining the doublet gradient $|D_{\imath} H|^2$. For $N=2$ the mean-field approximation is not controlled by a large-$N$ limit: there are four real components, of which three are Goldstone directions, and the gradient stiffness of those directions is fixed by $v$. There is no fermionic mean field and no colour condensate.

**The answer.**

$$
\boxed{\;
H=\frac{\sigma}{\sqrt2}U\chi_0,\qquad
\mathcal F_{\mathrm{MF}}
=\int d^3x\left[
\frac12(\nabla\sigma)^2+\frac{\sigma^2}{4}\operatorname{tr}\bigl(\partial_iU^\dagger\partial_iU\bigr)
+V_{\mathrm{MF}}(\sigma)
\right],\qquad
N=2\ \text{complex};\;}
$$

with $V_{\mathrm{MF}}(\sigma)$ obtained by replacing $(H^\dagger H)^2$ by its mean-field value and the gauge fields supplying the covariant gradient.

## The Mean-Field Replacement

Write the potential as

$$
V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2
=\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2+\text{const},
\qquad v^2=\frac{\mu^2}{\lambda}.
$$

The mean-field (Hartree) replacement of the quartic is

$$
(H^\dagger H)^2\longrightarrow 2\langle H^\dagger H\rangle H^\dagger H-\langle H^\dagger H\rangle^2 .
$$

In the homogeneous phase $\langle H^\dagger H\rangle=\sigma_0^2/2$ and the effective quadratic coefficient is

$$
m_{\mathrm{MF}}^2=-\mu^2+2\lambda\langle H^\dagger H\rangle .
$$

The saddle condition $\partial V_{\mathrm{MF}}/\partial\langle H^\dagger H\rangle=0$ gives $\langle H^\dagger H\rangle=v^2/2$ and sets the static quadratic coefficient $m_{\mathrm{MF}}^2=-\mu^2+2\lambda\langle H^\dagger H\rangle$ to zero. The static Hartree potential is therefore flat in the modulus direction as well as in the Goldstone directions; it does not by itself produce the physical radial mass. The physical masses $m_h^2=2\lambda v^2=2\mu^2$ and $m_\pi^2=0$ come from the Gaussian fluctuations around the saddle, not from the curvature of the static $V_{\mathrm{MF}}$. This is one way the $N=2$ mean-field treatment is incomplete; it neglects the fluctuation determinant and the running of $\lambda$ and is only the leading term of a $1/N$ expansion.

## The Doublet Gradient

The kinetic term supplies the gradient energy of the doublet:

$$
\mathcal L_{\mathrm{grad}}=(D_{\imath} H)^\dagger D_{\imath} H .
$$

In the polar decomposition $H=(\sigma/\sqrt2)U\chi_0$ with $U=e^{i\pi_{a}\tau_a/v}$ this becomes

$$
(D_{\imath} H)^\dagger D_{\imath} H
=\frac12(\partial_{\imath}\sigma)^2
+\frac{\sigma^2}{4}\operatorname{tr}\bigl[(D_{\imath} U)^\dagger D_{\imath} U\bigr].
$$

In the vacuum $\sigma=v$ the second term is

$$
\frac{v^2}{4}\operatorname{tr}\bigl[(D_{\imath} U)^\dagger D_{\imath} U\bigr],
$$

the chiral term with coefficient $v^2/4$. Expanding $U=e^{i\pi_{a}\tau_a/v}$ shows that the canonically normalised Goldstone fields have kinetic coefficient $1/2$; the gauge fields enter through $D_{\imath} U$. There is no separate gradient term for the three eaten directions after gauge fixing; they become the longitudinal vector modes.

## The $N=2$ Caveat

The doublet has $N=2$ complex components, i.e. $4$ real fields. A large-$N$ expansion would take $N\to\infty$ with $\lambda N$ fixed and would make the mean-field saddle exact at leading order; here $N=2$ is small, so:

- the Goldstone fluctuations are not suppressed;
- the radial-Higgs loop and gauge loops renormalise $\lambda$ and $v$;
- the mean-field critical exponents of the $O(4)$ model are not the exact ones (the exact $O(4)$ exponents require the full renormalisation group);
- the mean-field treatment is a qualitative leading approximation, not an exact solution.

The gauge fields add their own fluctuations; the scalar gradient and the gauge curvature are the two derivative terms of the dimension-four density. No spin-half field contributes to the mean field, and there is no colour condensate or colour gradient.

## The Mean-Field Approximation and Its Saddle

The mean-field (Hartree) approximation replaces the quartic interaction by a self-consistent quadratic mass term. For a complex doublet $H$ with $N=2$ components the potential is

$$
V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2
=\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2-\frac{\lambda v^4}{4},
\qquad v^2=\frac{\mu^2}{\lambda}.
$$

Writing $H^\dagger H=\rho$, the Hartree replacement is

$$
\rho^2\to 2\langle\rho\rangle\rho-\langle\rho\rangle^2,
$$

so that the mean-field potential is

$$
V_{\mathrm{MF}}(\rho)=-\mu^2\rho+\lambda\left(2\langle\rho\rangle\rho-\langle\rho\rangle^2\right).
$$

The saddle condition $\partial V_{\mathrm{MF}}/\partial\langle\rho\rangle=0$ gives $\langle\rho\rangle=v^2/2$. Substituting this value into the coefficient of $\rho$ gives the effective quadratic mass

$$
m_{\mathrm{MF}}^2=-\mu^2+2\lambda\langle\rho\rangle
=-\mu^2+\lambda v^2=0.
$$

The static Hartree potential is therefore flat in the modulus direction, as well as in the three Goldstone directions: it is constant along the entire gauge orbit and along the radial direction at the saddle. The physical radial mass $m_h^2=2\lambda v^2=2\mu^2$ does not come from the curvature of this static potential; it comes from the Gaussian fluctuation determinant around the saddle, which is the next order in the expansion. This is a general feature of the Hartree approximation: it captures the saddle and the symmetry-breaking pattern but not the fluctuation spectrum unless the one-loop correction is added.

The mean-field approximation for $N=2$ is not controlled by a large-$N$ expansion. In an $O(2N)$ model with $N\to\infty$ and $\lambda N$ fixed, the Hartree saddle becomes exact at leading order and the fluctuations are suppressed by $1/N$; here $N=2$ is small (four real components), so the fluctuations are not suppressed and the mean-field exponents and masses are only qualitative. The one-loop corrections renormalise $\lambda$ and $v$ and generate the physical radial mass; the full renormalisation-group analysis of the $O(4)$ scalar theory gives the correct exponents, not the mean-field values.

## The Doublet Gradient and the Chiral Term

The gradient energy of the doublet is contained in the covariant kinetic term

$$
\mathcal L_{\mathrm{grad}}=(D_{\imath} H)^\dagger D_{\imath} H,
$$

where $D_{\imath} H=(\partial_{\imath}+ig\tau_aW_{a,\imath}+ig_{\mathrm Y}YB_{\imath})H$. In the polar decomposition

$$
H=\frac{\sigma}{\sqrt2}U\chi_0,\qquad
U=e^{i\pi_{a}\tau_{a}/v},\qquad
\chi_0=\begin{pmatrix}0\\1\end{pmatrix},
$$

with $\sigma\ge0$ the modulus (so $\sigma=v$ in the vacuum) and $U\in\mathrm{SU}(2)$ the Goldstone orientation. The derivative of $H$ gives

$$
(D_{\imath} H)^\dagger D_{\imath} H
=\frac12(\partial_{\imath}\sigma)^2
+\frac{\sigma^2}{4}\operatorname{tr}\left[(D_{\imath} U)^\dagger D_{\imath} U\right],
$$

where the trace is over the $\mathrm{SU}(2)$ indices and the covariant derivative of $U$ includes the gauge fields. In the vacuum $\sigma=v$ the second term is

$$
\frac{v^2}{4}\operatorname{tr}\left[(D_{\imath} U)^\dagger D_{\imath} U\right],
$$

which is the electroweak chiral Lagrangian with coefficient $v^2/4$. Expanding $U$ around the identity with $\tau_{a}$ the Pauli matrices gives the canonically normalized Goldstone kinetic term $\tfrac12(\partial_{\imath}\pi_{a})^2$ and the gauge–Goldstone couplings; the three Goldstone directions are eaten by $W_{\pm}$ and $Z$ in the broken phase. The modulus $\sigma$ is the radial Higgs degree of freedom; its fluctuation is $h=\sigma-v$. The gradient term therefore contains both the radial modulus gradient and the Goldstone stiffness; the coefficient of the latter is fixed by $v$, not by an independent coupling.

The mean-field free energy in the static homogeneous approximation is

$$
\mathcal F_{\mathrm{MF}}
=\int d^3x\left[
\frac12(\nabla\sigma)^2
+\frac{\sigma^2}{4}\operatorname{tr}\left(\partial_iU^\dagger\partial_iU\right)
+V_{\mathrm{MF}}(\sigma)
\right],
$$

with the gauge fields supplying the covariant gradient in the broken phase. The gradient stiffness of the Goldstone directions is $\sigma^2/4$; in the vacuum it is $v^2/4$, giving the chiral coefficient. The radial stiffness is one; there is no independent gradient term for the radial mode beyond the canonical kinetic term. There is no fermionic mean field, no colour condensate and no colour gradient, because there are no spin-half fields and no colour group in the category.

## Fluctuations and the Meaning of the Approximation

To recover the physical spectrum from the mean-field description one must include the Gaussian fluctuations around the saddle. The radial fluctuation has a mass determined by the curvature of the effective potential including the one-loop correction; at tree level in the shifted field the mass is $m_h^2=2\lambda v^2$, and the Goldstone fluctuations are massless in the absence of gauge fields (they are eaten when gauge fields are included). The gauge fields acquire masses $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ from the gradient term evaluated at $\sigma=v$. The one-loop fluctuation determinant also produces the Coleman–Weinberg corrections to the potential and the running of $\lambda$ and $v$; these are the corrections that make the mean-field treatment quantitative rather than merely qualitative.

The mean-field corner is therefore a useful organizing approximation for the scalar sector of the bosonic electroweak model: it displays the $N=2$ complex doublet content, the $O(4)$ symmetry of the quartic potential, the pattern of symmetry breaking and the chiral gradient term. It is not an exact solution because $N=2$ is small, and it does not by itself determine the radial mass or the critical exponents; those require the fluctuation analysis. It contains no spin-half mean field and no colour condensate; the only fields are the bosonic gauge connections and the scalar doublet.

## Additional Structural Notes

## The O(4) Structure and Fluctuations

The scalar doublet has four real components and the quartic potential is $O(4)$ symmetric before gauge and hypercharge interactions are turned on. In the mean-field treatment the order parameter is a four-vector; the saddle breaks $O(4)$ to $O(3)$, producing three massless Goldstone directions and one radial mode. The gauge Fields select a subgroup of the $O(4)$ symmetry and make three of the would-be Goldstones the longitudinal polarisations of the massive vectors, while the radial mode remains as the Higgs. The doublet gradient term in the polar decomposition has the modulus gradient $\frac12(\partial\sigma)^2$ and the Goldstone stiffness $\frac{\sigma^2}{4}\operatorname{tr}[(D_{\imath} U)^\dagger D_{\imath} U]$, which in the vacuum becomes the chiral coefficient $v^2/4$. The mean-field free energy captures this gradient structure and the symmetry-breaking pattern, but it does not by itself give the radial mass or the one-loop renormalisation of $\lambda$ and $v$; those require the Gaussian fluctuation determinant. The $N=2$ complex doublet is small in the large-$N$ sense, so the mean-field approximation is only the leading term of a $1/N$ expansion and is not exact. There is no fermionic mean field, no colour condensate and no colour gradient; the only fields are the four gauge connections and the scalar doublet, and the effective potential is bounded below for positive $\lambda$ with the electroweak vacuum stable at one loop.

## Checks on the Mean-Field Corner

First, $N=2$ complex doublet equals four real components: one modulus and three Goldstone directions. Second, the mean-field replacement is $(H^\dagger H)^2\to2\langle H^\dagger H\rangle H^\dagger H-\langle H^\dagger H\rangle^2$. Third, the saddle is $\langle H^\dagger H\rangle=v^2/2$; the static Hartree quadratic coefficient vanishes and the physical radial mass $m_h^2=2\lambda v^2$ comes from fluctuations. Fourth, the gradient term gives $\tfrac12(\partial\sigma)^2+\tfrac{v^2}{4}\operatorname{tr}[(D_{\imath} U)^\dagger D_{\imath} U]$, with the chiral coefficient fixed by $v$. Fifth, $N=2$ is small: the mean field is leading in a $1/N$ expansion, not exact, and fluctuations renormalise $\lambda$ and $v$. Sixth, there is no fermionic mean field and no colour condensate. These checks confirm that the mean-field corner captures the symmetry-breaking structure and gradient stiffness of the bosonic electroweak model while leaving the fluctuation spectrum and renormalisation to the full quantum treatment.

## Checks

1. $N=2$ complex doublet = four real components; one modulus and three Goldstones.
2. Mean-field replacement $(H^\dagger H)^2\to2\langle H^\dagger H\rangle H^\dagger H-\langle H^\dagger H\rangle^2$.
3. Saddle $\langle H^\dagger H\rangle=v^2/2$; static Hartree quadratic coefficient vanishes; physical radial mass $m_h^2=2\lambda v^2$ comes from fluctuations.
4. Gradient term gives $\frac12(\partial\sigma)^2+\frac{v^2}{4}\operatorname{tr}[(D_{\imath} U)^\dagger D_{\imath} U]$.
5. $N=2$ is small: mean field is leading in a $1/N$ expansion, not exact; fluctuations renormalise $\lambda,v$.
6. No fermionic mean field, no colour condensate.

## Summary

The mean-field corner treats the $N=2$ complex doublet by replacing the quartic with a self-consistent mass and keeping the doublet gradient. The saddle has $\langle H^\dagger H\rangle=v^2/2$, and the static Hartree potential is flat; the physical radial mass $m_h^2=2\lambda v^2$ comes from fluctuations about the saddle.

The gradient term gives the chiral Goldstone stiffness $v^2/4$ and the modulus gradient. Because $N=2$ is small, the mean-field approximation is not exact; fluctuations and gauge loops renormalise the parameters, and there is no fermion or colour condensate.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $N$ | Number of complex doublet components ($N=2$) |
| $\sigma$ | Modulus of the doublet |
| $U$ | Goldstone orientation |
| $v$ | Vacuum expectation value |
| $\lambda$ | Quartic coupling |

## Further Reading

- [The Mean-Field Corner of the Electroweak Model](the-mean-field-corner-of-the-electroweak-model-n-2-and-the-doublet-gradient.html). The parent mean-field corner.
- [The Fields and Admissible Terms of the Bosonic Electroweak Model](the-fields-and-admissible-terms-of-the-bosonic-electroweak-model-four-vectors-one-doublet-and-the-dimension-four-list.html). The doublet content.
- [The Effective Theory of the Bosonic Electroweak Model](the-effective-theory-of-the-bosonic-electroweak-model-the-derivative-cut-the-electroweak-chiral-lagrangian-and-the-matching-at-m-w.html). The derivative expansion of the chiral term.
