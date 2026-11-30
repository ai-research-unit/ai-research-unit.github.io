# __The Path Integral and the Coupled Schrödinger Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-coupled-schrodinger-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** With the mechanical rates $\kappa_t=\dot\theta_{\mathrm{pha}}-\frac{2\pi q}{h}\omicron_{\mathrm{pot}}$ and $\kappa_\imath=\partial_\imath\theta_{\mathrm{pha}}+\frac{2\pi q}{h}A_\imath$, the coupled exponent is the free exponent with $\dot\theta_{\mathrm{pha}}\to\kappa_t$ and $\vec\nabla_\Phi\theta_{\mathrm{pha}}\to\vec\kappa$ — the connection shifts the two rates and appears nowhere else in the chart.

**Symbols:** $\varrho$ the scale; $\theta_{\mathrm{pha}}$ the phase; $n=\varrho^{2}$ the density; $q$ the coupling; $\omicron_{\mathrm{pot}}$, $\vec A$ the potentials; $\kappa_t$, $\vec\kappa$ the mechanical rates; $h_t$ the mean; $\nu_m$ the mass frequency; $m$ the mass; $K_0$ the free kernel; $r_K$, $\theta_{\mathrm{pha},K}$ the kernel's scale and angle.

## The Load-Bearing Ideas

### 1. One substitution, two identities, two rates

Substituting $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}e_t$ into the coupled action with $\mathrm{Sc}(i\frac{h}{2\pi}\tilde\Xi^{*}D_t\tilde\Xi)=-\frac{h}{2\pi}\varrho^{2}\kappa_t$ and $\mathrm{Sc}((D_\imath\tilde\Xi)^{*}(D_\imath\tilde\Xi))=(\partial_\imath\varrho)^{2}+\varrho^{2}\kappa_\imath^{2}$ gives the chart's exponent, which is the free exponent with the phase's rate and gradient replaced by the mechanical ones and $h_t$ untouched. That is the whole of the coupling in the chart, and it is the chart's form of the element companion's two shifts. Both identities are exact, and the second shows the scale's gradient untouched: the connection shifts only the bracket.

### 2. The four terms have three shapes and no cross term

In the constant setting the exponent is $S=\int\mathrm{d}t'\mathrm{d}^{3}x[-\frac{h}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}-\frac{hc}{8\pi^{2}\nu_m}((\vec\nabla_\Phi\varrho)^{2}+\varrho^{2}(\vec\nabla_\Phi\theta_{\mathrm{pha}})^{2})-h_t\varrho^{2}+q\omicron_{\mathrm{pot}}\varrho^{2}-\frac{c}{2\pi\nu_m}q\varrho^{2}\vec A\cdot\vec\nabla_\Phi\theta_{\mathrm{pha}}-\frac{q^{2}}{2m}\varrho^{2}\lvert\vec A\rvert^{2}]$. The interaction terms have the shapes $\omicron_{\mathrm{pot}}\varrho^{2}$, $\varrho^{2}\vec A\cdot\vec\nabla_\Phi\theta_{\mathrm{pha}}$ and $\varrho^{2}\lvert\vec A\rvert^{2}$, and no other shape appears. The scalar term carries no derivative and is the density times the potential, the energy's slot; the vector terms are the bracket's shift squared, linear and quadratic. No term multiplies the connection by $\vec\nabla_\Phi\varrho$: the two interaction terms contain $\varrho^{2}$ and $\vec\nabla_\Phi\theta_{\mathrm{pha}}$ and never the scale's gradient, and the absence is exact — the chart has two coordinates and the connection can only shift the exponent's derivative.

### 3. The scalar potential enters linearly and produces no square

With constant $\omicron_{\mathrm{pot}}$, $\frac{h}{2\pi}\kappa_t=\frac{h}{2\pi}\dot\theta_{\mathrm{pha}}-q\omicron_{\mathrm{pot}}=-h_t$, that is $\dot\theta_{\mathrm{pha}}=\frac{2\pi q\omicron_{\mathrm{pot}}-h_t}{h}$: the element companion's $h_t\mapsto h_t-q\omicron_{\mathrm{pot}}$ read as a rate. The chart has no term in $\omicron_{\mathrm{pot}}^{2}$ because the temporal bracket is first order: a bracket linear in the rate cannot produce a square of the rate. The agreement is exact at every value of the coupling, and in the Klein–Gordon pair the same comparison fails, because there the exponent is a sum of squares, one per slot, and the temporal square is where a scalar potential lands. The dispersion is the same statement: $E+q\omicron_{\mathrm{pot}}=(\vec p-q\vec A)^{2}/2m$ is $\frac{h}{2\pi}\kappa_t=-h_t$ with the momentum's translation.

### 4. The vector potential is a translation, and invariance needs no link

A constant $\vec A$ translates the phase's gradient, and the translation changes the bracket by its square: the linear term is what a local transformation turns into a total derivative, and the quadratic term is the remainder. Writing $\theta_{\mathrm{pha}}\to\theta_{\mathrm{pha}}+\frac{2\pi q}{h}\Lambda$ and $\vec A\to\vec A+\vec\nabla_\Phi\Lambda$ leaves the exponent invariant up to the total derivative. The invariance is exact and needs no link: the transformation shifts one of the two chart coordinates by a function of the point, the measure is $\mathrm{d}n\,\mathrm{d}\theta_{\mathrm{pha}}$ up to a constant, and a coordinate shift has unit Jacobian. The density is the response — the derivative with respect to $\omicron_{\mathrm{pot}}$ is $\frac{2\pi i}{h}q\varrho^{2}$ — and the current is $\vec j=n\vec\pi/m$. The continuity equation survives because it is the saddle of the angle's integral, and the angle's integral sees only the two rates, both invariant combinations.

### 5. The kernel's two factors are the two shifts

For constant potentials the element kernel is the free kernel times $\exp(-\frac{2\pi iq\omicron_{\mathrm{pot}}r'_t}{hc})$ and $\exp(\frac{2\pi iq}{h}\vec A\cdot\vec r)$, so in the chart $r_K=\lvert K_0\rvert$, $\theta_{\mathrm{pha},K}=\arg K_0-\frac{2\pi q\omicron_{\mathrm{pot}}r'_t}{hc}+\frac{2\pi q}{h}\vec A\cdot\vec r$, $\tilde U_{\Psi,\mathrm b,K}=e_t$, $\tilde u_{\mathrm{r},K}=\pm e_t$. The first factor is $\kappa_t$'s constant part integrated over the time, the second is the gradient's shift integrated over the displacement. The scale is untouched: both factors have modulus one, and the free kernel's modulus is the free modulus, so a constant background changes the kernel's angle and not its scale. The composition of the word is the composition of the two factors — the angles add, the scale multiplies as the Fresnel integral requires — verified in the element form to $2.3\times10^{-12}$. For a varying connection the factors become the line integrals $\exp(\frac{2\pi iq\int\vec A\cdot\mathrm{d}\vec r}{h})$ and $\exp(-\frac{2\pi iq\int\omicron_{\mathrm{pot}}\,\mathrm{d}t'}{h})$, which is the chart's non-constant case.

## Five-Sentence Summary

1. The coupled exponent is the free exponent in two mechanical rates, the connection shifting only the phase's rate and gradient.
2. The interaction terms have three shapes and no cross term with the scale's gradient.
3. The scalar potential enters linearly with no square, because the temporal bracket is first order.
4. The vector potential translates the bracket, and the transformation's unit Jacobian keeps the measure exact.
5. The constant-background kernel is the free kernel with the two shifts in its angle, its scale untouched.

## One-Sentence Version

In polar variables the electromagnetic coupling is nothing but the replacement of the phase's rate and gradient by the two mechanical rates.

## What This Simplification Omits

- The conventions list; the comparison with the Klein–Gordon chart's squared slot in full; the open questions; the summary and notation table; further reading.

Kept: the claim; the symbol list; the two identities; the four terms with their shapes and the absent cross term; the scalar linearity with its reason; the vector translation with invariance and the current; and the kernel's factors with the $2.3\times10^{-12}$ verification.
