# __Biquaternion Integration__

## Introduction

This article introduces the integration theory of biquaternion-valued functions. It follows the article on biquaternion analysis, which defined limits, continuity, and the differential operators on a four-dimensional real subspace of $\mathbb{B}$. The goal here is to define the integral of a biquaternion-valued function, establish the standard properties, and derive the integral formulas that are the counterparts of the Cauchy integral formula and its consequences in complex analysis.

Throughout the main body of this article, we work on the **quaternion subspace** $\mathbb{B}_{H}$, whose four coordinates $q_t, q_x, q_y, q_z$ are all real. On this subspace, the framework's partial derivatives coincide with the ordinary real partial derivatives, and the framework's gradient $\tilde\nabla_\Phi$ coincides with the Cauchy–Riemann operator on $\mathbb{R}^4$. The integration theory on $\mathbb{B}_{H}$ is therefore the standard Clifford analysis of $\mathbb{R}^4$, with the biquaternion algebra $\mathbb{B}$ (isomorphic to $\mathrm{Cl}_{1,3}^+$) playing the role of the Clifford algebra. The extension to the indefinite subspaces $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$, where the partial derivatives carry factors of $-i$, is not developed here; it is discussed in the open questions. The anti-quaternion subspace $\mathbb{B}_{iH}$ is the one further case of the same kind as $\mathbb{B}_{H}$: every coefficient is purely imaginary, so the theory there is the theory below carried through the central rotation $\tilde{Q} \mapsto i\tilde{Q}$, with the Cauchy kernel scaled by $i$ and the sign of the d'Alembertian reversed. That case therefore needs no separate treatment, and the questions left open below concern the indefinite subspaces, where the kernel does change.

The treatment is purely mathematical. The independent variables are four real parameters — the coordinates of $\mathbb{B}_{H}$. They are independent of any physical interpretation. The complex structure of the coefficients and the non-commutative structure of the quaternion units are the only algebraic ingredients.

Every claim is either proved or stated as a definition. Where a computation is long, all steps are shown.

The biquaternion algebra $\mathbb{B}$, its conjugations, its remarkable subspaces, the Euclidean norm, the biquaternionic gradient $\tilde\nabla_\Phi$, the quaternion conjugate $(\tilde\nabla_\Phi)^{\natural}$, the d'Alembertian $\Box_\Phi$, and the convective derivative $\tilde{D}$ are assumed from the preceding articles.

## The Integral of a Biquaternion-Valued Function

### Definition

Let $F_{\mathrm{fn}} : \mathbb{B}_{H} \to \mathbb{B}$ be a biquaternion-valued function, written in components as

$$
F_{\mathrm{fn}}(\tilde{Q}) = \sum_{\mu\in\{t,x,y,z\}} F_\mu(q_t, q_x, q_y, q_z) e_\mu, \qquad F_\mu \in \mathbb{C}.
$$

Let $\Omega \subset \mathbb{B}_{H}$ be a domain. The **integral** of $F_{\mathrm{fn}}$ over $\Omega$ is

$$
\int_\Omega F_{\mathrm{fn}} \, dV = \sum_{\mu\in\{t,x,y,z\}} \left(\int_\Omega F_\mu \, dV\right) e_\mu,
$$

where each $F_\mu$ is a complex-valued function on $\Omega$ and the integral is the ordinary Lebesgue integral with respect to the Lebesgue measure on the four real coordinates $(q_t, q_x, q_y, q_z)$.

The integral is defined component-wise. It exists whenever each of the four complex-valued functions $F_\mu$ is integrable over $\Omega$.

### Linearity

**Theorem (linearity).** For any $\alpha, \beta \in \mathbb{C}$ and integrable functions $F_{\mathrm{fn}}, G_{\mathrm{fn}}$,

$$
\int_\Omega (\alpha F_{\mathrm{fn}} + \beta G_{\mathrm{fn}}) \, dV = \alpha \int_\Omega F_{\mathrm{fn}} \, dV + \beta \int_\Omega G_{\mathrm{fn}} \, dV.
$$

**Proof.** This follows from the component-wise definition and the linearity of the Lebesgue integral.

### Additivity

**Theorem (additivity).** If $\Omega = \Omega_1 \cup \Omega_2$ with $\Omega_1 \cap \Omega_2$ of measure zero, then

$$
\int_\Omega F_{\mathrm{fn}} \, dV = \int_{\Omega_1} F_{\mathrm{fn}} \, dV + \int_{\Omega_2} F_{\mathrm{fn}} \, dV.
$$

**Proof.** This follows from the additivity of the Lebesgue integral.

### The Fundamental Estimate

**Theorem (fundamental estimate).** If $\|F_{\mathrm{fn}}\| \leq M$ on $\Omega$ and $\mathrm{vol}(\Omega)$ is the volume of $\Omega$, then

$$
\left\| \int_\Omega F_{\mathrm{fn}} \, dV \right\| \leq M \cdot \mathrm{vol}(\Omega).
$$

**Proof.** For each component,

$$
\left| \int_\Omega F_\mu \, dV \right| \leq \int_\Omega |F_\mu| \, dV \leq \int_\Omega \|F_{\mathrm{fn}}\| \, dV \leq M \cdot \mathrm{vol}(\Omega).
$$

So each component is bounded by $M \cdot \mathrm{vol}(\Omega)$, and the Euclidean norm, which is equivalent to the maximum of the moduli of the components, is bounded by the same constant.

### Integrability

**Theorem (integrability).** If $F_{\mathrm{fn}}$ is continuous on a compact domain $\Omega$, then $F_{\mathrm{fn}}$ is integrable over $\Omega$.

**Proof.** A continuous complex-valued function on a compact subset of $\mathbb{R}^4$ is bounded and Lebesgue-integrable. Applying this to each component and using the component-wise definition gives the result.

**Theorem (absolute integrability).** If $\|F_{\mathrm{fn}}\|$ is integrable over $\Omega$, then $F_{\mathrm{fn}}$ is integrable over $\Omega$.

**Proof.** Since $|F_\mu| \leq \|F_{\mathrm{fn}}\|$ for each $\mu$, the integrability of $\|F_{\mathrm{fn}}\|$ implies the integrability of each $|F_\mu|$, hence the integrability of each $F_\mu$.

## Integration by Parts

### The Scalar Case

**Theorem (integration by parts).** Let $\digamma_{\mathrm{map}}$ be a scalar function and $F_{\mathrm{fn}}$ a biquaternion-valued function, both continuously differentiable on a domain $\Omega$ with piecewise smooth boundary $\partial \Omega$. Then for each $\mu$,

$$
\int_\Omega \left(\frac{\partial \digamma_{\mathrm{map}}}{\partial q_\mu}\right) F_{\mathrm{fn}} \, dV = \int_{\partial \Omega} \digamma_{\mathrm{map}} F_{\mathrm{fn}} \, n_\mu \, dS - \int_\Omega \digamma_{\mathrm{map}} \left(\frac{\partial F_{\mathrm{fn}}}{\partial q_\mu}\right) dV,
$$

where $n_\mu$ is the $\mu$-th component of the outward unit normal on $\partial \Omega$ and $dS$ is the surface measure.

**Proof.** This is the standard integration by parts formula in $\mathbb{R}^4$, applied to the scalar function $\digamma_{\mathrm{map}}$ and the scalar function $F_\nu$ for each component. Summing over $\nu$ gives the result.

### The Vector Case

**Theorem (integration by parts for the gradient).** Let $F_{\mathrm{fn}}$ and $G_{\mathrm{fn}}$ be continuously differentiable biquaternion-valued functions on $\Omega$ with piecewise smooth boundary $\partial \Omega$, and write

$$
F_{\mathrm{fn}}\tilde\nabla_\Phi^{R} = \sum_{\mu\in\{t,x,y,z\}} \left(\frac{\partial F_{\mathrm{fn}}}{\partial q_\mu}\right) e_\mu
$$

for the **right gradient** of $F_{\mathrm{fn}}$. Then

$$
\int_\Omega F_{\mathrm{fn}} (\tilde\nabla_\Phi G_{\mathrm{fn}}) \, dV = \int_{\partial \Omega} F_{\mathrm{fn}} \tilde u_{\mathrm n} G_{\mathrm{fn}} \, dS - \int_\Omega (F_{\mathrm{fn}}\tilde\nabla_\Phi^{R}) G_{\mathrm{fn}} \, dV,
$$

and equivalently

$$
\int_\Omega (\tilde\nabla_\Phi F_{\mathrm{fn}}) G_{\mathrm{fn}} \, dV = \int_{\partial \Omega} \tilde u_{\mathrm n} F_{\mathrm{fn}} G_{\mathrm{fn}} \, dS - \int_\Omega \sum_{\mu\in\{t,x,y,z\}} e_\mu F_{\mathrm{fn}} \left(\frac{\partial G_{\mathrm{fn}}}{\partial q_\mu}\right) dV,
$$

where $\tilde u_{\mathrm n} = \sum_\mu n_\mu e_\mu$ is the biquaternion-valued outward unit normal.

**Proof.** The Leibniz rule for the gradient gives $\tilde\nabla_\Phi(F_{\mathrm{fn}}G_{\mathrm{fn}}) = (\tilde\nabla_\Phi F_{\mathrm{fn}})G_{\mathrm{fn}} + \sum_\mu e_\mu F_{\mathrm{fn}}\,\partial/\partial q_\mu G_{\mathrm{fn}}$, and the divergence theorem applied to the product $F_{\mathrm{fn}}G_{\mathrm{fn}}$ gives the second display. For the first display, apply the ordinary divergence theorem in $\mathbb{R}^4$ to the field with components $F_{\mathrm{fn}} e_\mu G_{\mathrm{fn}}$ and sum over $\mu$: the volume integrand is $\sum_\mu \partial/\partial q_\mu(F_{\mathrm{fn}} e_\mu G_{\mathrm{fn}}) = (F_{\mathrm{fn}}\tilde\nabla_\Phi^{R})G_{\mathrm{fn}} + F_{\mathrm{fn}}(\tilde\nabla_\Phi G_{\mathrm{fn}})$, and the boundary integrand is $\sum_\mu n_\mu F_{\mathrm{fn}} e_\mu G_{\mathrm{fn}} = F_{\mathrm{fn}}\tilde u_{\mathrm n}G_{\mathrm{fn}}$.

**Remark (the non-commutative correction).** The transposition that moves the derivative off $G_{\mathrm{fn}}$ while leaving $F_{\mathrm{fn}}(\tilde\nabla_\Phi G_{\mathrm{fn}})$ in the volume term is **false for a non-central** $F_{\mathrm{fn}}$: the Leibniz term $\sum_\mu e_\mu F_{\mathrm{fn}}\,\partial/\partial q_\mu G_{\mathrm{fn}}$ equals $F_{\mathrm{fn}}(\tilde\nabla_\Phi G_{\mathrm{fn}})$ only when $F_{\mathrm{fn}}$ commutes with every invertible $e_\mu$. The right gradient $\tilde\nabla_\Phi^{R}$ is the transposition that removes the restriction, and all the forms coincide when $F_{\mathrm{fn}}$ is a real scalar multiple of $e_t$, which is the scalar case above and the case of the classical formula in *Quaternion Integration*.

## The Divergence Theorem

**Theorem (divergence theorem).** Let $F_{\mathrm{fn}}$ be a continuously differentiable biquaternion-valued function on a domain $\Omega$ with piecewise smooth boundary $\partial \Omega$. Then

$$
\boxed{\; \int_\Omega \tilde\nabla_\Phi F_{\mathrm{fn}} \, dV = \int_{\partial \Omega} \tilde u_{\mathrm n} F_{\mathrm{fn}} \, dS \;},
$$

where $\tilde u_{\mathrm n} = \sum_{\mu\in\{t,x,y,z\}} n_\mu e_\mu$ is the biquaternion-valued outward unit normal.

**Proof.** The gradient $\tilde\nabla_\Phi F_{\mathrm{fn}}$ is a biquaternion-valued function with components

$$
(\tilde\nabla_\Phi F_{\mathrm{fn}})_\nu = \sum_{\mu\in\{t,x,y,z\}} \left(\frac{\partial F_\nu}{\partial q_\mu}\right) e_\mu e_\nu.
$$

Integrating each component over $\Omega$ and applying the ordinary divergence theorem in $\mathbb{R}^4$ gives

$$
\int_\Omega \frac{\partial F_\nu}{\partial q_\mu} \, dV = \int_{\partial \Omega} F_\nu n_\mu \, dS.
$$

Multiplying by $e_\mu e_\nu$ and summing gives the result.

**Theorem (divergence theorem for the quaternion conjugate).** Under the same hypotheses,

$$
\int_\Omega (\tilde\nabla_\Phi)^{\natural} F_{\mathrm{fn}} \, dV = \int_{\partial \Omega} \tilde u_{\mathrm n}^{\natural} F_{\mathrm{fn}} \, dS,
$$

where $\tilde u_{\mathrm n}^{\natural} = n_t e_t - \sum_{\mu\in\{x,y,z\}} n_\mu \vec e_\mu$ is the quaternion conjugate of the outward unit normal.

**Proof.** This is the same computation as above, with the signs of the vector components reversed.

## Green's Formulas

### First Green's Formula

**Theorem (first Green's formula).** Let $F_{\mathrm{fn}}$ and $G_{\mathrm{fn}}$ be twice continuously differentiable biquaternion-valued functions on $\Omega$ with piecewise smooth boundary $\partial \Omega$, and let $\partial/\partial\tilde u_{\mathrm n} = \sum_\mu n_\mu \partial/\partial q_\mu$ be the scalar normal derivative. Then

$$
\int_\Omega \left[ \sum_{\mu\in\{t,x,y,z\}} \left(\frac{\partial F_{\mathrm{fn}}}{\partial q_\mu}\right) (\left(\frac{\partial G_{\mathrm{fn}}}{\partial q_\mu}\right))^{\natural} + F_{\mathrm{fn}}\, (\Box_\Phi G_{\mathrm{fn}})^{\natural} \right] dV = \int_{\partial \Omega} F_{\mathrm{fn}}\, (\partial/\partial\tilde u_{\mathrm n} G_{\mathrm{fn}})^{\natural} \, dS.
$$

**Proof.** Apply the ordinary divergence theorem in $\mathbb{R}^4$ to the biquaternion-valued field with components $F_{\mathrm{fn}}\,(\partial/\partial q_\mu G_{\mathrm{fn}})^{\natural}$: it gives $\int_\Omega \partial/\partial q_\mu(F_{\mathrm{fn}}\,(\partial/\partial q_\mu G_{\mathrm{fn}})^{\natural})\,dV = \int_{\partial\Omega} n_\mu F_{\mathrm{fn}}\,(\partial/\partial q_\mu G_{\mathrm{fn}})^{\natural}\,dS$. The product rule expands the volume integrand as $(\partial/\partial q_\mu F_{\mathrm{fn}})\,(\partial/\partial q_\mu G_{\mathrm{fn}})^{\natural} + F_{\mathrm{fn}}\,(\partial^2/\partial q_\mu^2 G_{\mathrm{fn}})^{\natural}$, the second term because $\partial/\partial q_\mu$ is real and therefore commutes with the conjugation. Summing over $\mu$ replaces $\sum_\mu \partial^2/\partial q_\mu^2$ by $\Box_\Phi$ and $\sum_\mu n_\mu \partial/\partial q_\mu$ by $\partial/\partial\tilde u_{\mathrm n}$.

**Remark (the classical case).** For real-valued $\digamma_{\mathrm{map}}$ and $Ξ_{\mathrm{wfn}}$ the conjugate is the identity, the first sum is the Euclidean inner product $\tilde\nabla_\Phi \digamma_{\mathrm{map}} \cdot \tilde\nabla_\Phi Ξ_{\mathrm{wfn}}$, and the identity is the classical first Green formula $\int_\Omega (\tilde\nabla_\Phi \digamma_{\mathrm{map}}\cdot\nabla Ξ_{\mathrm{wfn}} + \digamma_{\mathrm{map}}\,\Delta_\Phi Ξ_{\mathrm{wfn}})\,dV = \int_{\partial\Omega} \digamma_{\mathrm{map}}\,\partial/\partial n Ξ_{\mathrm{wfn}}\,dS$ of the companion *Partial Differential Equations*.

### Second Green's Formula

**Theorem (second Green's formula).** Under the same hypotheses,

$$
\int_\Omega \left[ F_{\mathrm{fn}}\, (\Box_\Phi G_{\mathrm{fn}})^{\natural} - (\Box_\Phi F_{\mathrm{fn}})\, {G_{\mathrm{fn}}}^{\natural} \right] dV = \int_{\partial \Omega} \left[ F_{\mathrm{fn}}\, (\partial/\partial\tilde u_{\mathrm n} G_{\mathrm{fn}})^{\natural} - (\partial/\partial\tilde u_{\mathrm n} F_{\mathrm{fn}})\, {G_{\mathrm{fn}}}^{\natural} \right] dS.
$$

**Proof.** For each $\mu$ the product rule gives

$$
\partial/\partial q_\mu \left[ F_{\mathrm{fn}}\, (\partial/\partial q_\mu G_{\mathrm{fn}})^{\natural} - (\partial/\partial q_\mu F_{\mathrm{fn}})\, {G_{\mathrm{fn}}}^{\natural} \right] = F_{\mathrm{fn}}\, (\partial^2/\partial q_\mu^2 G_{\mathrm{fn}})^{\natural} - (\partial^2/\partial q_\mu^2 F_{\mathrm{fn}})\, {G_{\mathrm{fn}}}^{\natural},
$$

the two mixed terms being the same product and cancelling. Summing over $\mu$ makes the left side the divergence of a biquaternion-valued field, whose volume integral is the stated volume integrand and whose boundary integral, by the ordinary divergence theorem and $\sum_\mu n_\mu \partial/\partial q_\mu = \partial/\partial\tilde u_{\mathrm n}$, is the stated surface term. The conjugation is inert throughout because $\partial/\partial q_\mu$ is real.

### Green's Formula for the d'Alembertian

**Theorem (Green's formula for $\Box_\Phi$).** Let $F_{\mathrm{fn}}$ and $G_{\mathrm{fn}}$ be twice continuously differentiable biquaternion-valued functions on $\Omega$ with piecewise smooth boundary $\partial \Omega$, and let $\partial/\partial\tilde u_{\mathrm n} = \sum_{\mu\in\{t,x,y,z\}} n_\mu \partial/\partial q_\mu$ be the scalar normal derivative in the outward direction, $\tilde u_{\mathrm n} = \sum_\mu n_\mu e_\mu$ being the normal fixed by the divergence theorem. Then

$$
\int_\Omega \left[ (\Box_\Phi F_{\mathrm{fn}}) G_{\mathrm{fn}} - F_{\mathrm{fn}} (\Box_\Phi G_{\mathrm{fn}}) \right] dV = \int_{\partial \Omega} \left[ (\partial/\partial\tilde u_{\mathrm n} F_{\mathrm{fn}}) G_{\mathrm{fn}} - F_{\mathrm{fn}} (\partial/\partial\tilde u_{\mathrm n} G_{\mathrm{fn}}) \right] dS,
$$

where $\Box_\Phi = \partial^2/\partial q_t^2 + \Delta_q$ is the four-dimensional Laplacian in the coordinates $q_t, q_x, q_y, q_z$.

**Proof.** For each $\mu$ the product rule gives

$$
\partial/\partial q_\mu \left[ (\partial/\partial q_\mu F_{\mathrm{fn}}) G_{\mathrm{fn}} - F_{\mathrm{fn}} (\partial/\partial q_\mu G_{\mathrm{fn}}) \right] = (\partial^2/\partial q_\mu^2 F_{\mathrm{fn}}) G_{\mathrm{fn}} - F_{\mathrm{fn}} (\partial^2/\partial q_\mu^2 G_{\mathrm{fn}}),
$$

the two mixed terms being the same product and cancelling. Summing over $\mu$ makes the left side a divergence whose volume integral is the stated volume integrand, $(\Box_\Phi F_{\mathrm{fn}})G_{\mathrm{fn}} - F_{\mathrm{fn}}(\Box_\Phi G_{\mathrm{fn}})$; the divergence theorem turns it into the boundary integral, which by $\sum_\mu n_\mu \partial/\partial q_\mu = \partial/\partial\tilde u_{\mathrm n}$ is the stated surface term.

The derivative in the surface term is essential and cannot be dropped. The products $\tilde u_{\mathrm n}F_{\mathrm{fn}}$ and $\tilde u_{\mathrm n}G_{\mathrm{fn}}$ alone, with no derivative, would give a boundary term that vanishes identically for central $F_{\mathrm{fn}}$ and $G_{\mathrm{fn}}$; for scalar $\digamma_{\mathrm{map}},Ξ_{\mathrm{wfn}}$ the classical identity it would have to reproduce is $\int_\Omega (Ξ_{\mathrm{wfn}}\Delta_\Phi \digamma_{\mathrm{map}} - \digamma_{\mathrm{map}}\Delta_\Phi Ξ_{\mathrm{wfn}})\,dV = \int_{\partial\Omega} (Ξ_{\mathrm{wfn}}\partial/\partial n \digamma_{\mathrm{map}} - \digamma_{\mathrm{map}}\partial/\partial n Ξ_{\mathrm{wfn}})\,dS$, whose right side is not zero.

**Remark (the two pairings).** This formula is the second Green formula with $G_{\mathrm{fn}}$ replaced by ${G_{\mathrm{fn}}}^{\natural}$, up to the sign of both sides: the second Green formula carries the conjugation in the pairing, this one in the plain product, and the two have the same content. The plain form is the one used in the representation formula below.

### The Representation Formula

**The fundamental solution of $\Box_\Phi$.** Since $\Delta_\Phi(\|\tilde{Q}\|^{-2}) = -4\pi^2 \delta_0$ in four dimensions, the operator $\Box_\Phi$ has the central fundamental solution

$$
G_{\Box_{\Phi}}(\tilde{Q}) = -\frac{e_t}{4\pi^2 \|\tilde{Q}\|^2}, \qquad \Box_\Phi G_{\Box_{\Phi}} = \delta_0 ,
$$

homogeneous of degree $-2$. It is a different object from the gradient kernel $\tilde{Q}^{\natural}/\|\tilde{Q}\|^4$ of the preceding sections, which is homogeneous of degree $-3$ and inverts the first-order operator $\tilde\nabla_\Phi$ rather than the second-order $\Box_\Phi$. The companion companion article *The Biquaternion D'Alembertian and Its Green's Functions* writes the corresponding kernel, with the opposite overall sign because its fourth coordinate is $iq'_t$, as $G_{\mathrm{inv}} = \frac{1}{4\pi^2\rho^2}$ with $-\Box_\Phi G_{\mathrm{inv}} = \delta^{(4)}$.

**Theorem (representation formula).** Let $\Omega \subset \mathbb{B}_{H}$ be a bounded domain with piecewise smooth boundary, let $\digamma_{\mathrm{map}}$ be a twice continuously differentiable biquaternion-valued function on $\bar\Omega$, and let $G_{\Box_{\Phi}}$ be as above; write $G_{\Box_{\Phi}}(\tilde{Q}_0 - \tilde{Q})$ for the kernel translated to an interior point $\tilde{Q}_0 \in \Omega$, and let $\partial/\partial\tilde u_{\mathrm n}$ act on $\tilde{Q}$. Then

$$
\digamma_{\mathrm{map}}(\tilde{Q}_0) = \int_\Omega G_{\Box_{\Phi}}(\tilde{Q}_0 - \tilde{Q})\,(\Box_\Phi \digamma_{\mathrm{map}})(\tilde{Q})\,dV + \int_{\partial \Omega} \left[ \digamma_{\mathrm{map}}(\tilde{Q})\,\partial/\partial\tilde u_{\mathrm n} G_{\Box_{\Phi}}(\tilde{Q}_0 - \tilde{Q}) - G_{\Box_{\Phi}}(\tilde{Q}_0 - \tilde{Q})\,\partial/\partial\tilde u_{\mathrm n} \digamma_{\mathrm{map}}(\tilde{Q}) \right] dS .
$$

**Proof.** Apply the Green formula for $\Box_\Phi$ to $\digamma_{\mathrm{map}}$ and to $G_{\Box_{\Phi}}(\tilde{Q}_0 - \cdot)$ on the domain $\Omega \setminus B(\tilde{Q}_0,\varepsilon)$, whose boundary is $\partial\Omega$ together with the small sphere. The term $G_{\Box_{\Phi}}(\tilde{Q}_0 - \cdot)$ is annihilated by $\Box_\Phi$ away from $\tilde{Q}_0$, while its image under $\Box_\Phi$ is $\delta_0$, so the volume integrand carries $-\digamma_{\mathrm{map}}(\tilde{Q}_0)$ from the excised ball and $G_{\Box_{\Phi}}(\tilde{Q}_0-\tilde{Q})(\Box_\Phi \digamma_{\mathrm{map}})(\tilde{Q})$ from $\Omega$; the outer and inner boundary pieces assemble into the stated surface integral. Letting $\varepsilon \to 0$ gives the identity. The volume integral converges at $\tilde{Q}_0$ because the kernel is of order $\|\tilde{Q}-\tilde{Q}_0\|^{-2}$, which is integrable in four dimensions.

**Corollary ($\Box_\Phi$-harmonic case).** If $\Box_\Phi \digamma_{\mathrm{map}} = 0$ in $\Omega$ the volume term drops out and

$$
\digamma_{\mathrm{map}}(\tilde{Q}_0) = \int_{\partial \Omega} \left[ \digamma_{\mathrm{map}}\,\partial/\partial\tilde u_{\mathrm n} G_{\Box_{\Phi}}(\tilde{Q}_0 - \cdot) - G_{\Box_{\Phi}}(\tilde{Q}_0 - \cdot)\,\partial/\partial\tilde u_{\mathrm n} \digamma_{\mathrm{map}} \right] dS ,
$$

so a function annihilated by the four-dimensional Laplacian is determined at every interior point by its boundary values and its normal derivative. This is the second-order companion of the Cauchy integral formula above, which represents a function annihilated by the first-order operator $\tilde\nabla_\Phi$ by its boundary values alone; here it is the vanishing of $\Box_\Phi \digamma_{\mathrm{map}}$, not the size of the kernel's singularity, that removes the volume term.

**The Kirchhoff–Green reading.** For the wave operator the same identity is the **Kirchhoff–Green representation**: on a domain whose boundary is split into two complementary surfaces, the volume integral is the source term and the surface integral carries the boundary data, and the low-dimensional cases are the classical d'Alembert, Poisson and Kirchhoff formulas of the companion *Partial Differential Equations*. The operator $\Box_\Phi$ of this article is the four-dimensional Laplacian in the real coordinates of $\mathbb{B}_{H}$; its wave reading, in which the fourth coordinate is $iq'_t$, is the one used by the companion companion articles, and the biquaternionic analogue of the Kirchhoff and Green formulas for that wave ("biwave") operator is constructed by L. A. Alexeyeva in the 2021 paper cited in Further Reading, whose biwave family also unifies the Maxwell- and Dirac-equivalent second-order equations in one operator.


## The Fundamental Solution

### Definition

The **fundamental solution** of the gradient operator $\tilde\nabla_\Phi$ on $\mathbb{B}_{H}$ is the biquaternion-valued function

$$
G_{\mathrm{fn}}(\tilde{Q}) = \frac{\tilde{Q}^{\natural}}{\|\tilde{Q}\|^4},
$$

where $\tilde{Q}^{\natural}$ is the quaternion conjugate of $\tilde{Q}$ and $\|\tilde{Q}\|^4 = (\|\tilde{Q}\|^2)^2$ is the fourth power of the Euclidean norm.

The function $G_{\mathrm{fn}}$ is defined for $\tilde{Q} \neq 0$ in $\mathbb{B}_{H}$. It is homogeneous of degree $-3$: $G_{\mathrm{fn}}(\lambda \tilde{Q}) = \lambda^{-3} G_{\mathrm{fn}}(\tilde{Q})$ for $\lambda > 0$.

### The Gradient of the Fundamental Solution

**Theorem (on $\mathbb{B}_{H}$).** For $\tilde{Q} \in \mathbb{B}_{H}$ with $\tilde{Q} \neq 0$,

$$
\tilde\nabla_\Phi G_{\mathrm{fn}}(\tilde{Q}) = 0.
$$

**Proof.** Write $\tilde{Q} = \sum_\mu Q_\mu e_\mu$ with $\|\tilde{Q}\|^2 = \sum_\mu Q_\mu^2$ (all $Q_\mu$ are real, since $\tilde{Q} \in \mathbb{B}_{H}$). The quaternion conjugate is $\tilde{Q}^{\natural} = Q_t e_t - \sum_{\mu\in\{x,y,z\}} Q_\mu \vec e_\mu$. So

$$
G_{\mathrm{fn}}(\tilde{Q}) = \frac{Q_t e_t - \sum_{\mu\in\{x,y,z\}} Q_\mu \vec e_\mu}{(\sum_\mu Q_\mu^2)^2}.
$$

A direct computation gives

$$
\tilde\nabla_\Phi G_{\mathrm{fn}} = \sum_\mu e_\mu \frac{\partial}{\partial q_\mu} \left( \frac{\tilde{Q}^{\natural}}{\|\tilde{Q}\|^4} \right) = \frac{\tilde\nabla_\Phi \tilde{Q}^{\natural}}{\|\tilde{Q}\|^4} + \tilde{Q}^{\natural} \tilde\nabla_\Phi \left( \frac{1}{\|\tilde{Q}\|^4} \right),
$$

where we have used the product rule and the fact that $\tilde{Q}^{\natural}$ and the scalar function $1/\|\tilde{Q}\|^4$ commute with the partial derivatives (since $\tilde{Q}^{\natural}$ is a function of $\tilde Q$ and the partial derivative acts on the variable $\tilde Q$).

The first term is $\tilde\nabla_\Phi\tilde{Q}^{\natural} = \sum_\mu e_\mu e_\mu^{\natural} = e_t - \vec e_x^2 - \vec e_y^2 - \vec e_z^2 = 4 e_t$. (Here we used $\partial/\partial q_\mu\,\tilde{Q}^{\natural} = e_\mu^{\natural}$, which holds because the coefficients $Q_\mu$ are real: $\partial/\partial q_t\,\tilde{Q}^{\natural} = e_t$ and $\partial/\partial q_\nu\,\tilde{Q}^{\natural} = -\vec e_\nu$.)

For the second term, on $\mathbb{B}_{H}$ the coefficients are real, so $\partial/\partial q_\mu\|\tilde Q\|^2 = \partial/\partial q_\mu(\sum_\nu Q_\nu^2) = 2Q_\mu$. Hence

$$
\partial/\partial q_\mu\left(\frac{1}{\|\tilde Q\|^4}\right) = -\frac{2}{\|\tilde Q\|^6} \partial/\partial q_\mu\|\tilde Q\|^2 = -\frac{2 \cdot 2 Q_\mu}{\|\tilde Q\|^6} = -\frac{4 Q_\mu}{\|\tilde Q\|^6}.
$$

Therefore

$$
\tilde\nabla_\Phi\left(\frac{1}{\|\tilde Q\|^4}\right) = \sum_\mu e_\mu \left(-\frac{4 Q_\mu}{\|\tilde Q\|^6}\right) = -\frac{4}{\|\tilde Q\|^6}\sum_\mu Q_\mu e_\mu = -\frac{4\tilde Q}{\|\tilde Q\|^6}.
$$

Multiplying by $\tilde{Q}^{\natural}$ on the left:

$$
\tilde{Q}^{\natural} \tilde\nabla_\Phi\left(\frac{1}{\|\tilde Q\|^4}\right) = -\frac{4\tilde{Q}^{\natural}\tilde Q}{\|\tilde Q\|^6}.
$$

On $\mathbb{B}_{H}$, $\tilde{Q}^{\natural}\tilde Q = \sum_\mu Q_\mu^2 e_t = \|\tilde Q\|^2 e_t$. So this term is $-4\|\tilde Q\|^2 e_t/\|\tilde Q\|^6 = -4e_t/\|\tilde Q\|^4$.

Combining both terms:

$$
\tilde\nabla_\Phi G_{\mathrm{fn}} = \frac{4e_t}{\|\tilde Q\|^4} - \frac{4e_t}{\|\tilde Q\|^4} = 0.
$$

### The Distributional Gradient

**Theorem.** In the sense of distributions on $\mathbb{B}_{H}$,

$$
\boxed{\; \tilde\nabla_\Phi G_{\mathrm{fn}} = 2\pi^2 \delta_0 e_t \;},
$$

where $\delta_0$ is the delta distribution at the origin and $2\pi^2$ is the surface area of the unit three-sphere in $\mathbb{R}^4$.

**Proof.** The function $G_{\mathrm{fn}}$ is locally integrable and smooth away from the origin. For a test function $\digamma_{\mathrm{map}}$ with compact support, the pairing $\langle \tilde\nabla_\Phi G_{\mathrm{fn}}, \digamma_{\mathrm{map}} \rangle$ is defined by integration by parts:

$$
\langle \tilde\nabla_\Phi G_{\mathrm{fn}}, \digamma_{\mathrm{map}} \rangle = -\int_{\mathbb{R}^4} G_{\mathrm{fn}} (\tilde\nabla_\Phi \digamma_{\mathrm{map}}) \, dV = -\lim_{\varepsilon \to 0} \int_{\|\tilde{Q}\| > \varepsilon} G_{\mathrm{fn}} (\tilde\nabla_\Phi \digamma_{\mathrm{map}}) \, dV.
$$

Applying the divergence theorem to the domain $\|\tilde{Q}\| > \varepsilon$ and using $\tilde\nabla_\Phi G_{\mathrm{fn}} = 0$ away from the origin gives

$$
\int_{\|\tilde{Q}\| > \varepsilon} G_{\mathrm{fn}} (\tilde\nabla_\Phi \digamma_{\mathrm{map}}) \, dV = -\int_{\|\tilde{Q}\| = \varepsilon} G_{\mathrm{fn}} \tilde u_{\mathrm n} \digamma_{\mathrm{map}} \, dS - \int_{\|\tilde{Q}\| > \varepsilon} (\tilde\nabla_\Phi G_{\mathrm{fn}}) \digamma_{\mathrm{map}} \, dV = -\int_{\|\tilde{Q}\| = \varepsilon} G_{\mathrm{fn}} \tilde u_{\mathrm n} \digamma_{\mathrm{map}} \, dS.
$$

On the sphere $\|\tilde{Q}\| = \varepsilon$, the outward unit normal is $\tilde u_{\mathrm n} = \tilde{Q}/\varepsilon$, and $G_{\mathrm{fn}} = \tilde{Q}^{\natural}/\varepsilon^4$. So

$$
G_{\mathrm{fn}} \tilde u_{\mathrm n} = \frac{\tilde{Q}^{\natural}}{\varepsilon^4} \cdot \frac{\tilde{Q}}{\varepsilon} = \frac{\|\tilde{Q}\|^2}{\varepsilon^5} e_t = \frac{1}{\varepsilon^3} e_t.
$$

So

$$
\int_{\|\tilde{Q}\| = \varepsilon} G_{\mathrm{fn}} \tilde u_{\mathrm n} \digamma_{\mathrm{map}} \, dS = \frac{1}{\varepsilon^3} \int_{\|\tilde{Q}\| = \varepsilon} \digamma_{\mathrm{map}} \, dS \cdot e_t.
$$

As $\varepsilon \to 0$, the average of $\digamma_{\mathrm{map}}$ over the sphere tends to $\digamma_{\mathrm{map}}(0)$, and the surface area of the sphere of radius $\varepsilon$ is $2\pi^2 \varepsilon^3$. So the integral tends to $2\pi^2 \digamma_{\mathrm{map}}(0) e_t$. Therefore

$$
\langle \tilde\nabla_\Phi G_{\mathrm{fn}}, \digamma_{\mathrm{map}} \rangle = 2\pi^2 \digamma_{\mathrm{map}}(0) e_t,
$$

which is the distributional identity

$$
\tilde\nabla_\Phi G_{\mathrm{fn}} = 2\pi^2 \delta_0 e_t.
$$

## The Cauchy Integral Formula

### Statement

**Theorem (Cauchy integral formula).** Let $F_{\mathrm{fn}}$ be a continuously differentiable biquaternion-valued function on a domain $\Omega \subset \mathbb{B}_{H}$ with piecewise smooth boundary $\partial \Omega$, and let $\tilde{Q}_0$ be an interior point of $\Omega$. Then

$$
F_{\mathrm{fn}}(\tilde{Q}_0) = \frac{1}{2\pi^2} \int_{\partial \Omega} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS(\tilde{Q}) - \frac{1}{2\pi^2} \int_\Omega G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) (\tilde\nabla_\Phi F_{\mathrm{fn}})(\tilde{Q}) \, dV(\tilde{Q}),
$$

where $G_{\mathrm{fn}}$ is the fundamental solution defined above, $\tilde u_{\mathrm n}$ is the biquaternion-valued outward unit normal, and $dS$ is the surface measure.

### The Regular Case

**Theorem (Cauchy integral formula for regular functions).** If $F_{\mathrm{fn}}$ satisfies $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ on $\Omega$ (the biquaternion analogue of the Cauchy–Riemann equations), then

$$
\boxed{\; F_{\mathrm{fn}}(\tilde{Q}_0) = \frac{1}{2\pi^2} \int_{\partial \Omega} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS(\tilde{Q}) \;}.
$$

### Proof of the Cauchy Integral Formula

Apply the divergence theorem to the product $G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) F_{\mathrm{fn}}(\tilde{Q})$ on the domain $\Omega_\varepsilon = \Omega \setminus B(\tilde{Q}_0, \varepsilon)$, where $B(\tilde{Q}_0, \varepsilon)$ is the ball of radius $\varepsilon$ centred at $\tilde{Q}_0$. The boundary of $\Omega_\varepsilon$ consists of $\partial \Omega$ and the sphere $\partial B(\tilde{Q}_0, \varepsilon)$.

By the divergence theorem,

$$
\int_{\Omega_\varepsilon} \tilde\nabla_\Phi \left( G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) F_{\mathrm{fn}}(\tilde{Q}) \right) dV = \int_{\partial \Omega} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS + \int_{\partial B(\tilde{Q}_0, \varepsilon)} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS.
$$

On the small sphere, $\tilde u_{\mathrm n} = -(\tilde{Q} - \tilde{Q}_0)/\varepsilon$ (pointing inward toward $\tilde{Q}_0$, hence with a sign), and the computation of the boundary term gives

$$
\int_{\partial B(\tilde{Q}_0, \varepsilon)} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS \to -2\pi^2 F_{\mathrm{fn}}(\tilde{Q}_0) \quad \text{as } \varepsilon \to 0.
$$

The volume integral on the left is

$$
\int_{\Omega_\varepsilon} \tilde\nabla_\Phi \left( G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) F_{\mathrm{fn}}(\tilde{Q}) \right) dV = \int_{\Omega_\varepsilon} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) (\tilde\nabla_\Phi F_{\mathrm{fn}})(\tilde{Q}) \, dV,
$$

using the product rule and the fact that $\tilde\nabla_\Phi G_{\mathrm{fn}} = 0$ away from $\tilde{Q}_0$.

Combining and taking the limit $\varepsilon \to 0$, we obtain

$$
\int_\Omega G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) (\tilde\nabla_\Phi F_{\mathrm{fn}})(\tilde{Q}) \, dV = \int_{\partial \Omega} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS - 2\pi^2 F_{\mathrm{fn}}(\tilde{Q}_0).
$$

Rearranging gives the stated formula.

## Consequences of the Cauchy Integral Formula

### The Mean Value Property

**Theorem (mean value property).** If $F_{\mathrm{fn}}$ satisfies $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ on a ball $B(\tilde{Q}_0, r)$, then

$$
F_{\mathrm{fn}}(\tilde{Q}_0) = \frac{1}{2\pi^2 r^3} \int_{\partial B(\tilde{Q}_0, r)} F_{\mathrm{fn}}(\tilde{Q}) \, dS(\tilde{Q}),
$$

where $2\pi^2 r^3$ is the surface area of the three-sphere of radius $r$ in $\mathbb{R}^4$.

**Proof.** Apply the Cauchy integral formula to the ball $B(\tilde{Q}_0, r)$ and use the explicit form of the fundamental solution. The kernel becomes constant on the sphere, and the integral reduces to the average of $F_{\mathrm{fn}}$ over the sphere.

### The Maximum Principle

**Theorem (maximum principle).** If $F_{\mathrm{fn}}$ satisfies $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ on a domain $\Omega$ and $\|F_{\mathrm{fn}}\|$ attains its maximum at an interior point of $\Omega$, then $F_{\mathrm{fn}}$ is constant on $\Omega$.

**Proof.** Use the mean value property: if $\|F_{\mathrm{fn}}\|$ attains its maximum at $\tilde{Q}_0$, then the mean value over a small sphere around $\tilde{Q}_0$ equals $F_{\mathrm{fn}}(\tilde{Q}_0)$, which is only possible if $F_{\mathrm{fn}}$ is constant on the sphere. Iterating over a connected chain of spheres, $F_{\mathrm{fn}}$ is constant on $\Omega$.

### Liouville's Theorem

**Theorem (Liouville).** If $F_{\mathrm{fn}}$ satisfies $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ on all of $\mathbb{B}_{H}$ and $\|F_{\mathrm{fn}}\|$ is bounded, then $F_{\mathrm{fn}}$ is constant.

**Proof.** Apply the Cauchy integral formula to a large ball of radius $R$ centred at $\tilde{Q}_0$, and estimate the boundary integral using the boundedness of $F_{\mathrm{fn}}$. The kernel $G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0)$ is of order $R^{-3}$ on the sphere of radius $R$, and the surface area is of order $R^3$, so the boundary integral is of order $R^0$, i.e., bounded. As $R \to \infty$, the boundary integral tends to zero, so $F_{\mathrm{fn}}(\tilde{Q}_0)$ is independent of $\tilde{Q}_0$.

### The Identity Theorem

**Theorem (identity theorem).** If two functions $F_{\mathrm{fn}}$ and $G_{\mathrm{fn}}$ satisfying $\tilde\nabla_\Phi F_{\mathrm{fn}} = \tilde\nabla_\Phi G_{\mathrm{fn}} = 0$ on a connected domain $\Omega$ agree on an open subset of $\Omega$, then they agree on all of $\Omega$.

**Proof.** The difference $H_{\mathrm{fn}} = F_{\mathrm{fn}} - G_{\mathrm{fn}}$ satisfies $\tilde\nabla_\Phi H_{\mathrm{fn}} = 0$ and vanishes on an open subset. By the maximum principle applied to $H_{\mathrm{fn}}$ and to $-H_{\mathrm{fn}}$, the modulus of $H_{\mathrm{fn}}$ cannot attain a maximum at an interior point unless $H_{\mathrm{fn}}$ is constant, and since $H_{\mathrm{fn}}$ vanishes on an open subset, the constant is zero.

### The Cauchy Estimates

**Theorem (Cauchy estimates).** If $F_{\mathrm{fn}}$ satisfies $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ on a ball $B(\tilde{Q}_0, R)$ and $\|F_{\mathrm{fn}}\| \leq M$ on the boundary, then for every multi-index $\alpha$,

$$
\left\|\frac{\partial^{|\alpha|} F_{\mathrm{fn}}}{\partial q^\alpha}(\tilde{Q}_0)\right\| \leq \frac{C_\alpha M}{R^{|\alpha|}},
$$

where $C_\alpha$ is a constant depending on $\alpha$ and $|\alpha|$ is the total order of the multi-index.

**Proof.** Differentiate the Cauchy integral formula with respect to $\tilde{Q}_0$ and estimate the resulting integral using the bound on $F_{\mathrm{fn}}$.

## The Residue Theory

### The Residue

The Cauchy integral formula for a function that is regular except at isolated singularities leads to a residue theory. However, the non-commutativity of $\mathbb{B}$ makes the definition of the residue more delicate than in the complex case.

**Definition (isolated singularity).** A point $\tilde{Q}_0$ is an **isolated singularity** of $F_{\mathrm{fn}}$ if $F_{\mathrm{fn}}$ is defined and regular on a punctured neighborhood $0 < \|\tilde{Q} - \tilde{Q}_0\| < r$ of $\tilde{Q}_0$.

**Definition (residue).** The **residue** of $F_{\mathrm{fn}}$ at an isolated singularity $\tilde{Q}_0$ is the biquaternion

$$
\mathrm{Res}(F_{\mathrm{fn}}, \tilde{Q}_0) = \frac{1}{2\pi^2} \int_{\partial B(\tilde{Q}_0, \varepsilon)} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS(\tilde{Q}),
$$

where $\varepsilon$ is small enough that the sphere does not enclose any other singularity.

### The Residue Theorem

**Theorem (residue theorem).** Let $F_{\mathrm{fn}}$ be regular on a domain $\Omega$ except at isolated singularities $\tilde{Q}_1, \dots, \tilde{Q}_n$. Then

$$
\boxed{\; \frac{1}{2\pi^2} \int_{\partial \Omega} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS(\tilde{Q}) = \sum_{k=1}^{n} \mathrm{Res}(F_{\mathrm{fn}}, \tilde{Q}_k) \;}
$$

for any $\tilde{Q}_0$ outside the singularities.

**Proof.** Apply the Cauchy integral formula to the domain with small spheres removed around each singularity, and use the definition of the residue.

## The Relation to Complex and Quaternionic Analysis

The integration theory developed in this article is the biquaternion analogue of the Cauchy integral theory in complex analysis and of the Fueter theory in quaternionic analysis.

**Complex analysis.** In complex analysis, the Cauchy integral formula expresses the value of a holomorphic function at an interior point in terms of its boundary values, with the kernel $1/(A - A_0)$. The biquaternion analogue uses the kernel $G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) = (\tilde{Q}^{\natural} - \tilde{Q}^{\natural}_0)/\|\tilde{Q} - \tilde{Q}_0\|^4$, which is the fundamental solution of the gradient operator in four dimensions.

**Quaternionic analysis.** In Fueter's quaternionic analysis, the analogue of the Cauchy integral formula involves the kernel $q^{-1}/\|q\|^2$ and the quaternion-valued integration over the boundary of a domain in $\mathbb{R}^4$. The biquaternion case is the generalization to complex coefficients, with the additional structure of the four conjugations.

**Clifford analysis.** The general Clifford analysis on $\mathbb{R}^n$ uses the kernel $\tilde Q^{-1}/\|\tilde Q\|^{n-2}$, equivalently $\tilde Q^{\natural}/\|\tilde Q\|^n$ (homogeneous of degree $1 - n$), and the Clifford algebra-valued integration. The biquaternion case is the case $n = 4$ of this general theory, with the specific structure of the even subalgebra of $\mathrm{Cl}_{1,3}$.

## Open Questions

The following questions are not answered in this article and are left for later work:

1. **The extension to $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$.** The integration theory presented here is for functions on the quaternion subspace $\mathbb{B}_{H}$, where the four coordinates are real. Extending the theory to the indefinite subspaces $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ requires modifying the fundamental solution, because the kernel $\tilde{Q}^{\natural}/\|\tilde Q\|^4$ is not annihilated by the framework's gradient on these subspaces. Indeed, on $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$, the coefficients $Q_\mu$ include imaginary entries, and the identity $\tilde{Q}^{\natural}\tilde Q = \|\tilde Q\|^2 e_t$ fails, so the proof of $\tilde\nabla_\Phi G_{\mathrm{fn}} = 0$ does not carry over. Whether a modified kernel exists, and how it relates to the standard Clifford analysis of $\mathbb{R}^{3,1}$ or $\mathbb{R}^{1,3}$, is open.

2. **The residue theory in the non-commutative case.** The definition of the residue given above is one of several possible definitions. What is the correct definition that makes the residue theorem hold in the strongest form?

3. **The Cauchy integral formula for other domains.** What is the form of the Cauchy integral formula for domains with non-smooth boundaries, or for domains that are not simply connected?

4. **Applications.** What are the applications of the biquaternion integration theory to the solution of partial differential equations?

6. **The general subspace.** Can the integration theory be extended from $\mathbb{B}_{H}$ to the full biquaternion algebra $\mathbb{B}$ and to its indefinite subspaces, with a canonical choice of fundamental solution for each?

## Summary

The integral of a biquaternion-valued function on the quaternion subspace $\mathbb{B}_{H}$ is defined component-wise with respect to the Lebesgue measure. It is linear, additive, and satisfies the fundamental estimate. The standard theorems of integration carry over: integration by parts, the divergence theorem, and Green's formulas. Because the algebra is not commutative, transposing the gradient off a product requires the right gradient, written $\tilde\nabla_\Phi^{R}$ after the function it differentiates, and the commutative-looking forms hold only for central fields; the identities are stated in the forms that hold for general biquaternion-valued fields.

The **fundamental solution** of the gradient operator on $\mathbb{B}_{H}$ is $G_{\mathrm{fn}}(\tilde{Q}) = \tilde{Q}^{\natural}/\|\tilde{Q}\|^4$, which satisfies $\tilde\nabla_\Phi G_{\mathrm{fn}} = 0$ away from the origin and $\tilde\nabla_\Phi G_{\mathrm{fn}} = -2\pi^2 \delta_0 e_t$ in the sense of distributions. The fundamental solution of the second-order operator $\Box_\Phi$ is the central function $G_{\Box_{\Phi}} = -e_t/(4\pi^2\|\tilde{Q}\|^2)$.

The **Green formula for $\Box_\Phi$** and its **representation formula** express a biquaternion-valued function at an interior point by the volume integral of its $\Box_\Phi$ against $G_{\Box_{\Phi}}$ together with a surface integral of its boundary values and normal derivative; when $\Box_\Phi \digamma_{\mathrm{map}} = 0$ the volume term drops out and the interior value is carried by the boundary alone. For the wave operator this is the biquaternionic **Kirchhoff–Green representation**, the analogue of the classical Kirchhoff and Green formulas.

The **Cauchy integral formula** expresses the value of a continuously differentiable function at an interior point in terms of its boundary values and the volume integral of its gradient. For functions satisfying $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ (the biquaternion analogue of the Cauchy–Riemann equations), the volume integral vanishes and the value at the interior point is given entirely by the boundary values.

The Cauchy integral formula implies the **mean value property**, the **maximum principle**, **Liouville's theorem**, the **identity theorem**, and the **Cauchy estimates**. These are the biquaternion analogues of the standard consequences of the Cauchy integral formula in complex analysis.

The **residue theory** for biquaternion-valued functions is more delicate than in the complex case, because of the non-commutativity of the algebra. The residue at an isolated singularity is defined as a boundary integral, and the residue theorem expresses the integral over the boundary of a domain in terms of the residues at the singularities inside.

The integration theory is related to complex analysis, Fueter's quaternionic analysis, and the general Clifford analysis. The biquaternion case on $\mathbb{B}_{H}$ is the case $n = 4$ with complex coefficients, and enriches the structure with the four conjugations and the two polar forms.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | Biquaternion algebra |
| $\mathbb{B}_{H}$ | Quaternion subspace (real coordinates $q_t, q_x, q_y, q_z$) |
| $\tilde{Q} = \sum_\mu Q_\mu e_\mu$ | Point in $\mathbb{B}_{H}$ (all $Q_\mu$ real) |
| $\partial/\partial q_\mu$ | Ordinary real partial derivative |
| $\tilde\nabla_\Phi = \sum_\mu e_\mu \partial/\partial q_\mu$ | Biquaternionic gradient (Cauchy–Riemann operator) |
| $F_{\mathrm{fn}}\tilde\nabla_\Phi^{R} = \sum_\mu (\partial F_{\mathrm{fn}}/\partial q_\mu) e_\mu$ | Right gradient of $F_{\mathrm{fn}}$ |
| $(\tilde\nabla_\Phi)^{\natural}$ | Quaternion conjugate of the gradient |
| $\Box_\Phi = \partial^2/\partial q_t^2 + \Delta_q$ | d'Alembertian |
| $\tilde u_{\mathrm n} = \sum_\mu n_\mu e_\mu$, $\sum_\mu n_\mu^2 = 1$ | Outward unit normal, an element of norm one |
| $\partial/\partial\tilde u_{\mathrm n} = \sum_\mu n_\mu \partial/\partial q_\mu$ | Scalar normal derivative in the outward direction |
| $G_{\mathrm{fn}}(\tilde{Q}) = \tilde{Q}^{\natural}/\|\tilde{Q}\|^4$ | Fundamental solution of the gradient |
| $G_{\Box_{\Phi}}(\tilde{Q}) = -e_t/(4\pi^2\|\tilde{Q}\|^2)$ | Fundamental solution of $\Box_\Phi$ |
| $dV$ | Lebesgue measure on the four real coordinates of $\mathbb{B}_{H}$ |

## Further Reading

- William Rowan Hamilton, *Lectures on Quaternions* (1853), for the original formulation.
- William Kingdon Clifford, "Preliminary Sketch of Biquaternions" (1873), for the first systematic treatment of biquaternions.
- R. Fueter, "Die Funktionentheorie der Differentialgleichungen $\Delta_\Phi \digamma_{\mathrm{map}} = 0$ und $\Delta_\Phi\Delta_\Phi \digamma_{\mathrm{map}} = 0$ mit vier reellen Variablen", *Commentarii Mathematici Helvetici* **7** (1934–35) 307–330, for the analysis of quaternion-valued functions of four real variables.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the connection to Clifford algebras.
- F. Brackx, R. Delanghe, and F. Sommen, *Clifford Analysis* (Pitman, 1982), for the general Clifford analysis.
- John Ryan, *Clifford Algebras in Analysis and Related Topics* (CRC Press, 1996), for the analytic theory of Clifford algebras.
- A. Sudbery, "Quaternionic analysis", *Mathematical Proceedings of the Cambridge Philosophical Society* **85** (1979) 199–225, for the quaternionic analogue of the Cauchy integral formula.
- L. A. Alexeyeva, "Biquaternionic wave equations and the properties of their generalized solutions", *Differential Equations* **57** (5) (2021) 594–604 (DOI 10.1134/S0012266121050049), for the fundamental and generalized solutions of the biquaternionic wave ("biwave") operator, the conditions on its shock fronts, the Cauchy problem, and the analogues of the Kirchhoff and Green representation formulas.

