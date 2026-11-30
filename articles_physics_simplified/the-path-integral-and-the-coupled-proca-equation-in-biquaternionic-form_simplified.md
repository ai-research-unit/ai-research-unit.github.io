# __The Path Integral and the Coupled Proca Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-coupled-proca-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coupled Proca path integral changes carrier from $\mathbb{B}_\Phi$ to $\mathbb{B}$ because a derivative with a connection in it leaves the material sector, and on that widened carrier the free three–one split survives exactly — the determinant is the covariant transverse cube times the unchanged longitudinal eigenvalue $-4\pi^{2}\nu_m^{2}$ — the covariant constraint is exact while the ordinary one is not, and the field acquires a charge because it now has a phase.

**Symbols:** $\mathbb B=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, $\mathbb B_\Phi$ the anti-Hermitian material sector; $\tilde A$ the Proca field, $\tilde A_\Phi=i(\omicron_{\mathrm{pot}}/c)e_t+\vec A$ the real connection with scalar potential $\omicron_{\mathrm{pot}}$ and vector potential $\vec A$, $c$ the speed of light; $ϙ$ the charge, $h$ the action quantum; $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi iϙ}{h}\tilde A_\Phi$, $D_{\mathrm{gco}}\tilde A=\operatorname{Sc}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A)$; $\tilde F_{\mathrm{gco}}=\operatorname{Vect}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A)$, $\tilde V=\operatorname{Vect}(\tilde A_\Phi^{\natural}\tilde A)$; $\nu_m=\frac{mc}{h}$; $\operatorname{Sc}$ scalar part, $\natural$ conjugation, $\operatorname{Vect}$ vector part; $P_{\mathrm{gco}}$ the operator with projectors $P_{\mathrm{gco},T}$ and $P_{\mathrm{gco},L}$; $\tilde J$ the source; $\Gamma_{\mathrm{1\,loop}}$ the one-loop effective action.

## The Load-Bearing Ideas

### 1. The carrier changes, and the measure doubles

The product of two anti-Hermitian elements is Hermitian — $\vec e_x\vec e_x=-e_t$, whose right side is central and real — so $\mathbb B_\Phi$ is not closed, and the added element $\frac{2\pi iϙ}{h}\tilde A_\Phi$ carries a material field out of the sector. So the integral runs over $\mathbb B$ with the flat measure on eight real components at each point, and the free integral is its real slice, the free field's reality being the condition $\tilde A=\tilde A^{\natural}$. The mass term is what makes the enlarged carrier acceptable: on the eight-dimensional carrier the invariant length $|a_t^{\prime}|^{2}-|\vec A|^{2}$ is real and phase-invariant, so reality and closure are one fact. No representative-fixing determinant is introduced, because the connection is external — which keeps the integral Gaussian in the Proca field.

### 2. The exponent, and why the coupling enters twice

The action is the free one with the covariant gradient inside the field strength, $S=\int\mathrm{d}^{4}r[\frac12\operatorname{Re}\operatorname{Sc}(\tilde F_{\mathrm{gco}}\tilde F_{\mathrm{gco}})-\frac12 4\pi^{2}\nu_m^{2}\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})]$, and because $\tilde F$ is built from the covariant gradient the connection enters twice — through the derivative and through the field strength — which is not the Dirac case, where the field strength is absent from the equation.

| term | power of the coupling | role |
| --- | --- | --- |
| $\operatorname{Sc}(\tilde F\tilde F)$ | none | the free density |
| $2\frac{2\pi iϙ}{h}\operatorname{Sc}(\tilde F\tilde V)$ | one in each potential | mixed, bilinear in the two potentials |
| $-\frac{(2\pi)^{2}ϙ^{2}}{h^{2}}\operatorname{Sc}(\tilde V\tilde V)$ | two | quadratic in the connection |

All three are quadratic in the Proca field, so the coupled action stays Gaussian, and the mixed term is a pure vector — $\operatorname{Sc}(\tilde V)=0$ — so it has no scalar part and does not touch the constraint.

### 3. The operator splits exactly as in the free case

The coupled operator is $P_{\mathrm{gco}}=(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}-\tilde\nabla_{\mathrm{gco},\Phi}D_{\mathrm{gco}}$, which is $\tilde\nabla_{\mathrm{gco},\Phi}\tilde F_{\mathrm{gco}}-4\pi^{2}\nu_m^{2}\tilde A$ and therefore the coupled equation. With $P_{\mathrm{gco},L}=\tilde\nabla_{\mathrm{gco},\Phi}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi})^{-1}D_{\mathrm{gco}}$ and $P_{\mathrm{gco},T}=1-P_{\mathrm{gco},L}$, the same two-line computation gives $P_{\mathrm{gco}}=((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2})P_{\mathrm{gco},T}-4\pi^{2}\nu_m^{2}P_{\mathrm{gco},L}$, because the covariant gradient and the covariant divergence still compose to the covariant d'Alembertian. So $\det P_{\mathrm{gco}}=(\det((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}))^{3}\cdot(-4\pi^{2}\nu_m^{2})$: the coupling deforms the transverse factor and leaves the longitudinal one alone, which is the article's sharpest statement about the integral's structure. The ghost's cancellation is therefore stronger than in the free theory, where it is a constant because the mass is constant: here the transverse factor is a functional of the background and the cancellation still holds.

### 4. The covariant constraint is exact; the ordinary one is not

Applying $D_{\mathrm{gco}}$ to the equation gives $D_{\mathrm{gco}}\tilde\nabla_{\mathrm{gco},\Phi}\tilde F_{\mathrm{gco}}=4\pi^{2}\nu_m^{2}D_{\mathrm{gco}}\tilde A$, and the left side is a total divergence of an antisymmetric object plus the scalar part of the curvature, which vanishes — exactly, not approximately — so $4\pi^{2}\nu_m^{2}D_{\mathrm{gco}}\tilde A=0$ forces $\operatorname{Sc}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A)=0$, the covariant Lorenz condition, forced by the equation and not imposed on it. The ordinary divergence is not forced: it differs from the covariant one by a term bilinear in the connection, so a field satisfying the covariant condition need not satisfy the ordinary one. The constraint is what the saddle's longitudinal part is, and the mass is what it costs: $\tilde A_{\mathrm{cl}}=-\frac{P_{\mathrm{gco},T}\tilde J}{(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}}+\frac{P_{\mathrm{gco},L}\tilde J}{4\pi^{2}\nu_m^{2}}$, exactly as in the free case with the covariant operators in place, the longitudinal response still local and still weighted by $1/\nu_m^{2}$.

### 5. The field acquires a charge

The free field is real and a real four-vector has nothing to rotate, so the free theory had one current and no charge; the coupled carrier is complex and under $\tilde A\mapsto e^{\frac{2\pi iϙ\Gamma}{h}}\tilde A$ with $\Gamma$ constant the field strength transforms and the mass term is invariant too, so the phase is a symmetry of the whole action. The measure is invariant exactly: the transformation multiplies the two real components of each complex slot by a rotation of unit determinant, so the flat measure on eight real components is untouched. The current's conservation is therefore an identity of the measure and not only of the equation. A complex source is now permitted — the source may be any element of $\mathbb B$ — so the two-point function is a bivector rather than the free article's simpler object.

### 6. The semiclassical expansion, and what it adds

The saddle is the coupled classical equation and the one-loop term is the covariant transverse cube, $\Gamma_{\mathrm{1\,loop}}=3\cdot\frac12\operatorname{Tr}\log((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2})+\frac12\operatorname{Tr}\log(-4\pi^{2}\nu_m^{2})$, the last term a constant. So the background's one-loop effect on the Proca field is three times its effect on a charged scalar, and the longitudinal mode's contribution is a constant vacuum energy that does not respond, its eigenvalue being $-\nu_m^{2}$ at every point. The physics sits wholly in the background's effect on the transverse factor, whose spectrum in a background is the Landau-level spectrum for a constant magnetic field. No spin transport and no van Vleck determinant appear, because this is a field integral and not a sum over paths: its semiclassical series is the loop series. What the integral adds is the carrier change, the exact survival of the three–one split, the asymmetry between covariant and ordinary constraints, and the charge as a consequence of the carrier; what it does not add is a value — the equation is the standard minimally coupled Proca equation, the factorisation is the free one with the covariant operator in place, and the one-loop effective action is the standard one — and it treats no dynamical connection and decides no second quantisation, the connection being external and the field commuting.

## Five-Sentence Summary

1. The integral must run over the whole algebra because the material sector is not closed, and the mass term's reality is what makes the widened carrier acceptable.
2. The action stays Gaussian with the connection entering twice, and the mixed term has no scalar part, so it cannot touch the constraint.
3. The operator splits exactly as in the free case, giving the covariant transverse cube times the unchanged longitudinal eigenvalue, so the ghost cancels in every background.
4. The covariant constraint is forced exactly by the curvature's vanishing scalar part, while the ordinary divergence holds only up to a connection bilinear, and the longitudinal response remains local and weighted by $1/\nu_m^{2}$.
5. The carrier's phase gives an invariant measure and hence a charge, and the one-loop effect is three times the charged scalar's with a constant longitudinal piece.

## One-Sentence Version

Widening the carrier to the whole algebra keeps the Proca integral Gaussian, preserves the free three–one determinant split with the covariant operator in the transverse factor, forces the covariant constraint exactly, and yields a charge from the phase that the free field did not have.

## What This Simplification Omits

- The conventions section, the reality proofs for each expansion term, the open questions, and the notation table.

Kept: the claim; the symbol list; the closure and measure argument with the mass term's role; the action, the three-term table and the Gaussianity with the mixed term's purity; the operator, the projectors, the factorisation and the ghost remark; the constraint derivation with both readings and the saddle; the phase symmetry, the measure's exact invariance, the conservation identity and the bivector source; and the one-loop formula with the Landau-level remark and the adds/does-not-add list.
