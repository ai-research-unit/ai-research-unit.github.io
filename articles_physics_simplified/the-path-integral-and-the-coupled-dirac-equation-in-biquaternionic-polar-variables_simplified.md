# __The Path Integral and the Coupled Dirac Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-coupled-dirac-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The connection term is a real number added to the action, so a history's weight gains an angle and nothing else — every history keeps scale one, no boost, and a rotor that is a sign — which makes the kernel in a field-free potential the free kernel with its angle shifted by $-\frac{2\piϙ}{h}\tilde A_\Phi\cdot\Delta_\Phi\tilde R_\Phi$ and its scale, boost and rotor untouched, the shift wrapping at the word's finite range so that a large constant potential flips the rotor's sign.

**Symbols:** the word $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ with $\varrho>0$ the scale, $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$ the angle, $\theta_{\mathrm{rpd}}\ge0$ the boost's rapidity, $\theta_{\mathrm{axr}}\in[0,2\pi]$ the rotor's angle; $\rho_{\mathrm{num}}=\varrho^{2}$; $\tilde A_\Phi$ the potential, $ϙ$ the charge, $h$ the action quantum, $c$ the speed of light, $\Delta_\Phi\tilde R_\Phi$ the coordinate displacement; $S_0,S_{\mathrm{spin}},S_{\mathrm{gco}}$ the kinetic-mass, spin and connection actions, $\theta_{\mathrm{act}}$ the total angle; $\mathcal S_A,\mathcal S_0$ the coupled and free kernels; $\tilde\Upsilon_\Phi$ the canonical wave number, $\tilde\Upsilon_{\Phi,\mathrm{gco}}$ the covariant one with components $\kappa_t,\vec\kappa$ and $E,\vec p$; $\nu_m=\frac{mc}{h}$ with $m$ the mass; $\digamma_{\mathrm{flx}}$ the enclosed flux, $d$ the count of integrated directions; $a,b$ the Gaussian widths of the composition model.

## The Load-Bearing Ideas

### 1. A path gains an angle and nothing else

For a history $x(\tau)$ the added term is the integral of a real one-form, so it is real, and its exponential is a central phase $e^{-\frac{2\pi iϙ\int\tilde A_\Phi\cdot\mathrm d\tilde R_\Phi}{h}}$, so the weight is $we_t=e^{i\theta_{\mathrm{act}}}e_t$ with $\theta_{\mathrm{act}}=\frac{2\pi}{h}(S_0+S_{\mathrm{spin}}+S_{\mathrm{gco}})$. A real number added to the action changes the phase of the central exponential: it cannot change the modulus, so the scale stays one; it cannot produce a boost; and it leaves the rotor as a sign, since $\theta_{\mathrm{pha}}$ is $\theta_{\mathrm{act}}$ reduced into $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$ and the residue is a sign in the rotor. This is the path-integral form of the polar equation's type table, where the connection lands in the phase bracket and the boost bracket only. The two lines of the pair accumulate conjugate phases, since the $L$ line's entry is $\tilde A_\Phi^{\natural}=A_te_t-\sum_\imath A_\imath\vec e_\imath$; and the free article's placement table stands unchanged — the scale is in the measure, the angle in the weight, the rotor in the spin factor.

### 2. The kernel's word in a field-free potential, and the wrap

The companion's exact kernel is $\mathcal S_A(x_f,x_i)=e^{-iϙ\tilde A_\Phi\cdot(\tilde R_{\Phi,f}-\tilde R_{\Phi,i})\frac{2\pi}{h}}\mathcal S_0(x_f,x_i)$, and a central phase multiplies an element without touching its non-central part, so $\varrho$ is unchanged, $\tilde U_{\Psi,\mathrm b}$ unchanged, $\tilde u_{\mathrm r}\mapsto\pm\tilde u_{\mathrm r}$, and $\theta_{\mathrm{pha}}\mapsto\theta_{\mathrm{pha}}-\frac{2\piϙ}{h}\tilde A_\Phi\cdot\Delta_\Phi\tilde R_\Phi$. The check is on a generic element: over one hundred random elements multiplied by a random central phase the scale is unchanged to $9\times10^{-16}$, the boost to $1.3\times10^{-15}$, the rotor unchanged or negated to $3\times10^{-15}$, and the angle moves by the phase modulo $\pi$ to $9\times10^{-16}$ — an identity about the word, not a numerical accident of one kernel.

| shift $\frac{2\piϙ\tilde A_\Phi\cdot\Delta_\Phi\tilde R_\Phi}{h}$ | $\theta_{\mathrm{pha}}$ | rotor |
| --- | --- | --- |
| $+0.4$ | $+0.4000$ | $+e_t$ |
| $+1.2$ | $+1.2000$ | $+e_t$ |
| $+1.9$ | $-1.2416$ | $-e_t$ |
| $+3.1$ | $-0.0416$ | $-e_t$ |
| $-2.0$ | $+1.1416$ | $-e_t$ |
| $+4.0$ | $+0.8584$ | $-e_t$ |

Each row is exact to the printed places, and the flip is a property of the chart rather than a physical effect: a large constant potential flips the sign of the kernel's rotor, and the same kernel read on a word whose angle range differs shows the sign elsewhere. The invariant statement is that the local transformation moves the angle by $\frac{2\piϙ\Gamma}{h}$ and the potential by $-\tilde\nabla_\Phi\Gamma$ and leaves the scale, the boost and the rotor's invariant content alone; a transformation with a large $\Gamma$ flipping the rotor's sign is therefore not a counterexample to invariance but a relabelling within the chart.

### 3. In momentum space the boost is named by the covariant wavevector

Because each component of the connection is central, the coupled Green's function in a constant potential is the free one at the covariant wavevector: $\mathcal S_{\mathrm{gco},L}(\tilde\Upsilon_\Phi)=\mathcal S_L^{0}(\tilde\Upsilon_{\Phi,\mathrm{gco}})=\frac{\tilde\Upsilon_{\Phi,\mathrm{gco}}-i\nu_m}{\nu_m^{2}+\langle\tilde\Upsilon_{\Phi,\mathrm{gco}}\rangle_\natural}$, with $\langle\tilde\Upsilon_{\Phi,\mathrm{gco}}\rangle_\natural=|\vec\kappa|^{2}-\kappa_t^{2}$, $\frac{h}{2\pi}c\kappa_t=E+ϙcA_t$ and $\frac{h}{2\pi}\vec\kappa=\vec p-q\vec A$. On the mass shell $\tilde\Upsilon_{\Phi,\mathrm{gco}}\tilde\Upsilon_{\Phi,\mathrm{gco}}^{\natural}=-\nu_m^{2}$, so $\tilde\Upsilon_{\Phi,\mathrm{gco}}=i\nu_m\tilde U_{\Psi,\mathrm b}^{-2}$ and the boost factor of the kernel's word is the one the covariant wavevector names, at the reversed axis. The angle stays one of two values, because the numerator's norm $\langle\tilde\Upsilon_{\Phi,\mathrm{gco}}-i\nu_m\rangle_\natural$ is a real indefinite quadratic in the shifted components. Position space and momentum space must be kept apart: in position space the kernel is the free one times a central phase, in momentum space it is the free one at a shifted argument, and the two statements are about the same kernel and not about each other.

### 4. Two histories, the flux, and where the chart and the physics part

Two histories with the same endpoints differ by the central factor $e^{-\frac{2\pi iϙ\digamma_{\mathrm{flx}}}{h}}$, so interference is a phase and never a modulus; the check is exact for polygons, where the connection term of a loop is field strength times enclosed area to $2\times10^{-16}$. The consequence for the density: a charged particle's probability density in a field-free region does not respond to the potential, at any order, because the response is a phase common to all histories. Where the word fails and the amplitude does not: the angle's range is finite, so a flux larger in magnitude than $\pi\frac{h}{2\pi2ϙ}$ sends the angle round the branch cut and back into the range, after which the word's angle no longer grows with the flux and only the rotor's sign records the winding — the winding number is a sign in the word and a phase in the amplitude, and the phase is the one that is physical.

### 5. The semiclassical word, composition, and what the reading adds

For small $\frac{h}{2\pi}$ the phase is $\theta_{\mathrm{act}}=\frac{2\pi}{h}(S_0[x_{\mathrm{cl}}]+S_{\mathrm{gco}}[x_{\mathrm{cl}}])$ reduced into the word's range plus the Maslov constant $\arg(i^{-d/2})=-d\pi/4$, unchanged by the coupling because it comes from the Fresnel integral of the Gaussian. The scale is the van Vleck determinant of the Lorentz path and has no first-order response to the field strength, so the amplitude is blind to a weak field; the rotor is the transport along the Lorentz path, the path-ordered exponential of the six generators contracted with $F$ — the charge enters the angle and the scale, the spin enters the rotor, and the two never exchange roles. The word does not compose: the word of a product of kernels is not the product of the words, because the sum over intermediate points is an integral; on a two-Gaussian model over the full line the composed modulus is $\sqrt{\pi/(a+b)}=\sqrt{\pi/2.3}=1.169$, neither one nor the product of the two moduli, which is one, and the composed angle is $1.33$. The coupling neither helps nor hurts: adding a central phase multiplies the composed kernel by the sum of the two central phases and changes nothing else, and a field whose rotor factor were central would compose — the free Schrödinger kernel being that case. The reading adds the word-by-word account and builds no second integral, no measure and no fermionic statistics; the worldline integral is over commuting elements of $\mathbb B$ with the Grassmann spin in the spin factor, and the kernel in a general constant field strength is left open.

## Five-Sentence Summary

1. The connection adds a real number to the action, so a history's weight gains only an angle, with scale one, no boost and a rotor that is a sign.
2. In a field-free potential the kernel's word keeps its scale, boost and rotor up to a sign and shifts its angle by $-\frac{2\piϙ}{h}\tilde A_\Phi\cdot\Delta_\Phi\tilde R_\Phi$, checked to $10^{-15}$ over one hundred random elements.
3. A large constant potential wraps the angle past a quarter turn and flips the rotor's sign, a chart effect rather than a physical one.
4. In momentum space the kernel is the free one at $\tilde\Upsilon_{\Phi,\mathrm{gco}}$, so the boost is named by the covariant wavevector, and the flux between two histories is a phase with winding visible only as a rotor sign.
5. The scale is the van Vleck determinant with no first-order field response, the rotor is the transport along the Lorentz path, the word does not compose, and the coupling does not repair it.

## One-Sentence Version

Because the connection enters the weight as a real number, it can only turn the angle — leaving scale, boost and rotor alone until the word's finite range converts a large shift or a large flux into a rotor sign — while the amplitude responds to the field only at second order through the van Vleck determinant and to the flux as a phase.

## What This Simplification Omits

- The conventions section in full, the free article's placement-table derivation, the Maslov derivation, the open questions and the notation table.

Kept: the claim; the symbol list; the one-angle weight with the type-table reading and the conjugate lines; the field-free word with all four check tolerances and the wrap table; the momentum-space kernel with both components and the shell identity; the flux, the density statement and the wrap failure; and the semiclassical scale and rotor, the composition failure numbers and the coupling's neutrality.
