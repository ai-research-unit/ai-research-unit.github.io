
# __Split-Biquaternion Integration__

## Introduction

This article introduces the integration theory of split-biquaternion-valued functions. It follows the article on split biquaternion analysis, which defined limits, continuity, and the differential operators on a four-dimensional real subspace $V \subset \mathbb{B}_{\mathrm{spl}}$. The goal here is to define the integral of a split-biquaternion-valued function, establish the standard properties, and derive the integral formulas that are the counterparts of the Cauchy integral formula and its consequences.

The treatment is purely mathematical. The independent variables are four real variables. They are the coordinates of $\mathbb{R}^4$, and they are independent of any physical interpretation. The split complex structure of the coefficients and the non-commutative structure of the quaternion units are the only algebraic ingredients.

Every claim is either proved or stated as a definition. Where a computation is long, all steps are shown.

The split biquaternion algebra $\mathbb{B}_{\mathrm{spl}}$, its conjugations, its four fixed-point subspaces, the Euclidean norm, the split-biquaternion gradient $\tilde\nabla_\Phi$, the quaternion conjugate $(\tilde\nabla_\Phi)^{\natural}$, the d'Alembertian $\Box_\Phi$, the square $\tilde\nabla_\Phi^2$, and the convective derivative $\tilde{D}$ are assumed from the preceding articles.

The idempotents of the split complex algebra are $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j)$ and $\tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$. The idempotent decomposition of a split biquaternion is

$$
\tilde{Q} = \tilde{Q}_+ \tilde\Pi_{\mathrm{id},++} + \tilde{Q}_- \tilde\Pi_{\mathrm{id},--},
$$

with $\tilde{Q}_+ = \tilde{Q} \tilde\Pi_{\mathrm{id},++} \in \mathbb{H},\quad \tilde{Q}_- = \tilde{Q} \tilde\Pi_{\mathrm{id},--} \in \mathbb{H}$ ordinary quaternions.

## The Integral of a Split-Biquaternion-Valued Function

### Definition

Let $V$ be a four-dimensional real subspace of $\mathbb{B}_{\mathrm{spl}}$, with coordinates $Q_t, Q_x, Q_y, Q_z$. Let $F_{\mathrm{fn}} : V \to \mathbb{B}_{\mathrm{spl}}$ be a split-biquaternion-valued function, written in components as

$$
F_{\mathrm{fn}}(\tilde{Q}) = \sum_{\mu\in\{t,x,y,z\}} F_\mu(Q_t, Q_x, Q_y, Q_z) e_\mu, \qquad F_\mu \in \mathbb{C}_{\mathrm{spl}}.
$$

Let $\Omega \subset V$ be a domain. The **integral** of $F_{\mathrm{fn}}$ over $\Omega$ is

$$
\int_\Omega F_{\mathrm{fn}} \, dV = \sum_{\mu\in\{t,x,y,z\}} \left(\int_\Omega F_\mu \, dV\right) e_\mu,
$$

where each $F_\mu$ is a split-complex-valued function on $\Omega$. Writing $F_\mu = u_\mu + j v_\mu$ with $u_\mu, v_\mu \in \mathbb{R}$, the integral is

$$
\int_\Omega F_\mu \, dV = \left(\int_\Omega u_\mu \, dV\right) + j \left(\int_\Omega v_\mu \, dV\right),
$$

where each of the eight real-valued integrals is the ordinary Lebesgue integral with respect to the Lebesgue measure on $V \cong \mathbb{R}^4$.

The integral is defined component-wise. It exists whenever each of the eight real-valued functions is integrable over $\Omega$.

### Linearity

**Theorem (linearity).** For any $\alpha, \beta \in \mathbb{C}_{\mathrm{spl}}$ and integrable functions $F_{\mathrm{fn}}, G_{\mathrm{fn}}$,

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

**Proof.** For each of the eight real components,

$$
\left| \int_\Omega u_\mu \, dV \right| \leq \int_\Omega |u_\mu| \, dV \leq \int_\Omega \|F_{\mathrm{fn}}\| \, dV \leq M \cdot \mathrm{vol}(\Omega),
$$

and similarly for $v_\mu$. So each component is bounded by $M \cdot \mathrm{vol}(\Omega)$, and the Euclidean norm, which is equivalent to the maximum of the absolute values of the eight components, is bounded by the same constant.

### Integrability

**Theorem (integrability).** If $F_{\mathrm{fn}}$ is continuous on a compact domain $\Omega$, then $F_{\mathrm{fn}}$ is integrable over $\Omega$.

**Proof.** A continuous real-valued function on a compact subset of $\mathbb{R}^4$ is bounded and Lebesgue-integrable. Applying this to each of the eight real components and using the component-wise definition gives the result.

**Theorem (absolute integrability).** If $\|F_{\mathrm{fn}}\|$ is integrable over $\Omega$, then $F_{\mathrm{fn}}$ is integrable over $\Omega$.

**Proof.** Since $|u_\mu| \leq \|F_{\mathrm{fn}}\|$ and $|v_\mu| \leq \|F_{\mathrm{fn}}\|$ for each $\mu$, the integrability of $\|F_{\mathrm{fn}}\|$ implies the integrability of each component.

### The Integral in the Idempotent Basis

Because the split biquaternion algebra is the direct sum of two copies of the quaternion algebra, the integral can be computed in the idempotent basis. Writing $F_{\mathrm{fn}} = F_{\mathrm{fn},+} \tilde\Pi_{\mathrm{id},++} + F_{\mathrm{fn},-} \tilde\Pi_{\mathrm{id},--}$ with $F_{\mathrm{fn},\pm} \in \mathbb{H}$,

$$
\int_\Omega F_{\mathrm{fn}} \, dV = \left(\int_\Omega F_{\mathrm{fn},+} \, dV\right) \tilde\Pi_{\mathrm{id},++} + \left(\int_\Omega F_{\mathrm{fn},-} \, dV\right) \tilde\Pi_{\mathrm{id},--},
$$

where each of the two integrals is the quaternion-valued integral of the corresponding component. So the integration of split-biquaternion-valued functions reduces to the integration of two quaternion-valued functions, one for each idempotent component.

This is the same reduction as for the differential operators: the split biquaternion analysis is the quaternion analysis applied to each of the two components separately.

## Integration by Parts

### The Scalar Case

**Theorem (integration by parts).** Let $\digamma_{\mathrm{map}}$ be a scalar function and $F_{\mathrm{fn}}$ a split-biquaternion-valued function, both continuously differentiable on a domain $\Omega$ with piecewise smooth boundary $\partial \Omega$. Then for each $\mu$,

$$
\int_\Omega (\partial/\partial q_\mu \digamma_{\mathrm{map}}) F_{\mathrm{fn}} \, dV = \int_{\partial \Omega} \digamma_{\mathrm{map}} F_{\mathrm{fn}} \, n_\mu \, dS - \int_\Omega \digamma_{\mathrm{map}} (\partial/\partial q_\mu F_{\mathrm{fn}}) \, dV,
$$

where $n_\mu$ is the $\mu$-th component of the outward unit normal on $\partial \Omega$ and $dS$ is the surface measure.

**Proof.** This is the standard integration by parts formula in $\mathbb{R}^4$, applied to the scalar function $\digamma_{\mathrm{map}}$ and each of the eight real components of $F_{\mathrm{fn}}$. Summing over the components gives the result.

### The Vector Case

**Theorem (integration by parts for the gradient).** Let $F_{\mathrm{fn}}$ and $G_{\mathrm{fn}}$ be continuously differentiable split-biquaternion-valued functions on $\Omega$ with piecewise smooth boundary $\partial \Omega$, and write

$$
F_{\mathrm{fn}}\tilde\nabla_\Phi^{R} = \sum_{\mu\in\{t,x,y,z\}} (\partial/\partial q_\mu F_{\mathrm{fn}}) e_\mu
$$

for the **right gradient** of $F_{\mathrm{fn}}$. Then

$$
\int_\Omega F_{\mathrm{fn}} (\tilde\nabla_\Phi G_{\mathrm{fn}}) \, dV = \int_{\partial \Omega} F_{\mathrm{fn}} \tilde u_{\mathrm n} G_{\mathrm{fn}} \, dS - \int_\Omega (F_{\mathrm{fn}}\tilde\nabla_\Phi^{R}) G_{\mathrm{fn}} \, dV,
$$

and equivalently

$$
\int_\Omega (\tilde\nabla_\Phi F_{\mathrm{fn}}) G_{\mathrm{fn}} \, dV = \int_{\partial \Omega} \tilde u_{\mathrm n} F_{\mathrm{fn}} G_{\mathrm{fn}} \, dS - \int_\Omega \sum_{\mu\in\{t,x,y,z\}} e_\mu F_{\mathrm{fn}} (\partial/\partial q_\mu G_{\mathrm{fn}}) \, dV,
$$

where $\tilde u_{\mathrm n} = \sum_\mu n_\mu e_\mu$ is the split-biquaternion-valued outward unit normal.

**Proof.** The Leibniz rule for the gradient gives $\tilde\nabla_\Phi(F_{\mathrm{fn}}G_{\mathrm{fn}}) = (\tilde\nabla_\Phi F_{\mathrm{fn}})G_{\mathrm{fn}} + \sum_\mu e_\mu F_{\mathrm{fn}}\,\partial/\partial q_\mu G_{\mathrm{fn}}$, and the divergence theorem applied to the product $F_{\mathrm{fn}}G_{\mathrm{fn}}$ gives the second display. For the first display, apply the ordinary divergence theorem in $\mathbb{R}^4$ to the field with components $F_{\mathrm{fn}} e_\mu G_{\mathrm{fn}}$ and sum over $\mu$.

**Remark (the non-commutative correction).** The transposition that moves the derivative off $G_{\mathrm{fn}}$ while leaving $F_{\mathrm{fn}}(\tilde\nabla_\Phi G_{\mathrm{fn}})$ in the volume term is **false for a non-central** $F_{\mathrm{fn}}$: the Leibniz term $\sum_\mu e_\mu F_{\mathrm{fn}}\,\partial/\partial q_\mu G_{\mathrm{fn}}$ equals $F_{\mathrm{fn}}(\tilde\nabla_\Phi G_{\mathrm{fn}})$ only when $F_{\mathrm{fn}}$ commutes with every invertible $e_\mu$. The right gradient $\tilde\nabla_\Phi^{R}$ is the transposition that removes the restriction.

## The Divergence Theorem

**Theorem (divergence theorem).** Let $F_{\mathrm{fn}}$ be a continuously differentiable split-biquaternion-valued function on a domain $\Omega$ with piecewise smooth boundary $\partial \Omega$. Then

$$
\boxed{\;
\int_\Omega \tilde\nabla_\Phi F_{\mathrm{fn}} \, dV = \int_{\partial \Omega} \tilde u_{\mathrm n} F_{\mathrm{fn}} \, dS
\;},
$$

where $\tilde u_{\mathrm n} = \sum_{\mu\in\{t,x,y,z\}} n_\mu e_\mu$ is the split-biquaternion-valued outward unit normal.

**Proof.** The gradient $\tilde\nabla_\Phi F_{\mathrm{fn}}$ is a split-biquaternion-valued function with components

$$
(\tilde\nabla_\Phi F_{\mathrm{fn}})_\nu = \sum_{\mu\in\{t,x,y,z\}} (\partial/\partial q_\mu F_\nu) e_\mu e_\nu.
$$

Integrating each component over $\Omega$ and applying the ordinary divergence theorem in $\mathbb{R}^4$ gives

$$
\int_\Omega \partial/\partial q_\mu F_\nu \, dV = \int_{\partial \Omega} F_\nu n_\mu \, dS.
$$

Multiplying by $e_\mu e_\nu$ and summing gives the result.

**Theorem (divergence theorem for the quaternion conjugate).** Under the same hypotheses,

$$
\int_\Omega (\tilde\nabla_\Phi)^{\natural} F_{\mathrm{fn}} \, dV = \int_{\partial \Omega} \tilde u_{\mathrm n}^{\natural} F_{\mathrm{fn}} \, dS,
$$

where $\tilde u_{\mathrm n}^{\natural} = n_0 e_t - \sum_{k=1}^{3} n_k \vec e_k$ is the quaternion conjugate of the outward unit normal.

**Proof.** This is the same computation as above, with the signs of the vector components reversed.

## Green's Formulas

### First Green's Formula

**Theorem (first Green's formula).** Let $F_{\mathrm{fn}}$ and $G_{\mathrm{fn}}$ be twice continuously differentiable split-biquaternion-valued functions on $\Omega$ with piecewise smooth boundary $\partial \Omega$, and let $\partial/\partial\tilde u_{\mathrm n} = \sum_\mu n_\mu \partial/\partial q_\mu$ be the scalar normal derivative. Then

$$
\boxed{\;
\int_\Omega \left[ \sum_{\mu\in\{t,x,y,z\}} (\partial/\partial q_\mu F_{\mathrm{fn}})\, ((\partial/\partial q_\mu G_{\mathrm{fn}}))^{\natural} + F_{\mathrm{fn}}\, (\Box_\Phi G_{\mathrm{fn}})^{\natural} \right] dV = \int_{\partial \Omega} F_{\mathrm{fn}}\, (\partial/\partial\tilde u_{\mathrm n} G_{\mathrm{fn}})^{\natural} \, dS
\;}.
$$

**Proof.** Apply the ordinary divergence theorem in $\mathbb{R}^4$ to the split-biquaternion-valued field with components $F_{\mathrm{fn}}\,(\partial/\partial q_\mu G_{\mathrm{fn}})^{\natural}$: it gives $\int_\Omega \partial/\partial q_\mu\,(F_{\mathrm{fn}}\,(\partial/\partial q_\mu G_{\mathrm{fn}})^{\natural})\,dV = \int_{\partial\Omega} n_\mu F_{\mathrm{fn}}\,(\partial/\partial q_\mu G_{\mathrm{fn}})^{\natural}\,dS$. The product rule expands the volume integrand as $(\partial/\partial q_\mu F_{\mathrm{fn}})\,(\partial/\partial q_\mu G_{\mathrm{fn}})^{\natural} + F_{\mathrm{fn}}\,(\partial^2/\partial q_\mu^2 G_{\mathrm{fn}})^{\natural}$, the second term because $\partial/\partial q_\mu$ is real and therefore commutes with the conjugation. Summing over $\mu$ replaces $\sum_\mu \partial^2/\partial q_\mu^2$ by $\Box_\Phi$ and $\sum_\mu n_\mu \partial/\partial q_\mu$ by $\partial/\partial\tilde u_{\mathrm n}$.

### Second Green's Formula

**Theorem (second Green's formula).** Under the same hypotheses,

$$
\boxed{\;
\int_\Omega \left[ F_{\mathrm{fn}}\, (\Box_\Phi G_{\mathrm{fn}})^{\natural} - (\Box_\Phi F_{\mathrm{fn}})\, {G_{\mathrm{fn}}}^{\natural} \right] dV = \int_{\partial \Omega} \left[ F_{\mathrm{fn}}\, (\partial/\partial\tilde u_{\mathrm n} G_{\mathrm{fn}})^{\natural} - (\partial/\partial\tilde u_{\mathrm n} F_{\mathrm{fn}})\, {G_{\mathrm{fn}}}^{\natural} \right] dS
\;}.
$$

**Proof.** For each $\mu$ the product rule gives

$$
\partial/\partial q_\mu \left[ F_{\mathrm{fn}}\, (\partial/\partial q_\mu G_{\mathrm{fn}})^{\natural} - (\partial/\partial q_\mu F_{\mathrm{fn}})\, {G_{\mathrm{fn}}}^{\natural} \right] = F_{\mathrm{fn}}\, (\partial^2/\partial q_\mu^2 G_{\mathrm{fn}})^{\natural} - (\partial^2/\partial q_\mu^2 F_{\mathrm{fn}})\, {G_{\mathrm{fn}}}^{\natural},
$$

the two mixed terms being the same product and cancelling. Summing over $\mu$ makes the left side the divergence of a split-biquaternion-valued field, whose volume integral is the stated volume integrand and whose boundary integral, by the ordinary divergence theorem and $\sum_\mu n_\mu \partial/\partial q_\mu = \partial/\partial\tilde u_{\mathrm n}$, is the stated surface term. The conjugation is inert throughout because $\partial/\partial q_\mu$ is real.

### Green's Formula for the d'Alembertian

**Theorem (Green's formula for $\Box_\Phi$).** Let $F_{\mathrm{fn}}$ and $G_{\mathrm{fn}}$ be twice continuously differentiable split-biquaternion-valued functions on $\Omega$ with piecewise smooth boundary $\partial \Omega$, and let $\partial/\partial\tilde u_{\mathrm n} = \sum_\mu n_\mu \partial/\partial q_\mu$. Then

$$
\int_\Omega \left[ (\Box_\Phi F_{\mathrm{fn}}) G_{\mathrm{fn}} - F_{\mathrm{fn}} (\Box_\Phi G_{\mathrm{fn}}) \right] dV = \int_{\partial \Omega} \left[ (\partial/\partial\tilde u_{\mathrm n} F_{\mathrm{fn}}) G_{\mathrm{fn}} - F_{\mathrm{fn}} (\partial/\partial\tilde u_{\mathrm n} G_{\mathrm{fn}}) \right] dS,
$$

where $\Box_\Phi = \partial^2/\partial Q_t^2 + \Delta_\Phi$ is the four-dimensional Laplacian.

**Proof.** For each $\mu$ the product rule gives

$$
\partial/\partial q_\mu \left[ (\partial/\partial q_\mu F_{\mathrm{fn}}) G_{\mathrm{fn}} - F_{\mathrm{fn}} (\partial/\partial q_\mu G_{\mathrm{fn}}) \right] = (\partial^2/\partial q_\mu^2 F_{\mathrm{fn}}) G_{\mathrm{fn}} - F_{\mathrm{fn}} (\partial^2/\partial q_\mu^2 G_{\mathrm{fn}}),
$$

the two mixed terms cancelling. Summing over $\mu$ makes the left side a divergence whose volume integral is the stated volume integrand, and whose boundary integral, by the ordinary divergence theorem and $\sum_\mu n_\mu \partial/\partial q_\mu = \partial/\partial\tilde u_{\mathrm n}$, is the stated surface term. This is the conjugate pairing of the second Green formula above, i.e. the second Green formula with $G_{\mathrm{fn}}$ replaced by ${G_{\mathrm{fn}}}^{\natural}$ up to the sign of both sides.

## The Fundamental Solution

### Definition

The **fundamental solution** of the gradient operator $\tilde\nabla_\Phi$ is the split-biquaternion-valued function

$$
G_{\mathrm{fn}}(\tilde{Q}) = \frac{\tilde{Q}^{\natural}}{\|\tilde{Q}\|^4},
$$

where $\tilde{Q}^{\natural}$ is the quaternion conjugate of $\tilde{Q}$ and $\|\tilde{Q}\|^4 = (\|\tilde{Q}\|^2)^2$ is the fourth power of the Euclidean norm.

The function $G_{\mathrm{fn}}$ is defined for $\tilde{Q} \neq 0$. It is homogeneous of degree $-3$: $G_{\mathrm{fn}}(\lambda \tilde{Q}) = \lambda^{-3} G_{\mathrm{fn}}(\tilde{Q})$ for $\lambda > 0$.

The formula is identical to the biquaternion case. The reason is that the fundamental solution depends only on the Euclidean structure of the underlying real vector space $\mathbb{R}^4$ and on the quaternion conjugate, not on the sign of the extra unit.

### The Gradient of the Fundamental Solution

**Theorem.** For $\tilde{Q} \neq 0$,

$$
\tilde\nabla_\Phi G_{\mathrm{fn}}(\tilde{Q}) = 0.
$$

**Proof.** Write $\tilde{Q} = \sum_\mu Q_\mu e_\mu$ and $\|\tilde{Q}\|^2 = \sum_\mu Q_\mu^2$. The quaternion conjugate is $\tilde{Q}^{\natural} = Q_t e_t - \sum_k Q_k \vec e_k$. So

$$
G_{\mathrm{fn}}(\tilde{Q}) = \frac{Q_t e_t - \sum_k Q_k \vec e_k}{(\sum_\mu Q_\mu^2)^2}.
$$

A direct computation gives

$$
\tilde\nabla_\Phi G_{\mathrm{fn}} = \sum_\mu e_\mu \partial/\partial q_\mu \left( \frac{\tilde{Q}^{\natural}}{\|\tilde{Q}\|^4} \right) = \frac{\tilde\nabla_\Phi \tilde{Q}^{\natural}}{\|\tilde{Q}\|^4} + \tilde{Q}^{\natural} \tilde\nabla_\Phi \left( \frac{1}{\|\tilde{Q}\|^4} \right).
$$

The first term is $\sum_\mu e_\mu \partial/\partial q_\mu \tilde{Q}^{\natural} = \sum_\mu e_\mu e_\mu^{\natural} = e_t - \vec e_x^2 - \vec e_y^2 - \vec e_z^2 = e_t + e_t + e_t + e_t = 4 e_t$. The second term is

$$
\tilde{Q}^{\natural} \tilde\nabla_\Phi \left( \frac{1}{\|\tilde{Q}\|^4} \right) = \tilde{Q}^{\natural} \sum_\mu e_\mu \partial/\partial q_\mu \left( \frac{1}{\|\tilde{Q}\|^4} \right) = \tilde{Q}^{\natural} \sum_\mu e_\mu \left( -\frac{4 Q_\mu}{\|\tilde{Q}\|^6} \right) = -\frac{4 \tilde{Q}^{\natural} \tilde{Q}}{\|\tilde{Q}\|^6}.
$$

Since $\tilde{Q}^{\natural} \tilde{Q} = \|\tilde{Q}\|^2 e_t$, the second term is $-4 \|\tilde{Q}\|^2 / \|\tilde{Q}\|^6 \cdot e_t = -4 e_t / \|\tilde{Q}\|^4$. So the two terms cancel, and $\tilde\nabla_\Phi G_{\mathrm{fn}} = 0$.

### The Distributional Gradient

**Theorem.** In the sense of distributions,

$$
\tilde\nabla_\Phi G_{\mathrm{fn}} = 2\pi^2 \delta_0 e_t,
$$

where $\delta_0$ is the delta distribution at the origin and $2\pi^2$ is the surface area of the unit three-sphere in $\mathbb{R}^4$.

**Proof.** The function $G_{\mathrm{fn}}$ is locally integrable and smooth away from the origin. For a test function $\digamma_{\mathrm{map}}$ with compact support, the pairing $\langle \tilde\nabla_\Phi G_{\mathrm{fn}}, \digamma_{\mathrm{map}} \rangle$ is defined by integration by parts:

$$
\langle \tilde\nabla_\Phi G_{\mathrm{fn}}, \digamma_{\mathrm{map}} \rangle = -\int_{\mathbb{R}^4} G_{\mathrm{fn}} (\tilde\nabla_\Phi \digamma_{\mathrm{map}}) \, dV = -\lim_{\varepsilon \to 0} \int_{\|\tilde{Q}\| > \varepsilon} G_{\mathrm{fn}} (\tilde\nabla_\Phi \digamma_{\mathrm{map}}) \, dV.
$$

Applying the divergence theorem to the domain $\|\tilde{Q}\| > \varepsilon$ and using $\tilde\nabla_\Phi G_{\mathrm{fn}} = 0$ away from the origin gives

$$
\int_{\|\tilde{Q}\| > \varepsilon} G_{\mathrm{fn}} (\tilde\nabla_\Phi \digamma_{\mathrm{map}}) \, dV = \int_{\|\tilde{Q}\| = \varepsilon} G_{\mathrm{fn}} \tilde u_{\mathrm n} \digamma_{\mathrm{map}} \, dS - \int_{\|\tilde{Q}\| > \varepsilon} (\tilde\nabla_\Phi G_{\mathrm{fn}}) \digamma_{\mathrm{map}} \, dV = \int_{\|\tilde{Q}\| = \varepsilon} G_{\mathrm{fn}} \tilde u_{\mathrm n} \digamma_{\mathrm{map}} \, dS.
$$

On the sphere $\|\tilde{Q}\| = \varepsilon$, the outward unit normal of the region $\|\tilde{Q}\| > \varepsilon$ points away from the origin, i.e. inward across this inner sphere, so $\tilde u_{\mathrm n} = -\tilde{Q}/\varepsilon$, and $G_{\mathrm{fn}} = \tilde{Q}^{\natural}/\varepsilon^4$. So

$$
G_{\mathrm{fn}} \tilde u_{\mathrm n} = \frac{\tilde{Q}^{\natural}}{\varepsilon^4} \cdot \left(-\frac{\tilde{Q}}{\varepsilon}\right) = -\frac{\|\tilde{Q}\|^2}{\varepsilon^5} e_t = -\frac{\varepsilon^2}{\varepsilon^5} e_t = -\frac{1}{\varepsilon^3} e_t.
$$

So

$$
\int_{\|\tilde{Q}\| = \varepsilon} G_{\mathrm{fn}} \tilde u_{\mathrm n} \digamma_{\mathrm{map}} \, dS = -\frac{1}{\varepsilon^3} \int_{\|\tilde{Q}\| = \varepsilon} \digamma_{\mathrm{map}} \, dS \cdot e_t.
$$

As $\varepsilon \to 0$, the average of $\digamma_{\mathrm{map}}$ over the sphere tends to $\digamma_{\mathrm{map}}(0)$, and the surface area of the sphere of radius $\varepsilon$ is $2\pi^2 \varepsilon^3$. So the integral tends to $-2\pi^2 \digamma_{\mathrm{map}}(0) e_t$. Therefore

$$
\langle \tilde\nabla_\Phi G_{\mathrm{fn}}, \digamma_{\mathrm{map}} \rangle = 2\pi^2 \digamma_{\mathrm{map}}(0) e_t,
$$

which is the distributional identity $\tilde\nabla_\Phi G_{\mathrm{fn}} = 2\pi^2 \delta_0 e_t$, in agreement with the statement of the theorem.

## The Cauchy Integral Formula

### Statement

**Theorem (Cauchy integral formula).** Let $F_{\mathrm{fn}}$ be a continuously differentiable split-biquaternion-valued function on a domain $\Omega$ with piecewise smooth boundary $\partial \Omega$, and let $\tilde{Q}_0$ be an interior point of $\Omega$. Then

$$
F_{\mathrm{fn}}(\tilde{Q}_0) = \frac{1}{2\pi^2} \int_{\partial \Omega} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS(\tilde{Q}) - \frac{1}{2\pi^2} \int_\Omega G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) (\tilde\nabla_\Phi F_{\mathrm{fn}})(\tilde{Q}) \, dV(\tilde{Q}),
$$

where $G_{\mathrm{fn}}$ is the fundamental solution defined above, $\tilde u_{\mathrm n}$ is the split-biquaternion-valued outward unit normal, and $dS$ is the surface measure.

### The Regular Case

**Theorem (Cauchy integral formula for regular functions).** If $F_{\mathrm{fn}}$ satisfies $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ on $\Omega$ (the split biquaternion analogue of the Cauchy–Riemann equations), then

$$
F_{\mathrm{fn}}(\tilde{Q}_0) = \frac{1}{2\pi^2} \int_{\partial \Omega} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS(\tilde{Q}).
$$

### Proof of the Cauchy Integral Formula

Apply the divergence theorem to the product $G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) F_{\mathrm{fn}}(\tilde{Q})$ on the domain $\Omega_\varepsilon = \Omega \setminus B(\tilde{Q}_0, \varepsilon)$, where $B(\tilde{Q}_0, \varepsilon)$ is the ball of radius $\varepsilon$ centred at $\tilde{Q}_0$. The boundary of $\Omega_\varepsilon$ consists of $\partial \Omega$ and the sphere $\partial B(\tilde{Q}_0, \varepsilon)$.

By the divergence theorem,

$$
\int_{\Omega_\varepsilon} \tilde\nabla_\Phi \left( G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) F_{\mathrm{fn}}(\tilde{Q}) \right) dV = \int_{\partial \Omega} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS + \int_{\partial B(\tilde{Q}_0, \varepsilon)} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS.
$$

On the small sphere, the outward normal of $\Omega_\varepsilon$ points toward $\tilde{Q}_0$, so $\tilde u_{\mathrm n} = -(\tilde{Q} - \tilde{Q}_0)/\varepsilon$, and the computation of the boundary term gives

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

### The Cauchy Integral Formula in the Idempotent Basis

In the idempotent basis, the Cauchy integral formula decomposes into two copies of the quaternion Cauchy integral formula. Writing $F_{\mathrm{fn}} = F_{\mathrm{fn},+} \tilde\Pi_{\mathrm{id},++} + F_{\mathrm{fn},-} \tilde\Pi_{\mathrm{id},--}$ and $G_{\mathrm{fn}} = G_{\mathrm{fn},+} \tilde\Pi_{\mathrm{id},++} + G_{\mathrm{fn},-} \tilde\Pi_{\mathrm{id},--}$,

$$
F_{\mathrm{fn},\pm}(\tilde{Q}_0) = \frac{1}{2\pi^2} \int_{\partial \Omega} G_{\mathrm{fn},\pm}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn},\pm}(\tilde{Q}) \, dS(\tilde{Q}) - \frac{1}{2\pi^2} \int_\Omega G_{\mathrm{fn},\pm}(\tilde{Q} - \tilde{Q}_0) (\tilde\nabla_\Phi F_{\mathrm{fn},\pm})(\tilde{Q}) \, dV(\tilde{Q}),
$$

where each formula is the quaternion Cauchy integral formula for the component. So the split biquaternion Cauchy integral formula is the pair of the quaternion Cauchy integral formulas, one for each component.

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

**Proof.** Use the mean value property: if $\|F_{\mathrm{fn}}\|$ attains its maximum at $\tilde{Q}_0$, then $F_{\mathrm{fn}}(\tilde{Q}_0)$ equals the average of $F_{\mathrm{fn}}$ over every small sphere around $\tilde{Q}_0$, so $\|F_{\mathrm{fn}}(\tilde{Q}_0)\| \leq$ the average of $\|F_{\mathrm{fn}}\| \leq \|F_{\mathrm{fn}}(\tilde{Q}_0)\|$; both inequalities are equalities, so $\|F_{\mathrm{fn}}\|$ is constant on each such sphere. The Cauchy estimates for the first derivatives then give $\partial/\partial q_\mu F_{\mathrm{fn}}(\tilde{Q}_0) = 0$, so $F_{\mathrm{fn}}$ is constant in a neighbourhood of $\tilde{Q}_0$, and iterating over a connected chain of spheres, $F_{\mathrm{fn}}$ is constant on $\Omega$.

### Liouville's Theorem

**Theorem (Liouville).** If $F_{\mathrm{fn}}$ satisfies $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ on all of $V$ and $\|F_{\mathrm{fn}}\|$ is bounded, then $F_{\mathrm{fn}}$ is constant.

**Proof.** Apply the Cauchy integral formula to a large ball of radius $R$ centred at $\tilde{Q}_0$, and estimate the boundary integral using the boundedness of $F_{\mathrm{fn}}$. The kernel $G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0)$ is of order $R^{-3}$ on the sphere of radius $R$, and the surface area is of order $R^3$, so the boundary integral is of order $R^0$, i.e., bounded. As $R \to \infty$, the boundary integral tends to zero (using the decay of the kernel and the boundedness of $F_{\mathrm{fn}}$), so $F_{\mathrm{fn}}(\tilde{Q}_0)$ is independent of $\tilde{Q}_0$.

### The Identity Theorem

**Theorem (identity theorem).** If two functions $F_{\mathrm{fn}}$ and $G_{\mathrm{fn}}$ satisfying $\tilde\nabla_\Phi F_{\mathrm{fn}} = \tilde\nabla_\Phi G_{\mathrm{fn}} = 0$ on a connected domain $\Omega$ agree on an open subset of $\Omega$, then they agree on all of $\Omega$.

**Proof.** The difference $H_{\mathrm{fn}} = F_{\mathrm{fn}} - G_{\mathrm{fn}}$ satisfies $\tilde\nabla_\Phi H_{\mathrm{fn}} = 0$ and vanishes on an open subset. By the maximum principle applied to $H_{\mathrm{fn}}$ and to $-H_{\mathrm{fn}}$, the modulus of $H_{\mathrm{fn}}$ cannot attain a maximum at an interior point unless $H_{\mathrm{fn}}$ is constant, and since $H_{\mathrm{fn}}$ vanishes on an open subset, the constant is zero.

### The Cauchy Estimates

**Theorem (Cauchy estimates).** If $F_{\mathrm{fn}}$ satisfies $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ on a ball $B(\tilde{Q}_0, R)$ and $\|F_{\mathrm{fn}}\| \leq M$ on the boundary, then for every multi-index $\alpha$,

$$
\|\partial^\alpha F_{\mathrm{fn}}(\tilde{Q}_0)\| \leq \frac{C_\alpha M}{R^{|\alpha|}},
$$

where $C_\alpha$ is a constant depending on $\alpha$ and $|\alpha|$ is the total order of the multi-index.

**Proof.** Differentiate the Cauchy integral formula with respect to $\tilde{Q}_0$ and estimate the resulting integral using the bound on $F_{\mathrm{fn}}$.

## The Residue Theory

### The Residue

The Cauchy integral formula for a function that is regular except at isolated singularities leads to a residue theory. However, the non-commutativity of $\mathbb{B}_{\mathrm{spl}}$ and the presence of the zero divisor set make the definition of the residue more delicate than in the complex case.

**Definition (isolated singularity).** A point $\tilde{Q}_0$ is an **isolated singularity** of $F_{\mathrm{fn}}$ if $F_{\mathrm{fn}}$ is defined and regular on a punctured neighborhood $0 < \|\tilde{Q} - \tilde{Q}_0\| < r$ of $\tilde{Q}_0$.

**Definition (residue).** The **residue** of $F_{\mathrm{fn}}$ at an isolated singularity $\tilde{Q}_0$ is the split biquaternion

$$
\mathrm{Res}(F_{\mathrm{fn}}, \tilde{Q}_0) = \frac{1}{2\pi^2} \int_{\partial B(\tilde{Q}_0, \varepsilon)} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS(\tilde{Q}),
$$

where $\varepsilon$ is small enough that the sphere does not enclose any other singularity.

### The Residue Theorem

**Theorem (residue theorem).** Let $F_{\mathrm{fn}}$ be regular on a domain $\Omega$ except at isolated singularities $\tilde{Q}_1, \dots, \tilde{Q}_n$. Then

$$
\frac{1}{2\pi^2} \int_{\partial \Omega} G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) \tilde u_{\mathrm n} F_{\mathrm{fn}}(\tilde{Q}) \, dS(\tilde{Q}) = \sum_{k=1}^{n} \mathrm{Res}(F_{\mathrm{fn}}, \tilde{Q}_k)
$$

for any $\tilde{Q}_0$ outside the singularities.

**Proof.** Apply the Cauchy integral formula to the domain with small spheres removed around each singularity, and use the definition of the residue.

### The Residue in the Idempotent Basis

In the idempotent basis, the residue decomposes into two quaternion residues:

$$
\mathrm{Res}(F_{\mathrm{fn}}, \tilde{Q}_0) = \mathrm{Res}(F_{\mathrm{fn},+}, \tilde{Q}_0) \tilde\Pi_{\mathrm{id},++} + \mathrm{Res}(F_{\mathrm{fn},-}, \tilde{Q}_0) \tilde\Pi_{\mathrm{id},--},
$$

where each of the two residues is the quaternion residue of the corresponding component. So the split biquaternion residue theory is the pair of the quaternion residue theories, one for each component.

## The Role of the Zero Divisors

The zero divisor set of $\mathbb{B}_{\mathrm{spl}}$ is the union of two four-dimensional linear subspaces $Z_+$ and $Z_-$. In the integration theory, the zero divisors play the following roles.

**In the fundamental solution.** The fundamental solution $G_{\mathrm{fn}}(\tilde{Q}) = \tilde{Q}^{\natural}/\|\tilde{Q}\|^4$ is defined for every $\tilde{Q} \neq 0$, including the nonzero zero divisors, since its denominator is the Euclidean norm. On the split complex directions the identity $\tilde{Q}^{\natural}\tilde{Q} = \|\tilde{Q}\|^2 e_t$ fails (for $\tilde{Q} = 1 + j$ one has $\tilde{Q}^{\natural}\tilde{Q} = 2 + 2j \neq 2$), and with it the proof that $\tilde\nabla_\Phi G_{\mathrm{fn}} = 0$; the only singularity of $G_{\mathrm{fn}}$ is the origin.

**In the Cauchy integral formula.** The formula requires the function $F_{\mathrm{fn}}$ to be continuously differentiable on the domain. If the domain intersects the zero divisor set, the formula requires care, because the proof that the kernel is annihilated by the gradient fails on the intersection.

**In the residue theory.** The definition of the residue involves an integral over a small sphere around the singularity. If the sphere intersects the zero divisor set, the integral requires care.

**In the idempotent basis.** In the idempotent basis, the zero divisor set is described by the conditions $F_{\mathrm{fn},+} = 0$ or $F_{\mathrm{fn},-} = 0$. The integration theory on the two components is the quaternion integration theory, which does not have zero divisors. So the zero divisor issue is isolated to the points where one of the components vanishes.

## The Relation to Complex and Quaternionic Analysis

The integration theory developed in this article is the split biquaternion analogue of the Cauchy integral theory in complex analysis and of the Fueter theory in quaternionic analysis.

**Complex analysis.** In complex analysis, the Cauchy integral formula expresses the value of a holomorphic function at an interior point in terms of its boundary values, with the kernel $1/(A - A_0)$. The split biquaternion analogue uses the kernel $G_{\mathrm{fn}}(\tilde{Q} - \tilde{Q}_0) = ((\tilde{Q} - \tilde{Q}_0))^{\natural}/\|\tilde{Q} - \tilde{Q}_0\|^4$, which is the fundamental solution of the gradient operator in four dimensions.

**Quaternionic analysis.** In Fueter's quaternionic analysis, the analogue of the Cauchy integral formula involves the kernel $\tilde q^{-1}/\|\tilde q\|^2$ and the quaternion-valued integration over the boundary of a domain in $\mathbb{R}^4$. The split biquaternion case is the generalization to split complex coefficients, and the idempotent decomposition reduces it to two copies of the quaternion case.

**Clifford analysis.** The general Clifford analysis on $\mathbb{R}^n$ uses the kernel $\tilde Q^{-1}/\|\tilde Q\|^{n-2}$, equivalently $\tilde Q^{\natural}/\|\tilde Q\|^n$ (homogeneous of degree $1 - n$), and the Clifford algebra-valued integration. The split biquaternion case is the case $n = 4$ of this general theory, with the specific structure of the even subalgebra of a definite (Euclidean) Clifford algebra.

## The Relation to the Split Complex Case

In the split complex algebra $\mathbb{C}_{\mathrm{spl}}$, the integration theory is different because the algebra is two-dimensional. The Cauchy integral formula for split complex functions involves the kernel $1/(A - A_0)$, whose singular locus is the translate $A_0 + \mathbb{R}(1 \pm j)$ of the zero divisor set of $\mathbb{C}_{\mathrm{spl}}$. The integral formula is

$$
f(A_0) = \frac{1}{2\pi i_{\mathbb{C}_{\mathrm{spl}}}} \oint_\gamma \frac{f(A)}{A - A_0} \, dA,
$$

where $i_{\mathbb{C}_{\mathrm{spl}}}$ is the "imaginary" unit of the split complex algebra. But the split complex algebra has no imaginary unit, so the formula is not directly analogous to the complex case. Instead, the split complex integration theory is expressed in the idempotent basis, where it reduces to two copies of the real integration theory.

The split biquaternion integration theory is the extension of the split complex integration theory by the quaternion units. The idempotent decomposition reduces it to two copies of the quaternion integration theory, which is the cleanest way to understand its structure.

## Open Questions

The following questions are not answered in this article and are left for later work:

1. **The residue theory in the non-commutative case.** The definition of the residue given above is one of several possible definitions. What is the correct definition that makes the residue theorem hold in the strongest form?

2. **The Cauchy integral formula for other domains.** What is the form of the Cauchy integral formula for domains with non-smooth boundaries, or for domains that are not simply connected?

3. **The role of the zero divisor set.** How do the integral formulas behave when the domain intersects the zero divisor set?

4. **The relation to the polar decomposition.** How does the polar decomposition of the split biquaternion algebra interact with the integration theory?

5. **The relation to the integral formulas of Clifford analysis.** How does the split biquaternion integration theory relate to the general Clifford analysis with split inertia?

6. **Applications.** What are the applications of the split biquaternion integration theory to the solution of partial differential equations?

7. **The integration of functions on the split complex subspace.** How does the integration theory extend to the two-dimensional split complex subspace, and what replaces the four-dimensional Cauchy integral formula?

## Summary

The integral of a split-biquaternion-valued function on a four-dimensional subspace $V \subset \mathbb{B}_{\mathrm{spl}}$ is defined component-wise with respect to the Lebesgue measure. It is linear, additive, and satisfies the fundamental estimate. The standard theorems of integration carry over: integration by parts, the divergence theorem, and Green's formulas. Because the algebra is not commutative, transposing the gradient off a product requires the right gradient, written $\tilde\nabla_\Phi^{R}$ after the function it differentiates, and the identities are stated in the forms that hold for general split-biquaternion-valued fields.

The **fundamental solution** of the gradient operator is $G_{\mathrm{fn}}(\tilde{Q}) = \tilde{Q}^{\natural}/\|\tilde{Q}\|^4$, which satisfies $\tilde\nabla_\Phi G_{\mathrm{fn}} = 2\pi^2 \delta_0 e_t$, the distributional identity established above.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{spl}}$ | Split biquaternion algebra, $\mathbb{C}_{\mathrm{spl}} \otimes_{\mathbb{R}} \mathbb{H}$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis |
| $j$ | Split complex unit, central, $j^2 = +1$ |
| $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j),\quad \tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$ | Idempotents of $\mathbb{C}_{\mathrm{spl}}$ |
| $\tilde{Q} = \sum_{\mu\in\{t,x,y,z\}} Q_\mu e_\mu$ | General split biquaternion |
| $Q_\mu = q_\mu + j q'_\mu$, $F_\mu = u_\mu + j v_\mu$ | Split complex coefficients and values |
| ${}^{\natural}, \bar{\cdot}, {}^\dagger, {}^\flat$ | The four conjugations |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q} \tilde{Q}^{\natural}$ | Split-Biquaternion norm |
| $\tilde{Q}_+ = \tilde{Q} \tilde\Pi_{\mathrm{id},++},\quad \tilde{Q}_- = \tilde{Q} \tilde\Pi_{\mathrm{id},--}$ | Idempotent components |
| $V$ | A four-dimensional real subspace, coordinates $Q_t, \dots, Q_z$ |
| $\Omega \subset V$ | Domain of integration |
| $\partial \Omega$ | Boundary of $\Omega$ |
| $\int_\Omega F_{\mathrm{fn}} \, dV$ | Integral of $F_{\mathrm{fn}}$ over $\Omega$ |
| $\tilde\nabla_\Phi, (\tilde\nabla_\Phi)^{\natural}, \Box_\Phi, \tilde\nabla_\Phi^2, \tilde{D}$ | Gradient, conjugate gradient, d'Alembertian, gradient square, convective derivative |
| $G_{\mathrm{fn}}(\tilde{Q}) = \tilde{Q}^{\natural}/\|\tilde{Q}\|^4$ | Cauchy kernel, fundamental solution of $\tilde\nabla_\Phi$ |
| $\mathrm{Res}(F_{\mathrm{fn}}, \tilde{Q}_0)$ | Residue at an isolated singularity |

## Further Reading

- William Rowan Hamilton, *Lectures on Quaternions* (Hodges and Smith, Dublin, 1853), for the original formulation of quaternions and biquaternions.
- F. Brackx, R. Delanghe, and F. Sommen, *Clifford Analysis* (Pitman, 1982), for the general Clifford analysis.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the connection to Clifford algebras.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, Dordrecht, 1997), Chapter 3, for the algebra of the biquaternions.
- John H. Conway and Derek A. Smith, *On Quaternions and Octonions* (A K Peters, 2003), for the classification of the real algebras.
