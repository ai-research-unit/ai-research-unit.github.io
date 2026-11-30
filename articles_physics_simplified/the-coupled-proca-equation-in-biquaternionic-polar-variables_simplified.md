# __The Coupled Proca Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-coupled-proca-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Substituting the four-factor polar word $\tilde A=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rpd}},\hat u_{\mathrm b})\tilde u_{\mathrm r}(\theta_{\mathrm{axr}},\hat u_{\mathrm r})$ into the coupled Proca equation makes the connection enter the logarithmic derivative as one central scalar per slot — two slots only, the temporal one real and the spatial ones imaginary — so that the local transformation is literally the translation of one coordinate, the equation becomes a second-order contraction with the field's own frame, and the mass term depends on the frame's non-Lorentz part.

**Symbols:** $\tilde A$ the potential; $\varrho>0$ the scale, $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$ the phase, $\theta_{\mathrm{rpd}}\ge0$ the boost rapidity with axis $\hat u_{\mathrm b}\in S^{2}$, $\theta_{\mathrm{axr}}\in[0,2\pi]$ the rotor angle with axis $\hat u_{\mathrm r}\in S^{2}$; $\tilde U$ the boost factor, $\tilde u$ the rotor; $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial/\partial R_\imath+\frac{2\pi iϙ}{h}A_\imath$ the covariant derivative with charge $ϙ$, connection components $A_\imath$, action quantum $h$; $\natural$ quaternion conjugation, $\operatorname{Sc}$ scalar part; $\tilde A_\Phi=i a_t^{\prime}e_t+\vec A$ the material connection; $\kappa_t,\vec\kappa$ the covariant wave quantities, $E$ the energy, $\vec p$ the momentum; $\digamma_{\mathrm{cph}}=\exp(i\vartheta_{\mathrm{cph}})$ a constant central unit; $\Gamma_\imath=\tilde U^{-1}\partial_\imath\tilde U$, $\rho_\imath=\tilde u^{-1}\partial_\imath\tilde u$ the frame shares; $c$ the speed of light.

## The Load-Bearing Ideas

### 1. The word, and why it differs from the free one

The substitution is the four-factor word with eight real parameters, and it is exact on its domain: the rotor angle's range is closed at $2\pi$ because at $\theta_{\mathrm{axr}}=2\pi$ the rotor is $-e_t$, and without that endpoint the word misses every element whose rotor factor is $-e_t$, the negative real axis $-\varrho e_t$ among them. The word is not the free article's: the free Proca field is real, its word has two factors and four parameters, and it splits into two branches according to the sign of the Minkowski square; here the carrier is complex and the phase is a coordinate.

### 2. The covariant logarithmic derivative: four brackets, two slots touched

Differentiating the word and dividing by it, then adding the connection, gives $\tilde A^{-1}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde A=\frac{\partial_\imath\varrho}{\varrho}+i\partial_\imath\theta_{\mathrm{pha}}+\tilde u^{-1}\Gamma_\imath\tilde u+\rho_\imath+\frac{2\pi iϙ}{h}A_\imath$, with $\Gamma_\imath=\tilde U^{-1}\partial_\imath\tilde U$ and $\rho_\imath=\tilde u^{-1}\partial_\imath\tilde u$. The terms have four different algebraic types, and the connection's contribution is separable — one central scalar per component, added after the differentiation, with no effect on the others:

| bracket | type | does the connection enter? |
| --- | --- | --- |
| $\partial_\imath\varrho/\varrho$ | real central scalar | no |
| $i\partial_\imath\theta_{\mathrm{pha}}$ | central imaginary number | yes, and in this slot only as a shift |
| $\tilde u^{-1}\Gamma_\imath\tilde u$ | Hermitian vector conjugated by the rotor | no |
| $\rho_\imath$ | real vector part | no |

The temporal slot's share is $\frac{2\pi iϙ}{h}A_t=-\frac{2\piϙ}{h}a_t^{\prime}$ for a material connection, a real central number, while the spatial slots' shares are imaginary — the two are not the same type. The physical reading is the four-momentum shift and nothing else at this order: $\frac{h}{2\pi}c\kappa_t=E+ϙca_t^{\prime}$ and $\frac{h}{2\pi}\vec\kappa=\vec p-q\vec A$, with $E=-\frac{h}{2\pi}c\,\partial\theta_{\mathrm{pha}}/\partial r_t^{\prime}$ and $\vec p=\frac{h}{2\pi}\nabla\theta_{\mathrm{pha}}$ the free readings. The type statement does not say the potential cannot affect the frame; it says it cannot at the level of the logarithmic derivative.

### 3. The local transformation is a phase translation

For a constant central unit $\digamma_{\mathrm{cph}}$, $\tilde A_2=\varrho e^{i(\theta_{\mathrm{pha}}+\vartheta_{\mathrm{cph}})}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, exactly, with the other seven parameters fixed — the check is exact to $10^{-16}$ — because $\digamma_{\mathrm{cph}}$ is central, passes to the left through the whole word and multiplies the leftmost factor, whose argument is additive. For a pure connection $A_\imath=\partial_\imath\Lambda$ the added term is $\frac{2\pi iϙ}{h}\partial_\imath\Lambda$, so $i\partial_\imath\theta_{\mathrm{pha}}+\frac{2\pi iϙ}{h}A_\imath=i\partial_\imath(\theta_{\mathrm{pha}}+\frac{2\piϙ}{h}\Lambda)$: the whole effect of the potential is absorbed by a reparameterisation of one coordinate, which is the polar statement of local invariance — a statement about the angle and not about the field. The one caveat is that a finite shift may carry the angle outside $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$, where the word's first factor is no longer in normal form.

### 4. The equation in the chart, and the mass term

Eliminating the field strength makes the equation second order, and in the chart $\tilde A^{-1}(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde A=\sum_\imath(\tilde A^{-1}e_\imath^{\natural}\tilde A)\tilde\nabla_{\mathrm{gco},\Phi,\imath}(\tilde A^{-1}\tilde\nabla_{\mathrm{gco},\Phi}\tilde A)+(\text{frame derivative terms})$: the second-order operator becomes the first-order brackets contracted with the units as the field's own frame sees them, $\tilde A^{-1}e_\imath^{\natural}\tilde A$ — the four conjugated units are the field's own tetrad, so the contraction is with a field-dependent frame. The mass term's invariant length is a function of the scale and the four frame angles: with the rotor trivial the length is the square of the scale, $\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})=\varrho^{2}$ whenever $\theta_{\mathrm{axr}}=0$, for every rapidity and every boost axis, to $10^{-14}$ over random draws, because the boost is a Lorentz transformation of the four-vector and the invariant length is Lorentz invariant; and with the rotor engaged but its axis parallel or antiparallel to the boost's, the rapidity costs nothing. The general value is not displayed as a closed expression in the six angles — it is the scalar part of a product of four units, and the article states the exact reduction to $\operatorname{Sc}(\tilde u^{-2}\tilde U^{-2})$ and the value $\varrho^{2}$ on the collinear locus. The trace of the equation is the covariant Lorenz condition $\operatorname{Sc}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A)=0$, one real equation among the eight, built from the scale and phase brackets.

### 5. What the chart shows and what it hides

It shows the count — eight parameters, eight components, the four-factor word matching the four types of the logarithmic derivative; the phase as the argument of the norm, with the free article's discrete sign as its real slice; the connection's location in two central slots; the local transformation as one coordinate's translation; and the mass term's dependence on the frame's non-Lorentz part with its independence of the rapidity on the collinear locus. It hides the constraint structure, because the Proca field is second order in the material time and no momentum vanishes identically, so there is no primary constraint to exhibit; it hides the field strength, a derived object built from the brackets and the frame's conjugation whose bilinear dependence on the connection the chart does not simplify; and it hides the current, whose chart expression is longer than the element form's without being more informative. The honest ledger: the chart is a coordinate system whose virtue is that the symmetry group becomes one visible coordinate and the coupling becomes four visible slots, and whose cost is that the equation becomes a longer expression in more variables.

## Five-Sentence Summary

1. The four-factor word carries eight parameters and is exact on its domain, with the rotor angle closed at $2\pi$ so that no element is missed.
2. The logarithmic derivative splits into four brackets, and the connection enters two of them, shifting the four-momentum and touching the frame nowhere at that level.
3. A central phase multiplies the word as a translation of one coordinate, exact to $10^{-16}$, with a pure connection absorbed by reparameterising the phase.
4. The chart's equation is second order and contracts the brackets with the field's own tetrad, while the mass term equals $\varrho^{2}$ to $10^{-14}$ when the rotor is trivial and is rapidity-independent on the collinear locus.
5. The chart shows the count, the phase's role, the connection's two slots and the symmetry, and hides the constraint structure, the field strength and the current.

## One-Sentence Version

In polar variables the coupled Proca equation's connection sits in two central slots of one logarithmic derivative, making local symmetry a translation of the phase coordinate and the equation a contraction with a field-dependent frame, at the cost of hiding the constraint structure that the operator formulation keeps visible.

## What This Simplification Omits

- The detailed algebra of the frame shares $\Gamma_\imath,\rho_\imath$, the open questions, the derivation of the mass-term reduction, and the notation table.

Kept: the claim; the symbol list; the word with its ranges and the $2\pi$ endpoint; the logarithmic derivative with the four-bracket table and the momentum shift; the transformation with the $10^{-16}$ check and the pure-connection absorption; the chart equation with the field tetrad, the mass term's $\varrho^{2}$ limit to $10^{-14}$, the collinear locus, the exact reduction and the constraint as one of eight; and the shows/hides ledger.
