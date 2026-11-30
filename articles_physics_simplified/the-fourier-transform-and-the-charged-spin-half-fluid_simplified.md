# __The Fourier Transform and the Charged Spin-Half Fluid: A Phase Cannot Rotate a Rotor (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-charged-spin-half-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The whole of the coupling's action on a mode is a translation of its label — four numbers in every slot — and a translation of a label cannot reach the rotor, so a phase cannot rotate a rotor, the mode's loop invariant is a phase with the Lorentz factor the identity, and the force and the vorticity both vanish at a mode because the curvature is not a multiplier.

**Symbols:** $\tilde\Xi(x)=\tilde w(2\pi\vec\nu_\Phi)e^{-i\theta_{\mathrm{pwp}}}$ a mode with amplitude $\tilde w$ and $\theta_{\mathrm{pwp}}=2\pi\nu_t^{\prime}r_t^{\prime}-2\pi\vec\nu_\Phi\cdot\vec r$; $\tilde\Upsilon_\Phi$ the canonical wave-number element, $\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+\frac{ϙ}{h}\tilde A_\Phi$ the covariant one; $\tilde U_{\Psi,\mathrm b}$ the boost, $\tilde u_{\mathrm r}$ the rotor; $\nu_m=\frac{mc}{h}$ with $m$ the mass, $h$ the action quantum, $c$ the speed of light; $\tilde A_\Phi=ia_t^{\prime}e_t+\vec A$ with $a_t^{\prime},\vec A$ real, $ϙ$ the charge, $Γ_\imath$ the connection coefficients; $\mathcal H$ the loop invariant, $\digamma_{\mathrm{flx}}$ the enclosed flux, $\mathrm P\exp$ the path-ordered exponential; $\tilde V_\Phi=ic\tilde U_{\Psi,\mathrm b}^{-2}$ the velocity, $a_\imath$ the acceleration, $u_\jmath$ the velocity direction; $T_{\imath\jmath}$ the stress, $F_{\imath\jmath}$ the field strength, $\tilde F$ the curvature, $\omega$ the vorticity, $\varrho$ the scale, $u_\imath$ the vector-rung chart direction, $k_m$ the spinor-rung wave number.

## The Load-Bearing Ideas

### 1. The label is four numbers, and the rotor is outside it

A mode is a point of momentum space and a constant element of $\mathbb B_\Psi$, and the hinge identity $\tilde\Upsilon_{\Phi,\mathrm{gco}}=i\nu_m\tilde U_{\Psi,\mathrm b}^{-2}$ says three things at once: the label's norm is fixed at $-\nu_m^{2}$, so the label cannot rescale the density; the label is four numbers written as the norm $\nu_m$ times the boost's three; and the rotor $\tilde u_{\mathrm r}$ is not in the display at all. Since the covariant derivative is the derivative plus $\frac{2\pi iϙ}{h}\tilde A_\Phi$, at a constant connection a plane wave stays a plane wave with $\tilde\Upsilon_\Phi\mapsto\tilde\Upsilon_\Phi-\frac{ϙ}{h}\tilde A_\Phi$, a translation of four numbers. So the coupling's entire effect on a mode is a shift of the label's four numbers, and the amplitude, the rotor and the spin direction are outside the shifted object. The argument is a counting argument and not the algebraic one: the companion's type argument puts the connection in the phase and boost brackets, while here the carrier simply has no room for the rotor in a four-number label. The objection that a general connection gives a convolution, and a convolution can do anything, is answered by the same count: a convolution of the label is still a convolution of the label.

### 2. The loop invariant of a mode is a phase alone

The companion's loop invariant is $\mathcal H=\mathrm P\exp\oint(Γ_\imath+\frac{2\pi iϙ}{h}A_\imath)\mathrm dx_\imath=\mathcal H_{SL(2,\mathbb C)}\cdot\exp(\frac{2\pi iϙ\digamma_{\mathrm{flx}}}{h})$, a Lorentz transformation times a phase. At a mode the frame is constant, so $Γ_\imath=0$ and $\mathcal H_{SL(2,\mathbb C)}=1$, leaving $\mathcal H_{\text{mode}}=\exp(\frac{2\pi iϙ\digamma_{\mathrm{flx}}}{h})$: the frozen-frame sector's circulation is the phase, and the frozen-frame sector is exactly the set of modes. The $SL(2,\mathbb C)$ factor is the boost's and the rotor's transport, and both are constants at a mode; the $\mathbb C^{*}$ factor is the phase's, the one bracket a mode varies. Nothing in either factor is quantised: the phase is a real number modulo $2\pi$ and the Lorentz factor a continuous element — a mode's loop datum is a phase and not an integer.

### 3. Both slots translate, so a mode does not accelerate

The temporal slot shifts $\nu_t^{\prime}$ by $\frac{2\piϙa_t^{\prime}}{hc}$ and the spatial slots shift $\vec\nu_\Phi$ by $\frac{2\piϙ\vec A}{h}$, and neither is a rotation, a dilation or a turn. A mode's label is constant, so its velocity is constant, so with $\tilde V_\Phi=ic\tilde U_{\Psi,\mathrm b}^{-2}$ and $\tilde U_{\Psi,\mathrm b}$ constant the acceleration vanishes, $a_\imath=\sum_\jmath\varepsilon_\jmath u_\jmath\partial_\jmath u_\imath=0$. The companion's momentum balance $\sum_\jmath\partial_\jmath T_{\imath\jmath}=ϙ\sum_\jmath F_{\imath\jmath}J_\jmath+$ the free spin term is an equation between quantities a mode holds constant, so at a mode the Lorentz force $ϙ\sum_\jmath F_{\imath\jmath}J_\jmath$ vanishes identically. "The force takes the charge" is a statement about the label: the charge is a coefficient of the potential, the potential shifts the label, the label is the frame, so the force moves the velocity — while the spin does not turn. At a mode the connection is constant, so $\tilde F=0$ and the companion's vorticity $\omega=ϙF/m$ vanishes, and since a curvature is not a multiplier no mode carries a vorticity at all — the charged Schrödinger degeneration.

### 4. The four rungs share one invariant

| rung | the mode's label | what the representative does | the invariant |
| --- | --- | --- | --- |
| Schrödinger | $h\vec\nu_\Phi$ | shifts it | $\vec B$ |
| Klein–Gordon | $h\tilde\Upsilon_\Phi$ | shifts it | $\tilde F$ |
| spinor | $ik_m\tilde U_{\Psi,\mathrm b}^{-2}$ | shifts it | $\tilde F$ |
| vector | $\varrho u_\imath$ with $u$ constant | shifts it and turns the chart | the coupled field strength |

Every charged rung has one invariant object in the momentum-space reading, and it is the curvature. The scalar label has four numbers and no frame; the spinor label has four numbers and is the frame; the vector label has four numbers and is the field — so the spinor rung is the one rung whose label is exactly the frame, and the vector rung the one where the representative also turns the chart. A representative is a translation of a label, a translation cannot change a norm, and the norm is the invariant only when the label has nothing else in it; on the spinor rung the label has a great deal else in it.

### 5. Limits

The translation reading of the representative needs a constant connection, but the counting argument does not: it is a statement about the carrier. The loop-invariant identification is exact at a mode, while for a general field the invariant is the product and no statement is made about the size of either factor. The transform carries $\mathbb B_\Psi$-valued fields to $\mathbb B_\Psi$-valued fields: the label is an element of $\mathbb B_\Phi$ and the amplitude an element of $\mathbb B_\Psi$, and no step carries either out of its sector.

## Five-Sentence Summary

1. The hinge identity writes the covariant wave number as the mass norm times the boost, with the rotor absent, so the coupling shifts four numbers of the label and cannot touch the spin.
2. At a mode the loop invariant loses its Lorentz factor, leaving the phase $\exp(\frac{2\pi iϙ\digamma_{\mathrm{flx}}}{h})$, which is continuous and not an integer.
3. Both the temporal and spatial slots translate, so the velocity is constant, the acceleration and the Lorentz force vanish, and the vorticity $ϙF/m$ vanishes because a curvature is not a multiplier.
4. Across all four charged rungs the single invariant is the curvature, and only on the spinor rung is the label exactly the frame.
5. The counting argument holds for any connection while the translation reading needs a constant one, and no step carries a field out of its sector.

## One-Sentence Version

Because a mode's label is four numbers built from the mass norm and the boost with no rotor in it, the coupling can only translate that label, leaving the spin unturned, the loop invariant a bare phase, and the force and vorticity identically zero at a mode.

## What This Simplification Omits

- The conventions section in full, the objection's extended treatment, the open questions and the notation table.

Kept: the claim; the symbol list; the hinge identity and the counting argument; the loop invariant with both factors and the not-quantised clause; the two translating slots with the vanishing acceleration, force and vorticity; the four-rung table; and the three limits.
