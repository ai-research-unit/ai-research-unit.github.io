# __The Schrödinger Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-schrodinger-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Counting one spatial derivative of the phase as order zero and one spatial derivative of the scale as order $\varepsilon_{\mathrm{ad}}$, the parent's exact pair separates into three orders — the Hamilton–Jacobi equation, the transport equation, which is exact at every order, and the quantum potential at order two — so the limit truncates one line and leaves the other untouched, and the discarded term is never uniformly small.

**Symbols:** $\varrho$ the scale (amplitude); $\theta_{\mathrm{pha}}$ the phase; $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$; $\vec\nabla_\Phi$ the biquaternionic gradient; $\Delta_\Phi$ its Laplacian; $\nu_\Phi=\lvert\vec p\rvert/h$ the phase's wave number; $L$ the length over which the scale varies, $L^{-1}=\lvert\vec\nabla_\Phi\ln\varrho\rvert$; $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_\Phi L)$; $Q$ the quantum potential; $V$ the potential; $m$ the mass; $\nu_m$ the mass frequency.

## The Load-Bearing Ideas

### 1. The criterion is a ratio of two gradients

The momentum acting on the word separates as $\tilde p\tilde\Xi=[\vec\nabla_\Phi S-i\frac{h}{2\pi}\vec\nabla_\Phi\ln\varrho]\tilde\Xi$, and the two terms carry different powers: $\frac{\lvert h\vec\nabla_\Phi\ln\varrho\rvert}{2\pi\lvert\vec\nabla_\Phi S\rvert}\sim\varepsilon_{\mathrm{ad}}$ while $\frac{1}{4\pi^{2}\nu_\Phi^{2}}\lvert\frac{\Delta_\Phi\varrho}{\varrho}\rvert\sim\varepsilon_{\mathrm{ad}}^{2}$. The second ratio is the quantum potential over the kinetic energy — a square where the first is linear, and the two are the only ratios the pair contains. Only spatial derivatives carry $\varepsilon_{\mathrm{ad}}$: the phase and its gradient are order zero, every derivative of the scale costs one power, and the time derivative is not ordered at all, because the equation is first order in time. The limit therefore truncates one of the parent's two lines and leaves the other exact; the asymmetry is the content and not a stylistic choice.

### 2. Order zero is the eikonal, and its quadratic form is the cone's

Deleting $Q$ from the real line leaves $\frac{\lvert\vec\nabla_\Phi S\rvert^{2}}{2m}+V-E=0$, the Hamilton–Jacobi equation, and since $\vec\nabla_\Phi S$ is a real quaternion with $\langle\vec\nabla_\Phi S\rangle_{\natural}=\lvert\vec\nabla_\Phi S\rvert^{2}$, it reads $\frac{1}{2m}\langle\vec\nabla_\Phi S\rangle_{\natural}=E-V$: the kinetic energy is the biquaternion norm of the phase gradient. The same quadratic form whose vanishing defines the zero-divisor cone is the one set equal to the kinetic energy, so the forbidden region needs no separate postulate. The characters are the trajectories, $\frac{d\vec r}{dt'}=\frac{\vec p}{m}$ and $\frac{d\vec p}{dt'}=-\vec\nabla_\Phi V$, with wave fronts $S=\text{const}$ and rays their orthogonal trajectories. For a separable $V=\sum_\imath V_\imath(x_\imath)$, $S_\imath(x_\imath)=\pm\int^{x_\imath}\sqrt{2m(E_\imath-V_\imath(\zeta))}\,\mathrm{d}\zeta$, the two signs being the two directions and the turning points $E_\imath=V_\imath$ where the branches meet.

### 3. Order one is the transport, and it is exact

$\frac{\partial\varrho^{2}}{\partial t'}+\vec\nabla_\Phi\cdot(\varrho^{2}\frac{\vec\nabla_\Phi S}{m})=0$: a conservation law for the density $\varrho^{2}$ carried by the velocity $\vec\nabla_\Phi S/m$ — the parent's second line, holding at every order, neither produced nor spoiled by the limit. The velocity is the phase gradient and not the word's boost: on a central field the boost has collapsed to $e_t$ and carries nothing. In one dimension it integrates to $\varrho^{2}(x)=\frac{C^{2}}{\lvert p(x)\rvert}$ with $p(x)=\sqrt{2m(E-V(x))}$ — the amplitude named through its square, because a root of a momentum is a half power of the base units and is not printed — which is the whole of the WKB amplitude, derived from the exact equation and not from an expansion. In three dimensions it gives the van Vleck determinant, $\varrho\propto\lvert\det(\partial^{2}S_{\mathrm{cl}}/\partial x_i\partial x_f)_{i,f=1}^{3}\rvert^{1/2}$: the density of the ray congruence, whose vanishing marks a caustic. The parent's word has $\varrho>0$ by construction, so a complex amplitude is not an option — it would leave the word's domain.

### 4. Order two is the quantum potential, and its ratio is not bounded

The deleted term is $Q=-\frac{hc}{8\pi^{2}\nu_m}\frac{\Delta_\Phi\varrho}{\varrho}$, the parent's own expression, the third term of the real line and the only term the limit deletes. With $\varrho=\exp(-x^{2}/4\sigma^{2})$ and $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_\Phi\sigma)$, $\frac{\lvert Q\rvert}{E-V}=\varepsilon_{\mathrm{ad}}^{2}\lvert\frac{x^{2}}{4\sigma^{2}}-\frac{1}{2}\rvert$:

| $\lvert x\rvert/\sigma$ | $0$ | $1$ | $\sqrt2$ | $2$ | $3$ |
| --- | --- | --- | --- | --- | --- |
| $\lvert Q\rvert/(\varepsilon_{\mathrm{ad}}^{2}(E-V))$ | $0.500$ | $0.250$ | $0$ | $0.500$ | $1.750$ |

The ratio vanishes at $\sqrt2\,\sigma$ and grows as $x^{2}$ beyond, so for every $\varepsilon_{\mathrm{ad}}$ it reaches one at $x\simeq2\sigma/\varepsilon_{\mathrm{ad}}$: no value of the parameter makes the expansion uniform on a region fixed in advance, and the region shrinks as $\varepsilon_{\mathrm{ad}}$ does. The limit needs no region and has no remainder — it is the statement of which terms survive; the approximation needs both, and the table is what a claim of approximation has to carry. The limit is not a map on the state space: two nearby plane waves are each semiclassical exactly, but their sum has envelope parameter $1/(\delta k\,L)$, large when they are close, so $\lim(\tilde\Xi_1+\tilde\Xi_2)\ne\lim\tilde\Xi_1+\lim\tilde\Xi_2$ — a ray with a density is not an element of the module.

### 5. Where the approximation stops, and what the chart adds

Three failures, each a place and not an order: at a turning point $p\to0$, the density $C^{2}/\lvert p\rvert$ diverges and the eikonal's branches meet; at a caustic the van Vleck determinant vanishes and the congruence folds; where the scale varies as fast as the phase, $\varepsilon_{\mathrm{ad}}$ is not small anywhere and the limit has no claim — that is the interior of a nodal region. The repairs are uniform approximations on an Airy scale, which the algebra does not supply: it supplies the location of the failure, not its cure. What the chart adds: the amplitude is identified before the limit is taken (the word's scale), the frame is excluded for a stated reason (the boost and rotor carry no derivative of a fast object), and the eikonal is a norm with the cone's quadratic form. What it costs: the limit is defined on the central class only, because that is where the pair is closed and the class is invariant only under a central Hamiltonian. The limit never selects a subalgebra or produces a state: it selects a state-dependent slice, with $L$ the context made quantitative, and it makes no prediction that separates it from scalar WKB.

## Five-Sentence Summary

1. The parameter is a ratio of the phase's gradient to the scale's, so only spatial derivatives of the scale are ordered.
2. Order zero is the Hamilton–Jacobi equation, whose kinetic term is the biquaternion norm of the phase gradient.
3. Order one is the transport equation, exact at every order, whose one-dimensional integral is the WKB amplitude.
4. Order two is the quantum potential, whose ratio to the kinetic energy grows as $x^{2}$ and defeats uniformity on any fixed region.
5. The approximation stops at turning points, caustics and nodal regions, and the limit is not a map on the state space.

## One-Sentence Version

The non-quantum limit of the Schrödinger equation is the deletion of the order-two quantum potential from an otherwise exact pair, uniform on no region fixed in advance.

## What This Simplification Omits

- The introduction's roadmap; the word repeated in full; the derivation of the momentum split; the discussion of separability beyond the one-dimensional integral; the summary and notation table; further reading.

Kept: the claim; the symbol list; both ratios and the order count; the eikonal with its norm and trajectories; the exact transport with the WKB and van Vleck formulas; the Gaussian ratio table with all five values; and all three failures plus the added/cost ledger.
