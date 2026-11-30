# __The Fourier Transform and the Coupled Klein–Gordon Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-coupled-klein-gordon-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The polar chart's second-order object is a modulus squared, and a modulus squared differentiates to one covariant derivative composed with its own adjoint — $\frac{\delta S_{\mathrm p}}{\delta\tilde\Xi^{*}}=\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}\tilde\Xi$ — so the chart is the chart of the squared equation only; the element form's fork is the cross term $2c_t(\partial_{R_t}+c_t)$, which is antisymmetric in the two factors where a modulus is symmetric, and this single fact explains both what the chart shows (the field strength, as a curl) and what it cannot show (the fork, and the parity failure).

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\tilde\Xi$ the field, $\varrho$ its amplitude, $\theta_{\mathrm{pha}}$ its phase, $S_{\tilde\Xi}=\frac{h}{2\pi}\theta_{\mathrm{pha}}$ the action, $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$; $A_\imath$ the connection's coefficients, $c_t=\frac{2\piϙ}{h}A_t$ the temporal coefficient with $c_t=-0.31$ in the measured case, $ϙ$ the coupling, $q=-ϙ$ the charge; $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial_\imath+\frac{2\pi iϙ}{h}A_\imath$ the covariant derivative; $S_{\mathrm p}$ the chart's kinetic functional; $\nu_t^{\prime}$ the energy wave number with $2\pi\nu_t^{\prime}=\frac{\omega}{c}$, $\vec\kappa$ the momentum wave number, $\nu_m=\frac{mc}{h}$ the mass wave number; $\tilde F$ the field strength, $\vec B$ the magnetic field, $n$ the winding, $\digamma_{\mathrm{flx}}$ the enclosed flux; $\operatorname{Sc}$ the scalar part, ${}^{\natural}$ the quaternion conjugation, $\bar c$ the complex conjugate.

## The Load-Bearing Ideas

### 1. A modulus squared differentiates to the squared reading

The parent's identity is $\tilde\Xi^{-1}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi=\tilde\Xi^{-1}\partial_\imath\tilde\Xi+\frac{2\pi iϙ}{h}A_\imath$, so on a central field the bracket is one charge acting on one amplitude and phase. Varying $\int\lvert(\partial_{R_t}+c_t)\Xi\rvert^{2}$ with respect to $\Xi^{*}$ returns $(\partial_{R_t}+c_t)^{2}\Xi$, which is the squared reading; the paired form is $(\partial_{R_t}-\bar c_t)(\partial_{R_t}+c_t)$, whose two factors carry opposite coefficients, whereas a modulus squared is $(\partial_{R_t}+\bar c_t)(\partial_{R_t}+c_t)$ with the same coefficient. Writing $S_{\mathrm p}$ for the chart's kinetic functional, $\frac{\delta S_{\mathrm p}}{\delta\tilde\Xi^{*}}=\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}\tilde\Xi$, the squared reading: the chart is the chart of the squared equation and of nothing else, and that is a statement about the functional's structure, not about the parameters. The word being a bijection from eight parameters to the invertibles, a substitution into the squared operator returns the squared operator; a different chart of the same functional is still the same functional.

### 2. The fork is a cross term, and the chart's silence has one reason

The difference between the two readings is $2c_t(\partial_{R_t}+c_t)$ as operators, or $2c_t(c_t-\nu_t^{\prime})$ in momentum space: both are one factor multiplied by the *difference* between the two factors. A cross term is antisymmetric in the two factors and a modulus is symmetric, so no coordinate of the chart can exhibit the fork — there is no second polar transform, no polar symbol beyond the mechanical one, and no coordinate in which the modulus acquires an antisymmetric part. What the chart does show is the fork's shadow in the mass shell: in the mechanical four-momentum the squared reading's shell is the free one and the paired reading's is not, so a residual remains. The chart is not a worse description of the equation; it is the description of one of the two, the one whose functional the family uses everywhere.

### 3. The chart shows the field strength, as a curl

The mechanical flow is $\vec p-q\vec A$, its curl is $\vec\nabla_\Phi\times\vec p-q\vec\nabla_\Phi\times\vec A=-q\vec B$, which is $ϙ\vec B$ with $q=-ϙ$ and $\vec p$ a gradient. A curl is a derivative of a vector field, and the chart carries vector fields, so the chart shows the curl — which means the parent's table row saying $\tilde F$ does not appear is wrong and is the one row this article corrects. The chart shows $\tilde F$ because $\tilde F$ is a derivative; it cannot show the fork because the fork is an antisymmetrisation; a coordinate system can be good at one and bad at the other. $\oint(\vec p-q\vec A)\cdot\mathrm d\vec l=hn+ϙ\digamma_{\mathrm{flx}}$ is the curl's integral form and holds for the same reason.

### 4. The polar variable is the mechanical one

The parent's substitution $\partial_{r_t^{\prime}}S_{\tilde\Xi}\mapsto\partial_{r_t^{\prime}}S_{\tilde\Xi}-ϙa_t^{\prime}$ and $\vec\nabla_\Phi S_{\tilde\Xi}\mapsto\nabla S_{\tilde\Xi}-q\vec A$ fixes the chart's variable as the mechanical momentum, not as a convention of this article. The shell $(2\pi\nu_t^{\prime}-c_t)^{2}=\lvert\vec\kappa\rvert^{2}+4\pi^{2}\nu_m^{2}$ becomes the free shell in the mechanical frequency, so at $2\pi\nu_t^{\prime}=2.770584$ the mechanical value is $3.080584$ with residual $0.0$. The paired reading keeps a residual linear in the mechanical frequency: at the same point it is $-1.909962$, which is $2c_t$ times $3.080584$. So in the mechanical variable the coupling is invisible to the squared reading and first order in the paired one, and the residual's shape is what identifies the variable.

### 5. What the variational-polar parent adds, and what survives of the denial

The variational-polar companion supplies the mechanical momentum as a genuine Legendre conjugate, the charge sign as the sign of the temporal conjugate, and the action's own reading — but not a functional whose operator is the paired one, since its action is the same modulus squared as everywhere in the family. The transform does not make the two sectors dual: every object above is a central scalar or a phase, the transform returns a $\mathbb B$-valued function, and the coupling's centrality is what makes the chart exist at all. The chart's silence about the fourfold multiplicity is the parent's point and this article adds nothing to it: the chart describes one coefficient, and the polarization is constant there. Not claimed: the mechanical variable's exactness holds only where the potential is constant; for a varying potential the substitution is pointwise and the dispersion is not a function of a wave number at all. Left open: whether any function of the word's four factors reproduces an antisymmetric cross term, and whether the mechanical variable makes the coupling unobservable in the constant case.

## Five-Sentence Summary

1. The chart's second-order object is a modulus squared, which differentiates to a single covariant derivative composed with its adjoint — the squared reading.
2. The fork between the readings is the cross term $2c_t(\partial_{R_t}+c_t)$, antisymmetric where a modulus is symmetric, so no coordinate of the chart can carry it.
3. The chart does show the field strength, because its curl $\vec\nabla_\Phi\times(\vec p-q\vec A)=ϙ\vec B$ is a derivative of a vector field, correcting one row of the parent's table.
4. The chart's variable is the mechanical momentum, in which the squared reading is exactly free — residual $0.0$ at $2\pi\nu_t^{\prime}=2.770584$ — while the paired reading's residual is $-1.909962$, that is $2c_t$ times $3.080584$.
5. The variational parent supplies the mechanical momentum as a Legendre conjugate but no functional with the paired operator, and the chart's silence about multiplicity is inherited unchanged.

## One-Sentence Version

The polar chart is a modulus-squared chart, so it computes derivatives such as the curl that gives $ϙ\vec B$ and shows the squared equation as exactly free in the mechanical momentum, but it can never show the antisymmetric cross term that is the fork between the two readings.

## What This Simplification Omits

- The conventions restatement; the periodic-stream-function measurement detail and the constant-field limit; the discussion of why the chart is not a worse description; the open questions in full; the notation table and the further-reading list.

Kept: the claim; the symbol list; the modulus-squared functional identity; the cross-term explanation of the chart's silence; the curl and circulation; the mechanical variable with the $0.0$ and $-1.909962$ residuals; and the variational parent's contribution with the not-claimed list.
