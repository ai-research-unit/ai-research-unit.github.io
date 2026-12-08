# __The Klein Paradox in Biquaternionic Form (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-klein-paradox-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Klein paradox is the failure of the one-particle Dirac equation at a sufficiently steep electrostatic step — the reflection does not tend to one as the step grows — and the biquaternion framework does not resolve it but locates its three ingredients: the potential is a central scalar acting on the centre, the mass is the chirality-mixing term, and the mass shell has two roots, so the step can move a state from one root to the other while leaving the algebra's structure untouched.

**Symbols:** $\mathbb B=\mathbb C\otimes_\mathbb R\mathbb H$ the biquaternion algebra with $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_\imath^{2}=-e_t$; $\tilde\nabla_\Phi$ the corpus gradient; $\tilde A_\Phi=ia_t^{\prime}e_t$ the four-potential with $a_t^{\prime}$ its scalar component, $ξ$ the electrostatic potential, $ϙ$ the charge, $V$ the potential energy, $V_0$ the step height, $\mathrm H_{\mathrm{hvs}}$ the Heaviside step; $ϙξ(x)=V_0\mathrm H_{\mathrm{hvs}}(x)$; $E$ the total energy, $m$ the mass, $c$ the speed of light, $h$ the action quantum, $ν_\Phi$ the spatial wave number; $\tildeΞ_1,\tildeΞ_2$ the two spinor components; $k$ the incident momentum, $k_2$ the transmitted one, $α$ and $β$ the matching parameters, $r$ the reflection amplitude, $R$ the reflection coefficient, $T$ the transmission; $j^x$ the current; $\tilde P_\Phi$ the wave biquaternion, $\tilde\Upsilon_\Phi$ the four-wavevector; $L$ the well width, $a=L/2$, $n_{\mathrm w}$ the level number, $V_{\mathrm{cr},0}$ the critical depth, $ν_m=mc$ the mass wave number.

## The Load-Bearing Ideas

### 1. The potential is central, the mass is chiral

Minimal coupling inserts $D=\tilde\nabla_\Phi+2\pi iϙ\tilde A_\Phi=\tilde\nabla_\Phi-2\piϙ a_t^{\prime}e_t$: the added term is a central scalar multiple of $e_t$, the algebraic statement that an electrostatic potential couples to the scalar slot and not to the state module — it cannot rotate, mix or relatively phase the two parts of the field. A step is $ϙξ(x)=V_0\mathrm H_{\mathrm{hvs}}(x)$, constant on each half-line and discontinuous at $x=0$, with $V_0>0$ for a barrier repelling the electron; on each half-line the covariant derivative is a constant shift of the gradient. The converse step is the mass: because the mass is the chirality-mixing term of the pair, a position-dependent mass shifts no frequency and cannot exchange the two mass-shell roots. Reduced along one axis for a spin state along the motion, the equation becomes $i\frac{1}{2\pi}c\frac{\partial\tildeΞ_2}{\partial x}=[E-mc^{2}-V(x)]\tildeΞ_1$ and $i\frac{1}{2\pi}c\frac{\partial\tildeΞ_1}{\partial x}=[E+mc^{2}-V(x)]\tildeΞ_2$, with $(E,V(x))$ the total energy and potential energy.

### 2. The matching, and the coefficients

Incident side: $2πν_\Phi=\frac{2π\sqrt{E^{2}-m^{2}c^{4}}}{c}$, real for $E>mc^{2}$, with $\tildeΞ_{\mathrm I}=\exp(ikx)\binom{1}{α}+r\exp(-ikx)\binom{1}{-α}$ and $α=\sqrt{\frac{E-mc^{2}}{E+mc^{2}}}$, so $0<α<1$ for a massive particle and $α\to1$ in the massless limit. Far side: $k_2=-\frac{2π\sqrt{(V_0-E)^{2}-m^{2}c^{4}}}{c}$ and $\tildeΞ_{\mathrm{II}}=t\exp(ik_2x)\binom{1}{1/β}$ with $β=\sqrt{\frac{V_0-E-mc^{2}}{V_0-E+mc^{2}}}$, the sign of $k_2$ chosen so the transmitted wave carries current to the right when $V_0-E>mc^{2}$ — the Klein region, where the energy measured from the top of the step exceeds $mc^{2}$. Continuity gives $1+r=t$ and $α(1-r)=t/β$, hence $r=\frac{αβ-1}{αβ+1}$, $R=r^{2}=(\frac{αβ-1}{αβ+1})^{2}$ and $T=1-R=\frac{4αβ}{(αβ+1)^{2}}$. The current of the reduced equation is $j^{x}\propto\operatorname{Re}(\tildeΞ_1^{*}\tildeΞ_2)$, so the incident flux is $2α$, the reflected $2αr^{2}$ and the transmitted $\frac{2}{β}t^{2}$; the balance $2α(1-r^{2})=\frac{2}{β}t^{2}$ was verified exactly on the cases below, so this $T$ is the genuine current transmission and no flux is lost.

### 3. The paradox, and the branch exchange

Two features distinguish this from the non-relativistic step. The reflection does not tend to one as the step grows: $β$ is bounded above by one and $\lim_{V_0\to\infty}R=(\frac{α-1}{α+1})^{2}$ and $\lim_{V_0\to\infty}T=\frac{4α}{(α+1)^{2}}$, both strictly between zero and one for $0<α<1$ — the step becomes more transparent as it grows, not less. And in the massless limit $α=β=1$ exactly, so $r=0$, $R=0$, $T=1$. The free mass shell $\tilde P_\Phi\tilde P_\Phi^{\natural}=-m^{2}c^{2}$ with $\tilde\Upsilon_\Phi=i\frac{ω}{c}e_t+\vec e_x2πν_\Phi$ has two roots $ω=2π\pm\sqrt{k^{2}c^{2}+m^{2}c^{4}}$, the particle and the antiparticle; under the central shift the covariant frequency maps $ω\mapsto ω-2πϙξ$ with $ω-2πϙξ<0$, which is the algebraic content of the phrase "the far side is reached by an antiparticle". The resolution of the paradox is a matter of particle number, not of the algebra: a current conservation law with the transmitted current carried by a state of negative frequency relative to the step requires pair creation, which no one-particle equation can state. Stated plainly: the framework transcribes the Klein problem and locates its three ingredients, but it does not resolve the paradox; any claim that the complexification or the sector split dissolves it would be false, since the one-particle equation has the same coefficients here as in the standard treatment. What it adds is the sharp statement of why the resolution is needed: only the occupation of the roots, a field-theoretic datum, can say what the exchange means.

### 4. The same exchange for a bound level

The step and the well are one mechanism: confine the strong-potential region and the same branch crossing appears as a bound level diving into the lower continuum. For $ϙξ(r_x)=-V_0$ inside $|r_x|<L/2$ and zero outside, with $a=L/2$, continuity gives $\frac{ν_{\Phi,\mathrm{ev}}}{E+mc^{2}}=\frac{ν_{\Phi,\mathrm w}\tan(ν_{\Phi,\mathrm w}a)}{E+V_0+mc^{2}}$ and $\frac{ν_{\Phi,\mathrm{ev}}}{E+mc^{2}}=-\frac{ν_{\Phi,\mathrm w}\cot(ν_{\Phi,\mathrm w}a)}{E+V_0+mc^{2}}$, with no approximation entering. At the threshold the decay constant vanishes while $E+mc^{2}$ vanishes faster, so the conditions reduce to $\cos(2πν_{\Phi,\mathrm w}a)=0$ and the critical depth is $V_{\mathrm{cr},0}=mc^{2}[1+\sqrt{1+(\frac{n_{\mathrm w}π}{2πν_mL})^{2}}]$, depending on $n_{\mathrm w}$ and $L$ only through the ratio $n_{\mathrm w}/(ν_mL)$. The matching conditions were solved numerically and the closed form confirmed:

| $ν_mL$ | $n_{\mathrm w}=1$ | $n_{\mathrm w}=2$ | $n_{\mathrm w}=3$ | excess at $n_{\mathrm w}=1$ |
| --- | --- | --- | --- | --- |
| $5$ | $2.181010$ | $2.605969$ | $3.133789$ | $0.181010$ |
| $10$ | $2.048187$ | $2.181010$ | $2.374141$ | $0.048187$ |
| $20$ | $2.012262$ | $2.048187$ | $2.105471$ | $0.012262$ |
| $40$ | $2.003080$ | $2.012262$ | $2.027383$ | $0.003080$ |
| $\infty$ | $2$ | $2$ | $2$ | $0$ |

Below the threshold the level is a normalizable state of the well; at it the level is degenerate with the lower continuum; above it there is no normalizable state.

### 5. The worked case

With $E=2mc^{2}$ and masses in units of $m$, momenta in $mc$, energies in $mc^{2}$:

| $V_0/m$ | $β$ | $r$ | $R$ | $T$ |
| --- | --- | --- | --- | --- |
| $5$ | $0.707107$ | $-0.420204$ | $0.176571$ | $0.823429$ |
| $10$ | $0.881917$ | $-0.325227$ | $0.105773$ | $0.894227$ |
| $100$ | $0.989847$ | $-0.272679$ | $0.074354$ | $0.925646$ |
| $\infty$ | $1$ | $-0.267949$ | $0.071797$ | $0.928203$ |

The reflection decreases as the step rises, from $0.177$ at $V_0=5m$ to $0.072$ in the infinite-step limit, instead of approaching one; for $m=0$ the same computation gives $α=β=1$, $r=0$, $R=0$, $T=1$ exactly, independent of $V_0$. Both statements are the standard ones, reproduced in the framework's notation; the conserved current is the material-sector object $\tilde J_\Phi=icj_0e_t+\vec j\in\mathbb B_\Phi$. Open questions remain: the biquaternion form of the pair-creation source; how Sauter's smoothing over a Compton wavelength enters; the sector of the transmitted component; the graphene transcription of a massless $p$–$n$ junction; and whether the strong-field scale, of order $5\times10^{-44}$$ and realised only for very heavy nuclei or near horizons, is reachable.

## Five-Sentence Summary

1. An electrostatic potential enters as a central scalar, so it acts on the centre and cannot mix the field's parts, while a position-dependent mass would be the chirality-mixing case and shifts no frequency.
2. Matching two-component plane waves at the step gives $R=(\frac{αβ-1}{αβ+1})^{2}$ and $T=\frac{4αβ}{(αβ+1)^{2}}$, with the current balance verified exactly.
3. The paradox is that $R$ falls to $(\frac{α-1}{α+1})^{2}$ as the step grows and vanishes exactly for $m=0$, so the step becomes more transparent instead of more opaque.
4. The mechanism is the two-rooted mass shell: the central shift takes $ω$ to $ω-2πϙξ$ below zero, which is an antiparticle on the far side, and the same crossing causes a bound level to dive at $V_{\mathrm{cr},0}=mc^{2}[1+\sqrt{1+(\frac{n_{\mathrm w}π}{2πν_mL})^{2}}]$ with the values tabulated.
5. The framework transcribes rather than resolves the problem, since the resolution is pair creation and requires a many-particle space; its contribution is to state sharply why that resolution is needed.

## One-Sentence Version

The Klein step in biquaternion form exposes the paradox exactly — reflection falling to $(\frac{α-1}{α+1})^{2}$, perfect transmission at $m=0$, and a bound level diving at a computable critical depth — while locating the three ingredients of the problem without resolving it, since the resolution is pair creation and no one-particle equation in any algebra can supply that.

## What This Simplification Omits

- The conventions restatement, the derivation of the current and the exact flux verification, the full dive discussion, the five open questions in full, the notation table, the further-reading list and the summary's restatement.

Kept: the claim; the symbol list; the central-potential and chirality-mass statement with the reduced pair; the matching and both coefficients with the current balance; the two paradox features, the branch exchange and the explicit non-resolution; the bound-level conditions with the critical-depth formula and table; and the worked-case table with the massless limit and the open questions in brief.
