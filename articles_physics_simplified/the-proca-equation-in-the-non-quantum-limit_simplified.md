# __The Proca Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-proca-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The free Proca field has no non-quantum limit in the sense of the other families, because a real four-vector has nothing for a phase to act on: its oscillation lives in the amplitude, the parameter that measures slowness is nowhere small, and the only limit that exists is patchwise, near the extrema of $\varrho$, where it is a constraint analysis and not a semiclassical one.

**Symbols:** $\tilde A_\Phi$ the Proca word, an element of the material sector; $\varrho>0$ the amplitude with $\varrho^{2}=\lvert\langle\tilde A_\Phi\rangle_{\natural}\rvert$; $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rpd}},\hat u)$ the boost with rapidity $\theta_{\mathrm{rpd}}$ and axis $\hat u$, $\varepsilon=\pm1$ a discrete sign on the timelike branch; $\langle\cdot\rangle_{\natural}$ the biquaternion norm; $\Gamma_\imath=\tilde A_\Phi^{-1}\partial\tilde A_\Phi/\partial R_\imath-\partial\ln\varrho/\partial R_\imath$ the boost's connection; $\mathrm{Sc}$ the scalar part, $\Box_\Phi$ the d'Alembertian; $\nu_m=mc/h$; $\tilde F=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ the field strength; $\omega$ the plane wave's frequency, $\vec\nu_\Phi$ its wave number; $L=1/\lvert\vec\nabla_\Phi\ln\varrho\rvert$ the local length, $\epsilon=2\pi\nu_\Phi L$.

## The Load-Bearing Ideas

### 1. The word has four parameters on each branch and no fifth

Timelike: $\tilde A_\Phi=\varepsilon i\varrho\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rpd}},\hat u_{\mathrm b})$ with $\langle\tilde A_\Phi\rangle_{\natural}=-\varrho^{2}<0$; spacelike: $\tilde A_\Phi=\varrho\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rpd}},\hat u)$ with $\langle\tilde A_\Phi\rangle_{\natural}=+\varrho^{2}>0$, the axis locked to $\vec A$ and the rapidity signed. Four parameters on each branch and no fifth — for four components with a fixed sign of the norm. The restriction: the word is defined where $\varrho>0$ and on one branch at a time, the boundary being the cone $\langle\tilde A_\Phi\rangle_{\natural}=0$, which for a four-vector is the lightlike set.

### 2. Two brackets, where other charts have four

$\partial\tilde A_\Phi/\partial R_\imath=\tilde A_\Phi(\partial\ln\varrho/\partial R_\imath+\Gamma_\imath)$ with $\Gamma_\imath=\tilde A_\Phi^{-1}\partial\tilde A_\Phi/\partial R_\imath-\partial\ln\varrho/\partial R_\imath$: the first bracket is a real central scalar, the second the boost's connection, Hermitian and with no scalar part. There is no phase bracket and no rotor bracket, because a real four-vector has nothing for a phase to act on — the parent's type fact, that $i$ times an anti-Hermitian element is Hermitian, so a phase-rotated material element is not a material element. The missing two would have carried the momentum and the guidance equation, and the spin; their absence is not a choice of representation but a consequence of the field's reality. The parent's two boxed equations, $(\Box_\Phi-4\pi^{2}\nu_m^{2})\varrho+\varrho\sum_\imath\mathrm{Sc}(\Gamma_\imath^{2})=0$ and $\sum_\imath(\partial\Gamma_\imath/\partial R_\imath+\Gamma_\imath^{2}-\mathrm{Sc}(\Gamma_\imath^{2}))+2\sum_\imath(\partial\ln\varrho/\partial R_\imath)\Gamma_\imath=0$, are the amplitude's equation and the frame's transport, and there is no third: two brackets, two unknowns, two equations.

### 3. The ordering, and why the standard one fails

| Assignment | $\Box_\Phi\varrho/\varrho$ | $\mathrm{Sc}(\Gamma^{2})$ | First equation reads |
| --- | --- | --- | --- |
| all slow: $\partial\ln\varrho$, $\Gamma$ of order $1$ | $2$ | $2$ | $\nu_m^{2}=0$ — false |
| frame slow, scale fast: $\partial\ln\varrho$ of order $0$ | $0$ | $2$ | balanced |
| both fast | $0$ | $0$ | balanced |

Only the rows where the scale's gradient is order zero survive, because the mass term sits at order zero and something must balance it. Why the scale must be fast: the field is real and its magnitude is what oscillates, $\varrho^{2}=-\langle\tilde A_\Phi\rangle_{\natural}$ on the timelike branch, so $\varrho$ inherits the field's own oscillation. Made explicit, for $\vec A=\vec A_0\cos(2\pi\vec\nu_\Phi\cdot\vec r-\omega r_t')$ with $\omega^{2}-\lvert2\pi\vec\nu_\Phi\rvert^{2}=4\pi^{2}\nu_m^{2}$ and $\vec\nu_\Phi\cdot\vec A_0=0$: $\varrho(t')=\lvert\vec A_0\rvert\lvert\cos(\omega t')\rvert$, $\partial_{t'}\ln\varrho=-\omega\tan(\omega t')$, of order $\omega$ everywhere except near the extrema, with $\omega\ge\nu_m$. The local length $L=1/\lvert\vec\nabla_\Phi\ln\varrho\rvert$ is $1/\omega$ near a zero crossing, so $\epsilon=2\pi\nu_\Phi L$ is of order one and there is no expansion.

### 4. The patchwise limit

At an extremum $\partial_\imath\ln\varrho=0$ and the scale is locally stationary, so a patch around it has a slowly varying amplitude, and there the first equation reads $\Box_\Phi\varrho/\varrho=0$. The frame's constraint becomes $\sum_\imath\mathrm{Sc}(\Gamma_\imath^{2})=4\pi^{2}\nu_m^{2}-\Box_\Phi\varrho/\varrho$, which tends to $\sum_\imath\mathrm{Sc}(\Gamma_\imath^{2})=4\pi^{2}\nu_m^{2}$ where the amplitude's curvature is negligible — a constraint on the frame and not a mass shell on a momentum, because there is no momentum in this chart. The frame's transport truncates to $\sum_\imath(\partial\Gamma_\imath/\partial R_\imath+\Gamma_\imath^{2}-\mathrm{Sc}(\Gamma_\imath^{2}))=0$, the parent's second equation with the density-gradient coupling deleted; the deleted term is order one against a leading term of order zero, so the truncation is a genuine one, unlike the deletion in the Klein–Gordon family. The honest summary: the Proca chart has no parameter, only a set of patches, and the "limit" on a patch is the truncation of the frame's transport and the conversion of the amplitude's equation into a constraint.

### 5. What is absent, and why the absences are the result

No eikonal: no phase, so no wavevector, so no guidance equation. No rays: a ray needs a wavevector, and the Proca chart's classical object is a frame field with a magnitude, not a trajectory. No current of the polar kind: the current of a real field is the field itself up to a factor, so there is no density-times-velocity expression to write. No spin: the rotor has collapsed, and the parent's own count of the four parameters leaves none. No quantum potential of the familiar form: the amplitude's curvature is present but not small, so it is not a correction but the leading term's partner. The operator picture agrees: the Proca equation is $\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^{2}\tilde A_\Phi$ with $\tilde F=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$, which on the Lorenz surface is the companion of the boxed pair.

### 6. What this means for the family

The free Proca articles answer "what does the non-quantum limit of a massive vector field look like" with "nothing standard", and the reason is the field's reality — a result and not an omission. The complex carrier changes the answer entirely: in the coupled article the word regains the phase, since $\mathbb{B}$ is closed under multiplication by $i$. The one statement that survives in both: the norm's argument is where the fast variable lives — a sign for the real field and a phase for the complex one; a real field's fast variable is discrete and a complex field's is continuous. The chart that remains is a constraint-analysis chart, not a semiclassical one.

## What the Article Does Not Claim

It does not claim that the Proca field has no classical limit at all: the parent's equations are that limit and they are exact. It does not claim a truncation error estimate: no solution of the two boxed equations was integrated and the patchwise truncation's accuracy was not estimated, deliberately, because with no small parameter there is nothing to estimate. It does not claim a mass shell, a ray, a guidance equation, a spin or a familiar quantum potential. It does not claim the invariant length in closed form, and the standard ingredients — the frame decomposition, the two branches keyed to the norm's sign, the constraint reading — are the parent's, not new here.

## Five-Sentence Summary

1. The free Proca word is a scale and a boost with four parameters per branch, and being real it has no phase bracket.
2. With two brackets instead of four, the parent's two equations exhaust the chart, and assuming both slow forces $\nu_m^{2}=0$.
3. The scale must be fast, since the real field's magnitude is what oscillates, so $\epsilon$ is of order one and no expansion exists.
4. A patchwise limit survives near the extrema, where the frame's constraint becomes $\sum_\imath\mathrm{Sc}(\Gamma_\imath^{2})=4\pi^{2}\nu_m^{2}$ and the transport loses its density-gradient coupling.
5. Hence no eikonal, rays, polar current, spin or familiar quantum potential — the chart is one of constraint analysis.

## One-Sentence Version

Because the free Proca word is real and carries no phase, its oscillation sits in the amplitude, so no non-quantum expansion exists and only a patchwise constraint analysis survives near the extrema.

## What This Simplification Omits

- The conventions paragraph; the notation table and further reading; the verification section's component counts and type checks beyond what is stated.

Kept: the claim; the symbol list; both branches and the restriction; the two brackets and the type argument for the missing two; the boxed pair; the three-row ordering table with the $\nu_m^{2}=0$ failure; the plane-wave oscillation and the $\epsilon$ of order one; both truncated equations; the five absences; the real-versus-complex contrast; every non-claim.
