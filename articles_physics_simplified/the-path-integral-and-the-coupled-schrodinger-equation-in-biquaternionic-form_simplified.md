# __The Path Integral and the Coupled Schrödinger Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-coupled-schrodinger-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The connection enters three of the exponent's four terms and never the measure: the kinetic term is untouched because the temporal connection sits in $D_t$ and not in $\partial_{t'}$, the gradient term becomes a sum of moduli of covariant derivatives and stays positive, and in a constant background the exact kernel is the free kernel times a phase in the potential and a translation in the vector potential.

**Symbols:** $\tilde\Xi$ the field; $D_t=\partial_{t'}-\frac{2\pi iq}{h}\omicron_{\mathrm{pot}}$, $D_\imath=\partial_\imath+\frac{2\pi iq}{h}A_\imath$ the covariant slots; $q$ the coupling, minus the older electric charge; $\omicron_{\mathrm{pot}}$, $\vec A$ the potentials; $S$ the action; $Z$ the generating functional; $n$ the density; $A_{\mathrm{gco}}=i\frac{h}{2\pi}D_t-\frac{1}{2m}(-i\frac{h}{2\pi}\vec D)^{2}$; $K_0$ the free kernel; $K_{\mathrm{gco}}$ the coupled kernel; $\nu_m$ the mass frequency.

## The Load-Bearing Ideas

### 1. Three of the four terms, and the measure never

The exponent is the free one with the gradient term made covariant, $S=\int\mathrm{d}t'\mathrm{d}^{3}x\,\mathrm{Sc}[\frac{ih}{4\pi}(\tilde\Xi^{*}\partial_{t'}\tilde\Xi-(\partial_{t'}\tilde\Xi^{*})\tilde\Xi)-\frac{hc}{8\pi^{2}\nu_m}\sum_\imath(D_\imath\tilde\Xi)^{*}(D_\imath\tilde\Xi)+q\omicron_{\mathrm{pot}}\tilde\Xi^{*}\tilde\Xi]$, and the kinetic term is the free one by the metric's doing: the temporal connection is absorbed in $D_t$ and the kinetic term uses $\partial_{t'}$. The gradient term stays a sum of moduli, $\mathrm{Sc}((D_\imath\tilde\Xi)^{*}(D_\imath\tilde\Xi))=\sum_{\imath=0}^{3}\lvert(D_\imath\tilde\Xi)_\imath\rvert^{2}\ge0$, because the added term is anti-Hermitian and the modulus is unchanged by adding an anti-Hermitian multiple of the element to itself — the diamagnetic inequality in its variational form. The three-term split is one square's expansion and not three rules: $-\frac{hc}{8\pi^{2}\nu_m}\sum(D_\imath\tilde\Xi)^{*}(D_\imath\tilde\Xi)$ equals the free term, minus $\frac{c}{2\pi\nu_m}\sum qA_\imath\mathrm{Sc}(\tilde\Xi^{*}i\partial_\imath\tilde\Xi)$, minus $\frac{q^{2}}{2m}\lvert\vec A\rvert^{2}\tilde\Xi^{*}\tilde\Xi$: free, linear with the phase current, quadratic. The whole exponent is real, because each term is Hermitian and $\mathrm{Sc}$ of a Hermitian element is real, so the imaginary part is exactly the free one. The operator $A_{\mathrm{gco}}$ is first order in time and second order in space, so the integral is still a first-order integral and its value is $\det(A_{\mathrm{gco}})^{-1}$ times the source exponent.

### 2. Local invariance is exact, and the measure is why

With a real $\Gamma(x)$ the transformation is $\tilde\Xi\mapsto e^{\frac{2\pi iq}{h}\Gamma}\tilde\Xi$, $\omicron_{\mathrm{pot}}\mapsto\omicron_{\mathrm{pot}}-\partial_{t'}\Gamma$, $\vec A\mapsto\vec A+\vec\nabla_\Phi\Gamma$. The measure is invariant because the Jacobian is one: at each point the transformation multiplies the two real coordinates of the central field by a rotation of unit determinant. The exponent is invariant term by term: the kinetic term gains $-q\partial_{t'}\Gamma\,n$, the potential term $+q\partial_{t'}\Gamma\,n$, and they cancel, while the gradient term is invariant by covariance. The determinant is invariant too: the operator transforms by a similarity on top of the shift the potential supplies, and the shift is what makes the similarity exact. No link, no discretisation rule, no linearisation is needed — unlike the Klein–Gordon case, which must choose between a linearised and an exponential link.

### 3. The density is the response to the potential

Differentiating the exponent with respect to $\omicron_{\mathrm{pot}}(x)$ brings down $\frac{2\pi i}{h}qn(x)$, so $\frac{h}{2\pi i}\frac{\delta\ln Z}{\delta\omicron_{\mathrm{pot}}(x)}=q\langle n(x)\rangle$, and the second derivative gives the density–density correlator. This is the integral's version of the Noether current: the current is what the source couples to, and here the source is the scalar potential itself. The contrast with the Dirac case is the contrast of the equation: there the naive bilinear is invariant and not conserved and the current needs a triple product, while here no such object is required.

### 4. The constant background is exactly solvable

For constant potentials the exact kernel is $K_{\mathrm{gco}}(\vec r_f,r'_t;\vec r_i)=\exp(-\frac{2\pi iq\omicron_{\mathrm{pot}}r'_t}{hc})\exp(\frac{2\pi iq}{h}\vec A\cdot(\vec r_f-\vec r_i))K_0(\vec r_f-\vec r_i,r'_t)$ with $K_0$ the free kernel: the potential's phase, the vector potential's translation of the momentum, and the free propagation. The composition law is exact and checks both factors, since $\vec A\cdot(\vec r_f-\vec r_m)+\vec A\cdot(\vec r_m-\vec r_i)=\vec A\cdot(\vec r_f-\vec r_i)$. The dispersion is the two shifts and nothing else: a plane wave solves the coupled equation exactly when $E+q\omicron_{\mathrm{pot}}=\frac{(\vec p-q\vec A)^{2}}{2m}$, the constant companion's shifts read as a dispersion. The translation factor is a phase and not a choice of representative: it is not removable by a local transformation of the endpoints, because that would also move $\omicron_{\mathrm{pot}}$.

### 5. Semiclassical, and the ledger of gains

The saddle of the coupled integral is the classical equation with the connection, $A_{\mathrm{gco}}\tilde\Xi_{\mathrm{cl}}=-J$, and in the position representation between two endpoints it is the Lorentz force — the algebra adds nothing to it. The determinant is invariant and the amplitude is therefore physical: the van Vleck amplitude is built from the classical action's second variation, the action is invariant up to endpoint terms, and the Maslov constant is central and unchanged. Adds: the coupling as one central operator in four slots with no ordering question, the measure staying flat with unit Jacobian, and the determinant's power unchanged, so the integral is as well defined as the free one. Does not add: a value — the free and constant-background kernels are exact and standard, the interacting kernel is not evaluated, and no new approximation is introduced. Does not supply the measure, the second quantisation or the Landau spectrum: the continuum measure is formal and those questions belong elsewhere.

## Five-Sentence Summary

1. The coupling touches the exponent's gradient and potential terms and leaves the kinetic term and the measure alone.
2. The gradient term remains a positive sum of moduli, so the variational diamagnetic inequality holds.
3. Local invariance is exact because the transformation is a unit-Jacobian rotation, and the determinant's power is unchanged.
4. The density is the response to the scalar potential, one derivative of $\ln Z$.
5. A constant background gives the free kernel times a phase and a translation, with dispersion $E+q\omicron_{\mathrm{pot}}=(\vec p-q\vec A)^{2}/2m$.

## One-Sentence Version

The coupled path integral is the free one with a covariant gradient and a flat measure, exactly solvable for a constant background.

## What This Simplification Omits

- The introduction's division of labour; the reality argument's detail; the comparison with the Klein–Gordon link question; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the three-term split with the positivity argument; the invariance ledger; the density response; the boxed kernel with its composition and dispersion; and the adds/does-not-add list.
