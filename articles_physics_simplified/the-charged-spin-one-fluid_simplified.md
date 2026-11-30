# __The Charged Spin-One Fluid: Three Currents and a Compressibility (simplified)__

----> <a href="../articles_physics/the-charged-spin-one-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coupling turns the vector fluid's four parameters into eight — a scale, a continuous phase, a boost and a rotor — so the density stops being the field's norm, the flow carries three currents of which only the charge bilinear is conserved, and the ordinary divergence of the potential becomes the field's own complex norm, $-\frac{2\pi iϙ}{h}\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$, which is what makes the charged fluid compressible.

**Symbols:** $\tilde A=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ the polar word with $\varrho>0$ the scale, $\theta_{\mathrm{pha}}$ the continuous phase, $\tilde U$ the boost, $\tilde u$ the rotor — eight real parameters for the eight real components of a complex four-vector; $\natural$ conjugation, $\operatorname{Sc}$ scalar part, $\sum_\imath A_\imath^{2}=\tilde A\tilde A^{\natural}$ the natural norm; $\tilde\nabla_\Phi$ the ordinary and $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi iϙ}{h}\tilde A_\Phi$ the covariant gradient, $ϙ$ the charge, $h$ the action quantum; $\nu_m=\frac{mc}{h}$ with $m$ the mass, $c$ the speed of light; $F_{\imath\jmath}$ the field strength, $\varepsilon_\imath$ the metric signs, $T_{\imath\jmath}$ the stress; $\epsilon$ energy density, $p$ pressure, $c_s$ sound speed.

## The Load-Bearing Ideas

### 1. Two parameters are restored and one is lost

The free word is a scale, a direction and a discrete sign $A_\imath=\varepsilon\varrho u_\imath$; the coupled word is $\tilde A=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, whose phase is continuous and whose last factor is a rotor. So two parameters are restored and one is lost: the phase replaces the sign, the rotor is new, and the identification of the scale with the norm is gone — the count of eight real parameters is the count of a complex four-vector, verified by exhibiting the inverse. Unlike the scalar and spin cases, the phase here is not a representative artefact: the connection is not external in the same way, and the phase's gradient enters the field strength. The natural norm is frame-blind and was checked to machine precision: $\tilde A\tilde A^{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$, since the central phase passes through $^{\natural}$ unchanged and $\tilde U\tilde U^{\natural}=1$, $\tilde u\tilde u^{\natural}=1$. Two invariants, two behaviours, and the fluid needs neither: the density of a fluid is one positive number at an event, while the natural norm is complex and the mass term's invariant is frame-dependent.

### 2. The degenerate set shrinks from a wall to an origin

The free chart fails where the four-vector is null, a hypersurface; the charged chart fails only at $\varrho=0$, because the phase, the rapidity, the axis and the rotor are angles and cannot degenerate, and a nonzero complex four-vector always has a word. The zero set of a complex four-vector is a codimension-two set in spacetime, so the wall becomes an origin: the free article's most uncomfortable feature — a fluid whose reading fails on a surface with density on both sides — is replaced by a point of failure. What the shrinking does not buy is a globally defined fluid: $\varrho=0$ is still a failure of the chart, and a solution with a zero is still not readable there.

### 3. The density is not the invariant length

| candidate | what it is | its behaviour |
| --- | --- | --- |
| $\varrho$ | the chart's scale | positive, arbitrary, fixed only by a normalisation convention |
| $\tilde A\tilde A^{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ | the natural norm | complex; frame-blind; independent of the rotor and the rapidity |
| $\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})$ | the mass term's invariant | real; equals $\varrho^{2}$ only where the rotor is trivial; rapidity-independent when the axes are collinear |

The first is a coordinate, the second is complex, and the third is frame-dependent, so none of the three is a density. The free article's "the field is the current" was the conjunction of three facts that hold only for a real four-vector: the scale is the norm, the direction is the unit flow, and the current is the field. The check that the identification must fail is that on the free word the charge current vanishes identically, because the field is real and its conjugate is itself, while on the coupled word it does not. What survives is the velocity's normalisation in modified form: $\tilde A/\varrho$ is the unit flow, and the scale is what the fluid is normalised by, every formula of the fluid layer being homogeneous in $\varrho$.

### 4. Three currents, and only one is conserved

The response is $m^{2}\tilde A$, what the free article's current became; the direction is $\tilde A/\varrho$, the generalisation of the free velocity; and the charge current is the bilinear the phase symmetry guarantees, the only one of the three the free case did not have, vanishing identically on the real slice. The three coincide only on the real slice, with $\theta_{\mathrm{pha}}\in\{0,\pi\}$ and the rotor trivial. The count matters because a fluid whose current is its field needs no constitutive law for the current, while a fluid whose current is a bilinear needs one. And the Lorenz condition is no longer the continuity equation: the identity $\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}_{\mathrm{gco}}\tilde A)=\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)+\frac{2\pi iϙ}{h}\sum_\imath A_\imath^{2}$ with $\sum_\imath A_\imath^{2}=\tilde A\tilde A^{\natural}$ — both exact for complex coefficients and checked to machine precision — gives, on the constraint surface, $\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)=-\frac{2\pi iϙ}{h}\tilde A\tilde A^{\natural}=-\frac{2\pi iϙ}{h}\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$. Writing the phase out, $\operatorname{Re}\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)=+\frac{2\piϙ}{h}\varrho^{2}\sin2\theta_{\mathrm{pha}}$ and $\operatorname{Im}\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)=-\frac{2\piϙ}{h}\varrho^{2}\cos2\theta_{\mathrm{pha}}$: a sine and a cosine of twice the phase, weighted by the scale squared, both vanishing on the free slice where $\theta_{\mathrm{pha}}\in\{0,\pi\}$ and $ϙ=0$. So the free fluid was incompressible in the precise sense that its velocity divergence vanished identically, and the charged fluid is compressible, its expansion being its own amplitude.

### 5. The stress: the equation of state survives as a formula

The free stress $T_{\imath\jmath}=-\sum_\alpha\varepsilon_\alpha F_{\imath\alpha}F_{\jmath\alpha}+\frac14g_{\imath\jmath}\sum_{\alpha,\beta}F_{\alpha\beta}F_{\alpha\beta}+m^{2}(A_\imath A_\jmath-\frac12g_{\imath\jmath}A^{2})$ decomposes into a stiff perfect-fluid part and a field-strength part, and the coupling does not change the decomposition: $\epsilon_{\mathrm{mass}}=p_{\mathrm{mass}}=\frac12m^{2}\varrho^{2}$ and $c_s=c$. That formula survives on the sector where the field strength vanishes, and dies as a constitutive law, because $\varrho$ is a coordinate and not a density. What the coupling does add is self-interaction: the covariant field strength carries $\frac{2\pi iϙ}{h}\operatorname{Vect}(\tilde A_\Phi^{\natural}\tilde A)$, so the field's own stress is present in the fluid's stress — the opposite of the two companion articles, where the connection's contribution was absent.

### 6. The massless limit keeps the current and loses the constraint

The free massless limit removes the fluid because the Lorenz condition was the mass's gift and continuity needs it; with the coupling the residue that survives is the charge current, conserved for every $m$ including zero and not vanishing on the complex field. At $m=0$ the field is a connection, the phase is a parameter, and the "density" $\varrho$ is representative-dependent, so the covariant Lorenz condition becomes a choice of representative and the compressibility becomes unobservable. The article states the algebraic limit and claims nothing about the photon.

## Five-Sentence Summary

1. The coupling restores a continuous phase and adds a rotor, giving eight real parameters whose natural norm is the complex $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$, so no invariant of the field can serve as a positive density.
2. The chart's domain shrinks to $\varrho=0$ alone, replacing the free fluid's lightlike wall with a codimension-two origin.
3. The fluid carries the response $m^{2}\tilde A$, the direction $\tilde A/\varrho$ and the charge bilinear, and only the bilinear is conserved, being the one the free case lacked.
4. The covariant Lorenz condition is forced while the ordinary divergence equals $-\frac{2\pi iϙ}{h}\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$, whose real and imaginary parts are a sine and a cosine of twice the phase, so the fluid is compressible.
5. The stiff equation of state $\epsilon=p=\frac12m^{2}\varrho^{2}$ survives as a formula but not as a constitutive law, the field's own self-interacting stress enters, and the massless limit keeps the charge current while the constraint becomes a choice of representative.

## One-Sentence Version

Charging the spin-one fluid restores the phase and adds a rotor, which destroys the identification of density with norm, splits one current into three with only the charge bilinear conserved, and makes the expansion equal the field's own complex norm, so the fluid becomes compressible while its stiff equation of state survives only as a formula.

## What This Simplification Omits

- The conventions section, the inverse-word verification, the plane-wave numbers measuring the stress split, the twelve-item properties list, the three-charged-fluids table, the established/interpretation division, the open questions and the notation table.

Kept: the claim; the symbol list; the restoration count with the norm's value; the degenerate-set shrink; the three-candidate density table with the failure check; the three currents with the divergence identity, both real parts and the compressibility; the stress with the equation of state and the self-interaction term; and the massless limit with its surviving current.
