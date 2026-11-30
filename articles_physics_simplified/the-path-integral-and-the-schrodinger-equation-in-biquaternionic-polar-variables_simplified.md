# __The Path Integral and the Schrödinger Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-schrodinger-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the chart the integral's exponent is $S=\int\mathrm{d}t'\mathrm{d}^{3}x[-\frac{h}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}-\frac{hc}{8\pi^{2}\nu_m}((\vec\nabla_\Phi\varrho)^{2}+\varrho^{2}(\vec\nabla_\Phi\theta_{\mathrm{pha}})^{2})-V\varrho^{2}]$, in which the angle is the coordinate the weight depends on and the density enters linearly — so the density is the coordinate of a flat measure and the phase is the Lagrange multiplier of continuity.

**Symbols:** $\varrho\ge0$ the scale; $\theta_{\mathrm{pha}}$ the phase; $n=\varrho^{2}$ the density; $\varepsilon$ the branch sign; $\varepsilon e_t$ the collapsed rotor; $V$ the potential; $\nu_m$ the mass frequency; $S_{\mathrm{eff}}[n]$ the effective action; $\vec v$ the transport velocity; $h_t$ the mean; $\tilde Q$ the evolution operator; $K$ the scalar kernel; $S_{\mathrm{cl}}$ the classical action.

## The Load-Bearing Ideas

### 1. The exponent, and the absence of a scale rate

Substituting $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}e_t$ into the element action, using $\mathrm{Sc}(i\frac{h}{2\pi}\tilde\Xi^{*}\dot{\tilde\Xi})=-\frac{h}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}$, gives the boxed central-field action above, which is the polar variational companion's and not a new object. Both halves of the identity were checked on analytic fields at four points: the temporal one to a relative $1.4\times10^{-16}$ and the spatial one to $2.1\times10^{-16}$; there is no approximation in either. Three features are the whole article: the time derivative multiplies the density and not the scale's rate, there is no $(\partial_{t'}\varrho)^{2}$ term anywhere, and the density appears linearly. The absence of a scale rate is the chart's sharpest statement: in the Klein–Gordon chart the same substitution produces $\dot\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ and $\varrho^{2}\sinh^{2}\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}^{2}$, so the scale has a rate and the two are coupled, while here it has none — this is the chart's way of saying the action is first order.

### 2. The density is the coordinate of the measure, and the measure is flat

The element measure is flat in the eight real coordinates; on a central field the two that matter are the real and imaginary parts of $\tilde\Xi$, and polar coordinates on them carry $\varrho\,\mathrm{d}\varrho\,\mathrm{d}\theta_{\mathrm{pha}}$; since $\varrho\,\mathrm{d}\varrho=\frac12\mathrm{d}n$, the chart's measure is $\prod_\imath\frac12\mathrm{d}n_\imath\,\mathrm{d}\theta_{\mathrm{pha},k}$: flat in the density and flat in the angle, with a constant $\frac12$ per site and no $n$-dependent weight anywhere. The quadrature checks it, $\int_0^\infty\varrho\,\mathrm{d}\varrho\,e^{-a\varrho^{2}}=\frac{1}{2a}$, matching the density form. The cancellation is structural and unavailable to the second-order chart: the factor $\varrho$ is the Jacobian of the pair relative to the Cartesian pair, and the first-order kinetic term is linear in $n$. The claim is narrow: the product over sites is still an infinite product and the lattice cutoff is still the definition, but the chart introduces no weight of its own.

### 3. The phase is the multiplier of continuity

The exponent is linear in the angle's rate and quadratic in its gradient, so the angle's integral is a Gaussian: integrating $-\frac{h}{2\pi}\int n\dot\theta$ by parts turns it into $+\frac{h}{2\pi}\int\theta\dot n$, and $\int\mathcal{D}\theta\exp(\frac{2\pi i}{h}\int\mathrm{d}t'\mathrm{d}^{3}x[\frac{h}{2\pi}\theta\dot n-\frac{hc}{8\pi^{2}\nu_m}\varrho^{2}(\vec\nabla_\Phi\theta)^{2}])=\det(-\frac{hc}{(2\pi)^{2}\nu_m}\vec\nabla_\Phi\cdot n\vec\nabla_\Phi)^{-1/2}\exp(\frac{2\pi i}{h}S_{\mathrm{eff}}[n])$. The saddle of that Gaussian is $\dot n+\vec\nabla_\Phi\cdot(n\vec v)=0$ with $\vec v=\frac{c}{2\pi\nu_m}\vec\nabla_\Phi\theta_{\mathrm{pha}}$: the continuity equation, so the phase is the Lagrange multiplier of the density's conservation — a structural statement with no element-form counterpart. The determinant is not one: it depends on the density and is the chart's fluctuation factor. In the constant setting with a uniform field the integral is $h\,\delta(\frac{h}{2\pi}\dot\theta_{\mathrm{pha}}+h_t)$, the parent's phase rate as a constraint and not an equation of motion; the two Madelung equations are the chart's two constraints, each obtained by integrating out one coordinate. The two directions are not symmetric: integrating the angle leaves a theory of the density with an effective action, integrating the density leaves a theory of the angle with a constraint, and the first carries the dynamics.

### 4. The kernel's word

For the operator setting the kernel is $Ke_t$, central, so its word is $r_K=\lvert K\rvert$, $\theta_{\mathrm{pha},K}=\arg K$, $\tilde U_{\Psi,\mathrm b,K}=e_t$, $\tilde u_{\mathrm r,K}=\pm e_t$, the sign being the branch of $(2\pi ir'_t)^{-3/2}$; for a constant element the kernel is $K\tilde Q$ and the angle gains $-\frac{2\pi h_tr'_t}{hc}$. The scale of the kernel is not the scale of any configuration: every configuration carries scale one, and the kernel's scale is the number of configurations whose phases agree, which stationary phase turns into the van Vleck determinant. The angle is the classical action over $\frac{h}{2\pi}$ plus a constant: stationary phase gives $\theta_{\mathrm{pha},K}=\frac{2\pi S_{\mathrm{cl}}}{h}-3\pi/4$ modulo $\pi$. The boost is trivial, and that is a finding and not a gap: a central element has no Hermitian part beyond its real scalar — the Dirac kernel's boost is not trivial.

### 5. What composes and what does not

The angle composes because it is central: $\theta_{\mathrm{pha}}(t_1+t_2)=\theta_{\mathrm{pha}}(t_1)+\theta_{\mathrm{pha}}(t_2)$, and the Maslov constant is additive per caustic. The scale does not compose, and the failure is the integral: the composite kernel's scale is not the product of scales, because the composition sums over the intermediate position — what multiplies is the amplitudes and what is added is the phases. The rotor composes exactly for a constant element, where it is one-parameter, and does not compose in general. So the word of a product of kernels is not the product of their words: the angle survives and the scale and rotor do not. What the reading adds is the separation of roles, the exact measure statement with no weight of its own, and the kernel's word with its degeneracy accounted for; it evaluates nothing the element form has not evaluated, and its closed forms are all the element companion's.

## Five-Sentence Summary

1. The chart's exponent is first order in time, with no scale rate anywhere.
2. The density is the coordinate of a flat measure, with the Jacobian absorbed exactly.
3. The phase is the multiplier of continuity, whose saddle is the conservation law and whose integral leaves a density-dependent determinant.
4. The kernel's word has a van Vleck scale, an action-plus-Maslov angle, and a trivial boost.
5. Angles compose and scales do not, because composition adds amplitudes rather than multiplying them.

## One-Sentence Version

In polar variables the path integral has a flat density measure and a phase that multiplies continuity, with the kernel's scale given by the van Vleck determinant.

## What This Simplification Omits

- The introduction's division of labour with the companions; the general element's word and why the reading is done on the central field; the regulator check of the delta; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the boxed action with both tolerances; the measure statement with its quadrature; the angle integral, its saddle and the exact delta; the kernel's word with the Maslov constant; and the composition ledger.
