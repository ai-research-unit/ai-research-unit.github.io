# __The Lagrangian and the Coupled Proca Equation in Momentum Space (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-proca-equation-in-momentum-space.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At a fixed wave number the coupled Proca action is the quadratic form $\mathcal F+\mathcal M=\frac12[\pi A]^{2}+\frac12 4\pi^{2}\nu_m^{2}A^{\dagger}A$ with $\pi_\imath=h\nu_\imath-qA_\imath$, whose stationarity is exactly the symbol equation $\mathcal S(\omega,2\pi\vec\nu_\Phi)X=0$ — the bilinear field term and the sesquilinear mass term having different algebraic characters, so the mass term does not move under a constant phase while the field term rotates at twice the angle, the constraint becomes a determination of the temporal amplitude, and the charge carries no mass while the energy carries $\nu_m^{2}$.

**Symbols:** $\tilde A$ the complex potential, $A$ its amplitude at a mode, $X$ the amplitude vector; $\pi_\imath=h\nu_\imath-qA_\imath$ the shifted four-momentum with $h$ the action quantum, $\nu_\imath$ the wave number, $q$ the charge, $A_\imath$ the connection; $2\pi\nu_t^{\prime}=\omega/c$ with $\omega$ the angular frequency, $c$ the speed of light; $k^{2}=4\pi^{2}\nu_t^{\prime}{}^{2}-4\pi^{2}\nu_\Phi^{2}$; $\mathcal F=\frac12[\pi A]^{2}$ the field term, $\mathcal M=\frac12 4\pi^{2}\nu_m^{2}A^{\dagger}A$ the mass term, $\nu_m=\frac{mc}{h}$; $\operatorname{Sc}$ scalar part, $\dagger$ the Hermitian adjoint; $\mathcal S$ the symbol, $\sigma_{\mathrm{gco}}$ the gauge-covariant symbol whose trace is $-4\pi^{2}$; $\alpha$ a constant central phase; $\varkappa$ a coefficient with $\omicron_{\mathrm{pot}}$ the scalar potential; $a_t^{\prime}$ the temporal amplitude, $\vec a$ the spatial one; $\varrho$ the scale.

## The Load-Bearing Ideas

### 1. The action at a mode is a square of a linear form plus a Hermitian square

The mode action splits as $\mathcal F+\mathcal M=\frac12[\pi A]^{2}+\frac12 4\pi^{2}\nu_m^{2}A^{\dagger}A$ with $\pi_\imath=h\nu_\imath-qA_\imath$. The split is the whole story algebraically: $\mathcal F$ is the square of a linear form, hence bilinear, while $\mathcal M$ is a Hermitian square, hence sesquilinear — so $\mathcal F$ is a function of one linear combination of the components and is complex for a complex amplitude, real for a material one, whereas $\mathcal M$ is a function of all four components and their conjugates and is always real. That asymmetry is why the mass term fixes the normalisation and the field term carries the phase, and it is the parent article's complaint — twelve real components of a complex bivector against six of the algebra's field strength — in one line. The action is $\operatorname{Re}(\mathcal F)+\mathcal M$, and discarding $\operatorname{Im}\mathcal F$ discards the phase mismatch: a bilinear form's argument rotates at twice the phase while its modulus does not.

### 2. The variation is algebraic: stationarity is the symbol equation

The mode form is a quadratic form in the amplitude and its conjugate with no derivative of the amplitude, so $\delta Q=\operatorname{Sc}[\delta X^{*}\mathcal S(\omega,2\pi\vec\nu_\Phi)X]$ with no integration by parts, no surface term and no boundary condition — a boundary term appears only because a derivative is varied, and here none is. Vanishing for every $\delta X^{*}$ forces $\mathcal S(\omega,2\pi\vec\nu_\Phi)X=0$, by the same positivity argument as in the element article: choose $\delta X^{*}$ equal to the bracket; so the fixed-frequency action's stationarity and the symbol equation are the same statement, in one exact line. The propagator at the wave number is the form's inverse, and the inverse fails exactly where the form is singular — for the Proca field, at the mass shell and nowhere else, because the mass term removes the other singularities; and on a solution the on-shell action vanishes, indeed $\mathcal F=-\mathcal M$ term by term. The Legendre transform is two-valued, because the polynomial in $\omega$ is quadratic: it is even under $\omega\mapsto-\omega-\frac{2\pi 2\varkappa c\,\omicron_{\mathrm{pot}}}{h}$, a reflection about $\omega=-\frac{2\pi\varkappa c\omicron_{\mathrm{pot}}}{h}$ rather than about zero, so a constant scalar potential moves the axis of the inversion.

### 3. The two terms transform differently under a constant phase

| $\alpha$ | $\mathcal M$ | $\lvert\mathcal F\rvert$ | $\arg(\mathcal F(e^{i\alpha}A)/\mathcal F(A))$ | $2\alpha$ mod $2\pi$ |
| --- | --- | --- | --- | --- |
| $0$ | $0.169050$ | $0.158799$ | $0.000000$ | $0.000000$ |
| $0.7$ | $0.169050$ | $0.158799$ | $+1.400000$ | $+1.400000$ |
| $1.9$ | $0.169050$ | $0.158799$ | $-2.483185$ | $+3.800000$ |
| $3.1$ | $0.169050$ | $0.158799$ | $-0.083185$ | $+6.200000$ |

With $A\mapsto e^{i\alpha}A$ one has $\mathcal M(e^{i\alpha}A)=\mathcal M(A)$ and $\mathcal F(e^{i\alpha}A)=e^{2i\alpha}\mathcal F(A)$: the mass term's value is identical in every row to six digits and the field term's modulus is identical while its argument advances by exactly twice the phase, measured at $\pi_t=1.2$, $\vec\pi=(0.3,0.2,0.1)$, $2\pi\nu_m=0.7$. So the field term is invariant in modulus and not in phase, and invariance of the sum holds only at $\alpha\in\{0,\pi\}$, where $e^{2i\pi}=1$ — no continuous symmetry at all. The mass term alone would give a conserved charge for every constant $\alpha$, and the sum gives one only at those two angles; what an invariant field term would need is a sesquilinear structure pairing $\tilde F$ with its conjugate, which the algebra's single field strength does not supply.

### 4. The constraint is a determination, not a fixing condition

On the coupled carrier the mass term does not break the local symmetry, so the free article's reading is unavailable; what remains is that $[kA]=0$ is equivalent to $a_t^{\prime}=\frac{2\pi\vec\nu_\Phi\cdot\vec a}{2\pi\nu_t^{\prime}}$, verified on $\vec a=(0.5,-0.2,0.8)$ and $(0.1,0.3,-0.4)$, giving determined temporal amplitudes $0.239377500$ and $0.062994079$ and residuals $6.7\times10^{-18}$ and $3.6\times10^{-18}$ (the summary records the check as verified to $8\times10^{-17}$). The amplitude is not zero, not lightlike and not in a special branch: it is one of four components expressed through the other three — what "determined by the transverse part through the mass" means when the mass is carried by the determination, not by a broken symmetry. Along $\pi_\imath$ the form is $\frac12\nu_m^{2}(A\cdot A)$, of magnitude $\frac12 4\pi^{2}\nu_m^{2}=0.245000000$ at $2\pi\nu_m=0.7$ for every momentum tested, the sign following $\pi^{2}$ ($-0.245000000$ at $\pi^{2}$ negative) and the coupling's only effect being that sign. The trace of $\sigma_{\mathrm{gco}}$ is $-4\pi^{2}$ and carries no field strength.

### 5. Four minus one, for the field strength's reason and not the mass's

The temporal coefficient is $\frac12(\pi_t^{2}-\pi^{2}+4\pi^{2}\nu_m^{2})=\frac12(|\vec\pi|^{2}+4\pi^{2}\nu_m^{2})$, with no $\pi_t^{2}$: measured at the unit charge with $\vec A=(0.9,0.2,0.1)$ and $2\pi\vec\nu_\Phi=(0.3,0.2,0.1)$, it is $1.065000000$ at $\pi_t=0.9,\,1.6,\,2.4$ while the first spatial coefficient moves from $0.060000$ to $0.935000$ to $2.535000$. The temporal coefficient does not move with the frequency and the spatial ones do, exactly as in the free case, because the coupling cannot add a $\pi_t^{2}$ to $A_0$ — the curvature's temporal-spatial components are off-diagonal. So the count is four minus one in both theories, and the reason is the field strength's antisymmetry and not the mass: the free article's absent power and the coupled article's absent power are the same absent power. And $\frac12(|\vec\pi|^{2}+\nu_m^{2})$ never vanishes for a massive field in a bounded background, so the primary constraint is never a dynamical one.

### 6. The charge has no mass and the energy does

The charge is the coefficient of the temporal connection in the mode form and the energy is the value of the form on the shell; both are read off the quadratic form without a new integral. The charge's symbol is $-i\pi_\imath$ times a bilinear and the mass is not in the operator, whereas twice the scalar part is the mass term and the energy carries $\nu_m^{2}$; the symbol trace is $3\pi^{2}-4\nu_m^{2}$, which is $-\nu_m^{2}$ on the material slice, matching the parent's $\sum_\imath T_{\imath\imath}\propto\nu_m^{2}\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})$. The asymmetry forbids any statement of the form "the charge measures the mass": the charge measures the phase's flow and the mass the scale's. What the momentum-space reading adds is one identity — the fixed-frequency action is the quadratic form whose kernel is the symbol, turning the variational principle into linear algebra and the equation into a null space; nothing is added to the physics, no new current appears, and the boundary term, the varying coefficient and the operator ordering all need position space or a non-constant symbol.

## Five-Sentence Summary

1. At a wave number the Proca action is a bilinear field square plus a sesquilinear mass square, and its stationarity is the symbol equation with no boundary term.
2. The mass term is invariant under a constant central phase to six digits while the field term's modulus is invariant and its argument advances by twice the angle, so the sum is invariant only at $\alpha\in\{0,\pi\}$.
3. The constraint $[kA]=0$ determines the temporal amplitude through the spatial ones, verified with residuals of order $10^{-18}$, and the longitudinal coefficient is the mass alone at $0.245000000$.
4. The temporal coefficient lacks $\pi_t^{2}$ and stays at $1.065000000$ while the spatial ones move, so four minus one holds for the field strength's antisymmetry and not for the mass; the primary constraint never becomes dynamical.
5. The charge carries no mass and the energy carries $\nu_m^{2}$, and the only thing added is the identity between the action at a fixed frequency and the quadratic form behind the symbol.

## One-Sentence Version

In momentum space the coupled Proca action is a quadratic form whose kernel is the symbol, and the split between a bilinear field term rotating at twice the phase and a sesquilinear mass term that does not move explains the constraint as a determination, the absent temporal coefficient, and a massless charge with a massive energy.

## What This Simplification Omits

- The full conventions section and the constant-coefficient licence, the detailed Legendre and zero/pole analysis, the four open questions, and the notation table.

Kept: the claim; the symbol list; the bilinear/sesquilinear split with the reality and phase arguments; the algebraic variation, stationarity as the symbol equation, the zero/pole structure, the vanishing on-shell action and the two-valued inversion with its shifted axis; the phase table with all measured values and the invariance-at-two-angles result; the determination with its test amplitudes, residuals and recorded tolerance, the $0.245000000$ magnitude and the $-4\pi^{2}$ trace; the four-minus-one counting with the measured coefficient triple; and the massless-charge/massive-energy split with $3\pi^{2}-4\nu_m^{2}$.
