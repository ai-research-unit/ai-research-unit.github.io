# __The Fourier Transform and the Coupled Dirac Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-coupled-dirac-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In momentum space the kinetic term is diagonal in every setting because a derivative is a multiplier, the mass is diagonal in momentum but off-diagonal in the part label because it carries no wave number, and the coupling alone mixes wave numbers — so a mode's word has four constants and no momentum dependence, and mode mixing is a statement about the connection's profile's smoothness and not about its size.

**Symbols:** $\tilde\Xi$ the field with parts $\tilde\Xi_R,\tilde\Xi_L$, $\tilde\Xi_0$ a mode's amplitude with word $\tilde\Xi_0=r_0e^{i\theta_0}\tilde U_{\Psi,\mathrm b,0}\tilde u_{\mathrm r,0}$; $\tilde\nabla_\Phi$ the gradient, $\tilde\nabla_{\mathrm{gco},\Phi}$ the covariant derivative with connection $\tilde A_\Phi$ and charge $ϙ$; $\tilde\Upsilon_\Phi=2\pi i\nu_t^{\prime}e_t+2\pi\vec\nu_\Phi$ the wave-number element, $\nu_m=\frac{mc}{h}$ the mass wave number with $m$ the mass, $h$ the action quantum, $c$ the speed of light; $\natural$ the quaternion conjugate and norm pairing $\langle\cdot\rangle_\natural$; $\theta_{\mathrm{pha}}$ the phase angle, $\varrho$ the scale; $\digamma_{\mathrm{cph}}=\exp(i\theta_{\mathrm{cph}})$ the central phase with $\theta_{\mathrm{cph}}$ its angle; $\mathcal D(\tilde\Upsilon_\Phi)$ the symbol; $\Delta_\Phi$ the mode separation and $G$ the profile's transform.

## The Load-Bearing Ideas

### 1. A mode is a point plus one element, and its word has no momentum

A single mode is the field $\tilde\Xi_0\exp(i\theta_{\mathrm{pha}})$, whose transform is supported on the single wave number, so the amplitude $\tilde\Xi_0$ carries a word $r_0e^{i\theta_0}\tilde U_{\Psi,\mathrm b,0}\tilde u_{\mathrm r,0}$ with four constants and no momentum dependence at all. A superposition has no single word, because a superposition is not an N-regular element — so the polar variables describe one mode at a time, and that is why the polar reading here is a per-mode reading. In that word the kinetic bracket becomes the label: the parent's $i\partial_\imath\theta_{\mathrm{pha}}+\frac{2\pi iϙ}{h}A_\imath$ becomes the wave number itself. The scale bracket has no share of the connection — the scale is a real central scalar and a central imaginary element cannot produce one — and the check is exact: over one hundred random amplitudes multiplied by a central phase, the norm changed exactly as $\langle\tilde\Xi_0\rangle_\natural\mapsto e^{2i\theta_{\mathrm{cph}}}\langle\tilde\Xi_0\rangle_\natural$. The boost is read from $\tilde\Xi\tilde\Xi^{*}$, invariant under a central phase, with change $5.3\times10^{-15}$ over the same one hundred draws; the rotor is not read from $\tilde\Xi^{\natural}\tilde\Xi$ alone, since both frames appear in it, but the ratio $\tilde\Xi^{\natural}\tilde\Xi/\langle\tilde\Xi\rangle_\natural$ is invariant. The connection's spatial slot adds to the boost bracket, which is the derivative of the boost along the path, so the potential changes the rate at which the frame turns and not the frame at an event — in momentum space it shifts the velocity and leaves the spin orientation of the amplitude alone.

### 2. The kinetic term is diagonal in every setting — and that is the stronger statement

The derivative's symbol $2\pi i\tilde\Upsilon_\Phi$ is a multiplier at each wave number with no coupling between different ones, and the statement holds with or without a connection because the connection is a separate summand. The weaker statement must not be substituted: it would be wrong to say the kinetic term is diagonal only in the constant setting, because the diagonal character belongs to the derivative, and what spoils diagonality is the coupling — the other summand.

### 3. The mass is diagonal in momentum and off-diagonal in the part label

The symbol is $\mathcal D(\tilde\Upsilon_\Phi)=\begin{pmatrix}-2\pi\nu_m & 2\pi i\tilde\Upsilon_\Phi^{\natural}+\frac{iϙ}{h}\tilde A_\Phi^{\natural}\\ 2\pi i\tilde\Upsilon_\Phi+\frac{iϙ}{h}\tilde A_\Phi & -2\pi\nu_m\end{pmatrix}$, with both diagonal entries the same real central number and no wave number in either. The mass therefore cannot mix two wave numbers, because it carries none, and it does mix the two parts, because it multiplies one into the other — two independent halves, and both are checked: the equality of the diagonal blocks held at deviation $0.0$ over twenty random momenta and masses. Composing the two members gives $2\pi i\tilde\Upsilon_\Phi^{\natural}2\pi i\tilde\Upsilon_\Phi=4\pi^{2}\nu_m^{2}$, and the determinant is the shell.

### 4. The coupling alone mixes wave numbers, and the mixing is about smoothness

| profile of $\tilde A_\Phi$ | occupied modes out of $64$ |
| --- | --- |
| constant | $1$, median coefficient $3.6\times10^{-16}$ of the peak |
| smooth bump of width $0.6$ | $17$ |
| spike of one sample | $63$ |
| linear | all $64$, envelope $38.4$ to within $1.3\%$ over $\Delta_\Phi=1,\dots,8$ |

The count used a grid of sixty-four samples and one input mode at index eleven. A constant profile has a delta for a transform, so the convolution reproduces the mode; a smooth profile has a narrow transform, so it mixes a few neighbours; a spike has a nearly flat transform, so it mixes everything; a linear profile has a transform that is a derivative of a delta, so the coupling falls as the inverse of the separation. The mixing is a statement about the profile's smoothness and not about its size: a strong constant connection mixes nothing and a weak spiky one mixes everything. What the mixing does to the word is nothing — a mixed state is a superposition, a superposition is not an N-regular element with one word, and the polar variables describe one mode at a time — and what it does to the spectrum is relocate weight, since each occupied mode carries its own amplitude and its own four constants and the coupling distributes weight across modes without changing any of them.

### 5. Redundancy, the curvature, and the limits

Redundancy is the only rearrangement that leaves the equation fixed: with $\theta_{\mathrm{cph}}$ linear the multiplication is a translation of the support by $\vec\nabla_\Phi\theta_{\mathrm{cph}}$, so the count of occupied modes is unchanged, while with $\theta_{\mathrm{cph}}$ quadratic the multiplication is a convolution, the count grows, and the spectrum is rearranged rather than moved. The invariant object that decides which case one is in is the curvature: a connection that is a gradient has zero field strength and can be set to a constant, hence to a multiplier, while a connection with nonzero field strength cannot be removed by any choice of $\Gamma$. The parent's two settings are the two cases, the constant potential solved in closed form being the zero-curvature case whose mixing is removable. So "redundancy is the only source of mode mixing" reads precisely: every mixing pattern a local transformation can remove is removed exactly when the curvature vanishes, and the remainder is not removable. The limits: the multiplier claim needs a constant connection, the count of mixed modes needs nothing; the abelian component form is what lets the covariant derivative separate, since a non-abelian connection would add a commutator; the order of the operator is the companion article's question and not this one's; and no step carries a field out of its sector.

## Five-Sentence Summary

1. A mode's amplitude carries a word of four constants with no momentum dependence, and a superposition has no single word, so the polar reading is per-mode.
2. The kinetic term is diagonal in momentum in every setting because a derivative is a multiplier, and the coupling is what spoils diagonality.
3. The mass is diagonal in momentum and off-diagonal in the part label, its two diagonal entries equal at deviation $0.0$ over twenty random momenta and masses, and its determinant is the shell.
4. The coupling mixes modes exactly when the connection depends on position, with one mode of $64$ for a constant profile and all $64$ for a linear one, and the mixing is about the profile's smoothness rather than its size.
5. A linear phase translates the support and a quadratic one re-superposes it, the curvature decides which case one is in, and the zero-curvature case is exactly where the mixing is removable.

## One-Sentence Version

In momentum space the derivative and the mass are diagonal and only the connection mixes wave numbers, so a mode's word is constant, the mixing tracks the smoothness of the connection's profile rather than its strength, and the curvature alone decides which mixing a local transformation can remove.

## What This Simplification Omits

- The conventions section in full, the open questions and the notation table.

Kept: the claim; the symbol list; the per-mode word with the scale and boost checks and the connection's landing place; the two diagonal statements with the weaker-statement warning; the symbol matrix with the deviation check and the shell; the mixing table with its envelope and the word/spectrum consequences; and the redundancy, curvature and limits.
