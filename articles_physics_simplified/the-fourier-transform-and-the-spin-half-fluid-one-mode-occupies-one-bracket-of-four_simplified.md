# __The Fourier Transform and the Spin-Half Fluid: One Mode Occupies One Bracket of Four (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-spin-half-fluid-one-mode-occupies-one-bracket-of-four.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A mode of the Dirac field occupies one of the four brackets of the polar decomposition and leaves the other three constant, so the fluid it carries is a rigid body in uniform translation with a fixed orientation — and the three varying data of that fluid, the vorticity, the spin precession and the Gordon magnetisation current, are all inter-mode, vanishing at a mode and appearing only in a superposition.

**Symbols:** $\tilde\Xi$ the field, $\tilde w(2\pi\vec\nu_\Phi)$ a mode's amplitude in $\mathbb B_\Psi$, $\theta_{\mathrm{pwp}}=2\pi\nu_t^{\prime}r_t^{\prime}-2\pi\vec\nu_\Phi\cdot\vec r$ the plane-wave angle; the word $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ with scale $\varrho>0$, phase $\theta_{\mathrm{pha}}$, boost $\tilde U_{\Psi,\mathrm b}$ with rapidity $\theta_{\mathrm{rpd}}$ and axis, rotor $\tilde u_{\mathrm r}$ with angle $\theta_{\mathrm{axr}}$ and axis; $\rho_{\mathrm{num}}=\varrho^{2}$ the density; $\tilde V_\Phi=ic\tilde U_{\Psi,\mathrm b}^{-2}$ the velocity, $\vec s$ the spin direction; $\tilde J_\Phi$ the current, $M_{\imath\jmath}$ the magnetisation bilinear; $\omega_{\imath\jmath}$ the vorticity form; $\nu_m=\frac{mc}{h}$ with $m$ the mass, $h$ the action quantum, $c$ the speed of light; $\Delta_\Phi$ the mode separation.

## The Load-Bearing Ideas

### 1. Three brackets constant, one carrying the label

| bracket | what the mode does with it | what the fluid reads |
| --- | --- | --- |
| scale $\ln\varrho$ | constant | the density $\rho_{\mathrm{num}}=\varrho^{2}$ |
| central phase $\theta_{\mathrm{pha}}$ | carries $-i\theta_{\mathrm{pwp}}$ | the action, and nothing else |
| boost $\theta_{\mathrm{rpd}}$ and axis | constant | the velocity $\tilde V_\Phi=ic\tilde U_{\Psi,\mathrm b}^{-2}$ |
| rotor $\theta_{\mathrm{axr}}$ and axis | constant | the spin direction $\vec s$ |

A mode is a point of momentum space, one element of $\mathbb B_\Psi$ attached to it, and nothing else: $\tilde\Xi(x)=\tilde w(2\pi\vec\nu_\Phi)e^{-i\theta_{\mathrm{pwp}}}$. Read through the word, that display says three factors are constants and the fourth is the label, and the three constant brackets are exactly the three the fluid reads its data from — so a mode's fluid is constant in every datum the fluid article uses, which is the frozen-frame degeneration. The count is the polar article's: eight real components split as four constants and four labels.

### 2. The current of a mode, and the invisible magnetisation term

The current of a mode is a constant times its density exactly: $\tilde J_\Phi=\rho_{\mathrm{num}}ic\tilde U_{\Psi,\mathrm b}^{-2}$ with $M_{\imath\jmath}$ constant and $\sum_\jmath\partial_\jmath M_{\imath\jmath}=0$. The magnetisation current of a mode is the divergence of a constant bilinear, so it vanishes identically, and the Gordon decomposition's second term is invisible to a mode. The mode space is therefore the space on which the fluid's velocity equals the current over the density, and no superposition is.

### 3. The vorticity is inter-mode, and this is the measurement

The vorticity 2-form is the antisymmetrised gradient of the frame element, and a constant frame has none, so a mode is irrotational and the question is what a superposition does. On a grid of sixty-four events with lengths in units of $1/\nu_m$ and momenta in units of $mc$, one mode at $2\pi\vec\nu_\Phi=(0.6,0)$ gave $\max|\nabla\times\vec v|=3.8\times10^{-17}$, while a two-mode superposition at separations $\Delta_\Phi=0.2$, $0.4$ and $0.6$ gave $1.03\times10^{-2}$, $1.14\times10^{-1}$ and $7.63\times10^{-1}$, with the density's range moving from $5.131$ to $7.560$, from $1.013$ to $7.563$, and from $0.171$ to $7.554$. The vorticity and the density's modulation grow together, and both grow with the separation, which is what the Gordon form predicts, since the magnetisation term carries the momentum transfer as a factor. The objection that a two-mode superposition is a special field is answered by the fact that the transform of a general solution is a superposition of modes; and the check was run on $\tilde J_\Phi/\rho_{\mathrm{num}}$, not on the frame's own velocity, so what the frame's velocity does is not settled by this measurement.

### 4. The spin precession is inter-mode too, and the distinction is empty here

The rotor is constant at a mode, so the spin direction is constant and a mode does not precess: the spin element is $\rho_{\mathrm{num}}^{1/2}(\frac{h}{2\pi 2})i\vec s$, with both factors constant. The consequence in fluid words is a missing equation: the spin-half fluid's transport law says how $\vec s$ turns along the flow, and at a mode the flow's parameter is the phase's and the turning is absent. The spin direction is invariant and the vorticity is not, and the modes do not see the difference: at this rung there is no redundancy and the distinction is empty, whereas at the charged rung it is not.

### 5. What the transform leaves of the word

A mode's transform leaves four constants, one label and one sign, and the fluid reads the seven numbers as a density, a velocity and a direction. The density becomes a constant determined by $|\tilde w|$ where the general field has a function with the interference term; the velocity a constant unit where the general field has three parameters at each event; the vorticity $0$ where the general field has the frame's antisymmetrised gradient; the spin a constant unit vector where the general field has two parameters at each event; and the holonomy on a loop becomes $1$ where the general field has a Lorentz element. The last row says what a mode is in the transport language: the loop invariant of the spin-half fluid is a Lorentz element and a mode's is the identity, because the frame does not turn. The mass and the connection are the two mixers, and they mix different things: the mass is diagonal in momentum and off-diagonal in the part label, fixing the dispersion at a mode and coupling the parts, while the connection mixes modes. The limits are three: the mode reading needs the mass and any connection constant; the vorticity table is three rows and one pair of wave numbers, establishing the vanishing of the diagonal and the growth with separation, not a law; and the transform carries $\mathbb B_\Psi$-valued fields to $\mathbb B_\Psi$-valued fields, the amplitude at a wave number being one element of the spinor carrier at one point of momentum space.

## Five-Sentence Summary

1. A mode puts the scale, the boost and the rotor at constants and carries the label in the phase, so its fluid is rigid and uniformly translated with a fixed orientation.
2. Its current is the density times a constant velocity, its magnetisation bilinear has zero divergence, and the Gordon decomposition's second term is invisible.
3. Its vorticity is $3.8\times10^{-17}$ where a two-mode superposition at separations $0.2$, $0.4$, $0.6$ gives $1.03\times10^{-2}$, $1.14\times10^{-1}$, $7.63\times10^{-1}$.
4. Its spin does not precess, so the transport law has no content at a mode, and the distinction between invariant spin and non-invariant vorticity is empty at this rung.
5. The transform leaves four constants, one label and one sign, with the loop holonomy the identity, and the mass and the connection mix different things.

## One-Sentence Version

A mode fills exactly one bracket of the four-fold word and leaves the rest constant, so its fluid has no vorticity, no spin precession and no magnetisation current, all three of those being inter-mode effects that the measurement puts at $10^{-17}$ at a mode against $10^{-2}$ to $10^{-1}$ for a superposition.

## What This Simplification Omits

- The conventions section in full, the objection's extended answer, the open questions and the notation table.

Kept: the claim; the symbol list; the bracket table with the eight-parameter count; the mode current and the invisible Gordon term; the vorticity measurement with all its numbers and its guard; the spin precession and the empty distinction; and the transform's leftovers with the two mixers and the three limits.
