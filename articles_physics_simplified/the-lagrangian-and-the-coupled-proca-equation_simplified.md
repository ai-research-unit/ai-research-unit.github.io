# __The Lagrangian and the Coupled Proca Equation (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-proca-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coupled Proca equation $\tilde\nabla_{\mathrm{gco},\Phi}\tilde F=4\pi^{2}\nu_m^{2}\tilde A$ is the Euler–Lagrange equation of the element-form action $S=\int d^4r[\frac12\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)-\frac12 4\pi^{2}\nu_m^{2}\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})]$, whose two terms behave differently: the mass term is exactly phase-invariant and reduces to the free mass term on the material slice, while the free article's field term is invariant only on that slice and not on the complex carrier — so the action is the standard minimally coupled Proca action written in the algebra, and it adds two Noether currents and no new solution.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_\imath^2=-e_t$; $\tilde A\in\mathbb{B}$ the complex potential, $\tilde A_\Phi\in\mathbb{B}_\Phi$ the material connection; $\tilde F=\operatorname{Vect}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A)$ the field strength, with $\natural$ quaternion conjugation, $*$ Hermitian conjugation, $\operatorname{Sc}$ scalar part, $\operatorname{Vect}$ vector part; $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{iϙ}{h}\tilde A_\Phi$ the gauge-covariant gradient with charge $ϙ$; $\nu_m=\frac{mc}{h}$ with mass $m$, $c$ the speed of light, $h$ the action quantum; $\digamma_{\mathrm{cph}}$ a central phase factor with $|\digamma_{\mathrm{cph}}|=1$; $\mathcal L=\mathcal L_{\mathrm{field}}+\mathcal L_{\mathrm{mass}}$ the Lagrangian density; $\epsilon,\mu$ the permittivity and permeability, $\vec E,\vec B$ the real electric and magnetic fields; $\tilde F'=\operatorname{Vect}(\tilde\nabla_{\mathrm{gco},\Phi}\tilde A)$ the companion half; $j_\imath$ the charge current, $T_{\imath\jmath}$ the stress tensor, $R_\imath$ the coordinates.

## The Load-Bearing Ideas

### 1. The action and its variation

The equation is $\tilde\nabla_{\mathrm{gco},\Phi}\tilde F=4\pi^{2}\nu_m^{2}\tilde A$ with $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{iϙ}{h}\tilde A_\Phi$, and the action whose variation gives it is $\mathcal L=\frac12\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)-\frac12 4\pi^{2}\nu_m^{2}\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})=\mathcal L_{\mathrm{field}}+\mathcal L_{\mathrm{mass}}$. Varying $\tilde A$ and $\tilde A^{*}$ independently — legitimate over the complex carrier, and the standard device for a complex field — and integrating by parts once in the field term gives $\tilde\nabla_{\mathrm{gco},\Phi}\tilde F-4\pi^{2}\nu_m^{2}\tilde A=0$: the two terms of the action produce the two terms of the equation and nothing else. The count matches: four complex equations for four complex components, eight real equations for eight real components, and the action is real so the variation over the eight real directions is consistent. What the variation does not produce is the Lorenz condition, which is the trace of the equation and a consequence rather than an input.

### 2. The mass term: real, invariant, and the free term's extension

For any element with components $A_\imath$, $\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})=|A_t|^{2}-\sum_\imath|A_\imath|^{2}=|a_t^{\prime}|^{2}-|\vec a^{\prime}|^{2}$ exactly, with $A_t=ia_t^{\prime}$ on the material slice — real for every complex element, and the Minkowski square of the four-vector $a^{\prime}$ on the slice, the cross terms being traceless. On the slice, with $\tilde A_\Phi=ia_t^{\prime}e_t+\vec A$ real, the conjugation is minus the identity, $\tilde A_\Phi^{*}=-\tilde A_\Phi$, so $\frac12\nu_m^{2}\operatorname{Sc}(\tilde A_\Phi^{*}\tilde A_\Phi^{\natural})=-\frac12\nu_m^{2}\langle\tilde A_\Phi\rangle_{\natural}$ — the free article's mass term, sign included, so the coupled action is an extension and not a replacement. Under $\tilde A\mapsto\digamma_{\mathrm{cph}}\tilde A$ the mass term is invariant, $\operatorname{Sc}(\tilde A_2^{*}\tilde A_2^{\natural})=\bar\digamma_{\mathrm{cph}}\digamma_{\mathrm{cph}}\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})=\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})$, because the phase is central, $\natural$ fixes it, and the two factors carry opposite phases; the check is exact to $10^{-15}$.

### 3. The field term: real, Maxwell on the slice, not phase-invariant

On the material slice the field term is the Maxwell density, $\frac12\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)=\frac12(\epsilon\vec E^{2}-\vec B^{2}/\mu)$, with the imaginary part proportional to $\vec E\cdot\vec B$ and a surface term; $\operatorname{Sc}(\tilde F\tilde F)$ is complex in general and real for a material field strength, and the real part is what the variation uses. But $\operatorname{Re}\operatorname{Sc}(\digamma_{\mathrm{cph}}^{2}\tilde F\tilde F)\neq\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)$ for general $|\digamma_{\mathrm{cph}}|=1$, with the drift over random draws of the same order as the term itself: the free article's field term is not the charged field's field term. The asymmetric root is structural — the algebra's field strength is one pure vector of six real components, while a complex bivector has twelve — and the algebra's alternative is to pair the two halves, $\operatorname{Re}\operatorname{Sc}(\tilde F\overline{\tilde F'})$ with $\tilde F'=\operatorname{Vect}(\tilde\nabla_{\mathrm{gco},\Phi}\tilde A)$, invariant to $10^{-15}$ over random draws because both halves acquire the same $\digamma_{\mathrm{cph}}$ and the conjugate half $\bar\digamma_{\mathrm{cph}}$. Its normalization is not the free article's and does not reduce to $\frac12\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)$ with a constant ratio on the slice — that remains open — so the article states the action in the free form, the mass term's exact invariance, and the field term's exact non-invariance.

### 4. Two terms, two behaviours

| | mass term $\mathcal L_{\mathrm{mass}}$ | field term $\mathcal L_{\mathrm{field}}$ |
| --- | --- | --- |
| form | $-\frac12 4\pi^{2}\nu_m^{2}\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})$ | $\frac12\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)$ |
| on the material slice | the free mass term, sign included, exactly | the Maxwell density $\frac12(\epsilon\vec E^{2}-\vec B^{2}/\mu)$ |
| under a central phase | invariant, exact to $10^{-15}$ | not invariant for general $\lvert\digamma_{\mathrm{cph}}\rvert=1$; needs the paired form |

The asymmetry between the two terms is the article's central structural finding: the mass term is bilinear in the field and its conjugate so the phases cancel, while the field term is bilinear in the field strength with itself, so it sees the phase squared.

### 5. The constraint, read variationally

Varying the action gives the equation, and the scalar part of the equation is the covariant Lorenz condition $\operatorname{Sc}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A)=0$; the curvature does not enter the trace because the second-order operator is the sum of the squared covariant components plus a pure vector. So the constraint is neither imposed nor lost: it follows from the equation, and the variational reading does not need the free article's reading of it as a mass term breaking the local symmetry. The check: the constraint holds exactly, to machine precision, in a background with constant field strength as well as in a flat one — the numerical form of the statement that the curvature is traceless.

### 6. Two Noether currents, and what the principle adds

The action is invariant under the central phase and, for constant connection, under translations, and the two invariances give two currents: the charge current $j_\imath=\operatorname{Sc}(\tilde A^{*}i\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde A)$, with the covariant derivative in the charge, conserved on solutions, $\partial j_\imath/\partial R_\imath=0$, and the source of the inhomogeneous Maxwell equation; and the stress tensor $T_{\imath\jmath}=\operatorname{Re}\operatorname{Sc}(\tilde F^{\natural}\tilde\nabla_{\mathrm{gco},\Phi,\jmath}\tilde A)-\delta_{\imath\jmath}\mathcal L$, symmetric and conserved on solutions and positive in energy for the free slice, with trace on the material slice equal to the mass term and nothing else. There is no spin current, and its absence is not an oversight: the Proca field is a four-vector whose frame's brackets carry the direction and not a spin. What the principle adds is the mass term's invariance as a one-line computation, with the variational reason a massive charged vector exists; two currents from one functional; the precise status of the field term; and the constraint as a consequence of the equation, in a form independent of the broken-symmetry reading. What it relabels is everything else: the equation is the element-form article's, there is no new solution and no new prediction, and the field term's normalization question is a question about the algebra's letters rather than about the physics.

## Five-Sentence Summary

1. The coupled Proca equation follows from varying the element-form action with a Maxwell-type field term and a mass term, producing exactly two terms and no Lorenz condition.
2. The mass term is real, is exactly invariant under a central phase, and reduces to the free mass term on the material slice, so the coupled action extends the free one.
3. The field term is the Maxwell density on the material slice but not phase-invariant on the complex carrier, the paired form being the invariant object whose normalization is open.
4. The Lorenz condition is the trace of the equation, hence a consequence rather than a constraint, exact to machine precision even at constant curvature.
5. Phase and translation symmetries give the charge current and the stress tensor, with no spin current, and nothing here predicts anything new.

## One-Sentence Version

The coupled Proca equation is the Euler–Lagrange equation of the standard minimally coupled action written in biquaternion element form, whose exactly invariant mass term and only-slice-invariant field term give two Noether currents, a variational reading of the Lorenz constraint, and no new physics.

## What This Simplification Omits

- The full conventions section, the component-level derivation of the field strength's trace properties, the detailed variation algebra, the open questions, and the notation table.

Kept: the claim; the symbol list; the action, the independent variation and the real/complex equation count; the mass term's component identity, slice reduction and $10^{-15}$ invariance check; the field term's Maxwell reduction, its non-invariance with the drift estimate, the paired alternative at $10^{-15}$ and the open normalization; the two-term comparison table; the constraint's variational status and its machine-precision check; both currents with their properties, the absent spin current, and the adds-versus-relabels division.
