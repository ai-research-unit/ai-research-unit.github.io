# __The Fourier Transform and the Charged Spin-One Fluid: The Constraint Is the Amplitude (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-charged-spin-one-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coupled Proca constraint is the only constraint in the block that is nonlinear in momentum space: its covariant half transforms to a multiplier — a linear condition at each label — while the ordinary divergence's half transforms to a correlation of the whole measure, so the constraint cannot be solved label by label and the amplitude at a label is a coordinate of the chart rather than an observable.

**Symbols:** $\tilde A=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ the polar word with $\varrho>0$ the scale (amplitude), $\theta_{\mathrm{pha}}$ the phase, $\tilde U$ the boost, $\tilde u$ the rotor, eight real parameters for eight real components; $\tilde A_\Phi$ the connection, $ϙ$ the charge, $h$ the action quantum; $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{iϙ}{h}\tilde A_\Phi$ the covariant gradient, $\natural$ conjugation, $\operatorname{Sc}$ scalar part, $\langle\cdot\rangle_\natural$ the Minkowski square; $\tilde\Upsilon_\Phi$ the wave-number element, $\tilde A_{\mathrm{trf}}$ the transform of the amplitude, $*$ convolution; $\nu_m=\frac{mc}{h}$; $\varepsilon_\imath$ the metric signs, $\nu_\imath$ the wave number, $u_\imath$ the direction.

## The Load-Bearing Ideas

### 1. The two halves have two shapes

The trace of the coupled equation forces the covariant condition exactly and blindly to the frame, and the ordinary divergence is then the amplitude: $\operatorname{Sc}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A)=0$ implies $\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)=-\frac{2\pi iϙ}{h}\langle\tilde A\rangle_\natural=-\frac{2\pi iϙ}{h}\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$. Transformed, the two sides have different shapes: $\tilde\Upsilon_\Phi\cdot\tilde A_{\mathrm{trf}}(\tilde\Upsilon_\Phi)$, a multiplier applied pointwise, equals $-\frac{iϙ}{h}(\tilde A_{\mathrm{trf}}*\tilde A_{\mathrm{trf}}^{\natural})(\tilde\Upsilon_\Phi)$, a correlation — an integral over the whole measure. The left side constrains this component of the amplitude at this label; the right side is a quadratic functional of the whole measure, so the constraint cannot be solved label by label. The objection that the right side is a known function once the field is known, and may be imposed by iteration, does not restore locality: a known value is still an integral. The quantities are the parent's and the shapes are the article's — the parent proves both displays and reads them as a constraint and a compressibility; this article's contribution is that the two are not the same kind of condition.

### 2. The free case is a locality in momentum space

At $ϙ=0$ the right-hand side vanishes identically, so the constraint becomes a multiplier on both sides, $\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)=0$ if and only if $\tilde\Upsilon_\Phi\cdot\tilde A_{\mathrm{trf}}(\tilde\Upsilon_\Phi)=0$ at each label. That is the free companion's transversality result, $\sum_\imath\varepsilon_\imath\nu_\imath u_\imath=0$, in its sharpest form, and it is the statement that the free fluid's incompressibility is exactly the label-locality of the constraint. With the coupling the symbol is no longer diagonal and the fluid acquires the compressibility the parent names: the free incompressibility was the mass's gift and is the $ϙ=0$ case. It is also the momentum-space reading of the parent's three currents — a conservation law is the vanishing of a divergence, and in momentum space a divergence is the component along the label.

### 3. The amplitude is a coordinate

| rung | what the amplitude at a label is | does the transform see the field |
| --- | --- | --- |
| Schrödinger | the field's own modulus | yes |
| Klein–Gordon | the field's own modulus | yes |
| spinor | the carrier's element | yes, up to the phase |
| vector, free | the field's own norm | yes |
| vector, charged | a chart coordinate | no |

The chart's scale is not the field's norm: $\tilde A\tilde A^{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$, and $\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})=\varrho^{2}$ only where the rotor is trivial, so the amplitude at a label is a coordinate of the chart and not an observable. The rotor is a real datum with no invariant that reads it, and a change of the chart's normalisation moves the amplitude while leaving the field alone. The last row is the only "no" in the table and it is the coupling's doing: the free vector fluid's scale $\sqrt{-\sum_\imath\varepsilon_\imath A_\imath A_\imath}$ is an invariant; the charged one's is not. What survives is the response and the direction — $m^{2}\tilde A$ has the field's own support, and $\tilde A/\varrho$ is the field's up to the chart's normalisation — so the mode basis is a basis of the chart and not of the field.

### 4. The eight rungs have one pattern

Each of the eight rungs asks what the Fourier decomposition sees of the fluid and answers with a single object the decomposition cannot carry: the Schrödinger rung's quantum potential, a cross term; the charged Schrödinger rung's curvature $\vec B$; the Klein–Gordon rung's defect of the velocity's norm, $Q_{\mathrm{qnt}}$; the charged Klein–Gordon rung's curvature $\tilde F$; the spinor rung's vorticity and spin precession; the charged spinor rung's rotor response to the connection; the free vector rung's vorticity, because the direction is constant; and the charged vector rung's constraint's quadratic half. The pattern is one in four settings — a cross term, a frame's gradient, the direction's, and the constraint's — and it is diagnostic: to know whether a statement about a fluid is about the field or about its mode basis, ask whether the object can be built from the amplitude at a label.

### 5. The limits the shapes carry

The multiplier reading of the covariant half needs $\tilde A_\Phi$ constant, which the article assumes where it speaks of labels, while the correlation on the right holds for a general connection. The word has eight parameters for eight components and its domain excludes $\varrho=0$ only, and nothing above needs more. The transform carries $\mathbb B_\Phi$-valued fields to $\mathbb B_\Phi$-valued fields, and the amplitude at a label is one element of the material sector: no step carries the field out of it.

## Five-Sentence Summary

1. The constraint's covariant half is a multiplier and its ordinary-divergence half is a correlation, so the two halves are different kinds of condition in momentum space.
2. Because the right side is an integral over the whole measure, the constraint cannot be solved label by label — the only such constraint in the block.
3. At zero coupling both sides are multipliers, which is the free fluid's incompressibility, that is, label-locality.
4. The amplitude at a label is a chart coordinate, since the scale is the norm only where the rotor is trivial, and what survives is the response $m^{2}\tilde A$ and the direction.
5. Each of the eight rungs hides one object from its mode basis, and the charged vector rung hides the constraint's quadratic half.

## One-Sentence Version

In the charged spin-one fluid the constraint is half multiplier and half correlation, which makes it unsolvable label by label and makes the amplitude at a label a chart coordinate rather than the field's norm.

## What This Simplification Omits

- The conventions section, the parent's proofs of both displays, the three open questions, and the notation table.

Kept: the claim; the symbol list; both halves with the divergence value and the two transformed shapes plus the objection and answer; the free case as label-locality with the transversality link; the amplitude table with the rotor's invisibility and what survives; the eight-rung ledger in prose; and the three limits.
