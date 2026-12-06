# __The Lagrangian and the Coupled Dirac Equation in Momentum Space (simplified)__

----> <a href="the-lagrangian-and-the-coupled-dirac-equation-in-momentum-space.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At a fixed wave number the coupled Dirac action is a quadratic form whose kernel is the symbol, and the coupling does not add a second term to that symbol but translates its argument — $2\pi i\tilde\Upsilon_\Phi+\frac{iϙ}{h}\tilde A_\Phi=2\pi i\tilde\Upsilon_{\Phi,\mathrm{gco}}$ with $\tilde P'_\Phi=h\tilde\Upsilon_\Phi+ϙ\tilde A_\Phi$, an identity holding to residual $0.0\times10^{0}$ over one hundred random momenta and connections — so the second variation is the single number $\pi^{2}-4\pi^{2}\nu_m^{2}$, but that number exists only at zero field strength, because the curvature is the one term that cannot be a central scalar.

**Symbols:** $\tilde\Xi_L,\tilde\Xi_R$ the two chiral parts, $\tilde\Xi^{*}$ conjugation, $\natural$ conjugation, $\operatorname{Sc}$ scalar part; $\tilde\Upsilon_\Phi$ the free symbol (or wave four-vector), $\tilde\Upsilon_{\Phi,\mathrm{gco}}$ the shifted one; $\tilde A_\Phi=ia_te_t+\vec a$ the connection with $a_t$ its temporal and $a_x,a_y,a_z$ its spatial components; $ϙ$ the charge, $h$ the action quantum; $\tilde P'_\Phi=h\tilde\Upsilon_\Phi+ϙ\tilde A_\Phi$ the kinetic four-momentum, $\pi_\imath=h\nu_\imath+ϙA_\imath$ its components, $\pi^{2}=\pi_t^{2}-\vec\pi^{2}$ its norm; $\nu_m=\frac{mc}{h}$ with $m$ the mass; $\mathcal Q$ the mode quadratic form, $\mathcal S$ its symbol; $\tilde F$ the field strength (a pure vector two-form); $X$ the mode amplitude; $\alpha$ the phase; $N=\pi^{2}-4\pi^{2}\nu_m^{2}$ the second variation.

## The Load-Bearing Ideas

### 1. The coupling translates the argument; it does not add a term

The free symbol is $2\pi i\tilde\Upsilon_\Phi$; the coupled symbol is $2\pi i\tilde\Upsilon_\Phi+\frac{iϙ}{h}\tilde A_\Phi=i(\tilde\Upsilon_\Phi+\frac{ϙ}{h}\tilde A_\Phi)=2\pi i\tilde\Upsilon_{\Phi,\mathrm{gco}}$, where the parenthesis is a single element, so the coupling changes the element whose symbol it is rather than adding to the symbol. Component by component $\tilde\Upsilon_{\Phi,\mathrm{gco}}=(i(\nu_t^{\prime}+\frac{ϙ}{h}a_t),\nu_x+\frac{ϙ}{h}a_x,\nu_y+\frac{ϙ}{h}a_y,\nu_z+\frac{ϙ}{h}a_z)$, so the element is $\frac{2\pi i}{h}\tilde P'_\Phi$, and every exact statement the free article makes about the free form transfers with the argument relabelled. The relabelling is not a local transformation of the field: the translation moves the argument of the form while the field is untouched, and a functional that depends on $\tilde A_\Phi$ only through $\tilde\Upsilon_{\Phi,\mathrm{gco}}$ cannot distinguish "the coupling is present and the momentum is shifted" from "the coupling is absent and the momentum is shifted". The real part is redundant twice over — the two summands are each Hermitian, so the symbol is, so $\langle\tilde X,\sigma\tilde X\rangle$ is real, and the largest imaginary part of $\mathcal Q$ over two hundred draws of random momenta, connections with $ϙ=0.9$ and $2\pi\nu_m=0.7$, and random complex $\tilde\Xi_L,\tilde\Xi_R$ was $3.6\times10^{-15}$.

### 2. Stationarity is the symbol's vanishing

At a wave number the action is $S_{\mathrm{mode}}[\tilde X]=\langle\tilde X,\sigma(\tilde\Upsilon_\Phi)\tilde X\rangle$ with $\sigma(\tilde\Upsilon_\Phi)=2\pi i\tilde\Upsilon_\Phi+\frac{iϙ}{h}\tilde A_\Phi$: the symbol is the operator and the form is the action, with no integration by parts, no boundary term, no test field, and the form is a number for each amplitude. Varying gives $\delta Q=\operatorname{Sc}[\delta X^{*}\mathcal SX]$ and stationarity is $\mathcal SX=0$, the coupled Dirac equation at the wave number, in one exact line. A variation at a mode cannot see a boundary condition, a topological charge or a spatially varying coefficient, because a mode is defined only where the coefficients are constant.

### 3. The second variation is one number, for a new reason

Substituting the first equation of the pair into the second gives $2\pi i\tilde\Upsilon_{\Phi,\mathrm{gco}}^{\natural}2\pi i\tilde\Upsilon_{\Phi,\mathrm{gco}}\tilde\Xi_R=4\pi^{2}\nu_m^{2}\tilde\Xi_R$, and the left side is a scalar because $\tilde Q^{\natural}\tilde Q=\tilde Q\tilde Q^{\natural}=\langle\tilde Q\rangle_{\natural}$ is central with no vector part — the last entries cancel since a quaternion unit anticommutes with every other unit and squares to minus the scalar. The free article's reason was the order-independence of the norm; that reason is not available here, because the shifted element is not the symbol of a gradient, and what is used instead is the $\natural$-square, which works for any element. The number is $\langle2\pi i\tilde\Upsilon_{\Phi,\mathrm{gco}}\rangle_{\natural}-4\pi^{2}\nu_m^{2}=\pi^{2}-4\pi^{2}\nu_m^{2}$, with $\pi^{2}=\pi_t^{2}-\vec\pi^{2}=\frac{(2\pi)^{2}p^{\prime2}}{h^{2}}$ verified to $0.0\times10^{0}$, and the subtraction is by a central number and not inside the norm. The wrong object is $\langle2\pi i\tilde\Upsilon_{\Phi,\mathrm{gco}}-2\pi\nu_m\rangle_{\natural}=\pi^{2}+4\pi\nu_m\pi_t+4\pi^{2}\nu_m^{2}$, checked to $2.2\times10^{-16}$.

| $\nu_t^{\prime}$ | $\nu_x$ | $\nu_y$ | $A_t$ | $\pi^{2}$ | $\pi^{2}-\nu_m^{2}$ | the wrong object |
| --- | --- | --- | --- | --- | --- | --- |
| $1.2$ | $0.4$ | $0.2$ | $0.0$ | $1.2400$ | $0.750000$ | $3.410000$ |
| $1.2$ | $0.4$ | $0.2$ | $+0.5$ | $2.5225$ | $2.032500$ | $5.322500$ |
| $1.2$ | $0.4$ | $0.2$ | $-0.5$ | $0.3625$ | $-0.127500$ | $1.902500$ |
| $0.9$ | $0.6$ | $0.0$ | $+0.3$ | $1.0089$ | $0.518900$ | $3.136900$ |

A scalar potential of $\pm0.5$ moves the second variation across zero — $2.032500$ and $-0.127500$ — while the wrong object stays at $5.322500$ and $1.902500$ and does not cross, so the subtraction's placement is what carries the physics. A linear phase function translates the support of the field in momentum space and leaves $\pi$ where it was, because the shift of $\tilde A_\Phi$ and the shift of $k$ cancel in $\frac{h}{2\pi}$.

### 4. Zero, pole and the on-shell action

The mode form vanishes on every solution, which is the first-order Lagrangian's vanishing read in momentum space: the two kinetic terms reproduce the two mass terms and the four cancel pairwise, with residuals $2.2\times10^{-16}$, $5.0\times10^{-16}$ and $1.7\times10^{-16}$. It is the shell's vanishing and not an algebraic accident: at $k^{2}-4\pi^{2}\nu_m^{2}=2.740000$ the second residual was $5.58$ and $6.65$, and $\mathcal Q$ was $-16.908619$ and $-32.554945$. A functional that vanishes on every free solution and on every coupled solution cannot distinguish them, and the distinguishing information is in the operator. The variational output is the zero of $N=\pi^{2}-4\pi^{2}\nu_m^{2}$, so the solutions are supported where $\pi^{2}=\nu_m^{2}$, and the zero set is congruent to the free one by a translation. The zero-pole relation survives exactly at zero field strength and fails to be statable otherwise; and it is not a derivation of the integral, since the zero selects the support and the pole gives the weight and neither implies the other without the construction in between. The Legendre transform in the frequency returns one value because the symbol is linear, and the two branches are the two eigenvalues of the Hamiltonian at that wave number, which the coupling only translates.

### 5. Two objects are called a constraint, and only one is the coupling's

**A first-order action has primary constraints** — each part's conjugate momentum is a bilinear of the other, so the Legendre transform is not invertible, and **the count is the parent's because the connection adds nothing quadratic in a rate**. **The local central phase gives an orbit**, an exact symmetry along which the action selects no representative, so **no Lorenz condition is a consequence**. Confusing the two makes the coupling look as though it removes a constraint, or makes a gauge choice look imposed; it does neither.

### 6. The curvature is what cannot be a number

The parent's identity is $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}=\sum_\imath\tilde\nabla_{\Phi,\mathrm{gco},\imath}^{2}+\frac{2\pi iϙ}{h}\tilde F$ with $[\tilde\nabla_{\mathrm{gco},\Phi,\imath},\tilde\nabla_{\mathrm{gco},\Phi,\jmath}]=\frac{2\pi iϙ}{h}\tilde F_{\imath\jmath}$, checked there to $1.1\times10^{-5}$ on a test function. In this algebra a two-form is a pure vector, so $\tilde F^{\natural}=-\tilde F$, measured as a residual of $0.0\times10^{0}$, and a $\natural$-antisymmetric element cannot be in the centre. With $\tilde F=0$ the operator is a multiple of the identity and the second variation is the number; with $\tilde F\ne0$ the compatibility condition $(\sum_\imath\tilde\nabla_{\Phi,\mathrm{gco},\imath}^{2}+\frac{iϙ}{h}\tilde F-4\pi^{2}\nu_m^{2})\tilde\Xi_R=0$ is an equation between elements and not between numbers, and that is the precise sense in which the zero-pole relation stops. This does not say the coupled theory has no dispersion relation: the relation is an element equation whose scalar content has to be extracted. A constant connection has $\tilde F=0$ and is removable by a phase.

### 7. Per-mode charge, and what momentum space adds

The Noether charge, by Parseval, is a sum over modes with summand $\mathcal Q(\vec\nu_\Phi)=\frac{h}{2\pi}\operatorname{Sc}[X^{*}(\vec\nu_\Phi)X(\vec\nu_\Phi)]$ at one mode, up to the normalisation the element article fixes. The energy is the symbol at zero frequency, $E=\mathcal S(0,2\pi\vec\nu_\Phi)$, and the mass term shifts neither the charge nor the reality of the bilinear — it enters the symbol and removes the zero-frequency mode from the spectrum. The mode form is invariant under a constant central phase for the free and coupled actions alike, the largest deviation over fifty draws at $\alpha=0.7,1.9,3.1$ being $1.1\times10^{-14}$, so the local symmetry is invisible at a single mode and a single mode cannot supply the current; the contrast is the Proca field term $\frac12[\pi A]^{2}$, a square of a linear form, which acquires $e^{2i\alpha}$ and so is invariant only when the phase squares to one, whereas the Dirac action pairs field with conjugate and is invariant under any phase. Momentum space adds one identity, that the fixed-frequency action is the quadratic form whose kernel is the symbol; it adds nothing to the physics, no new current, no new solution, and the boundary term, the varying coefficient and the operator ordering need position space.

## Five-Sentence Summary

1. The coupling translates the symbol's argument instead of adding a term, so the coupled mode form is the free one with $\tilde P'_\Phi=h\tilde\Upsilon_\Phi+ϙ\tilde A_\Phi$ in place of $h\tilde\Upsilon_\Phi$, and every free statement transfers.
2. At a wave number the action is a quadratic form whose kernel is the symbol, and stationarity is exactly the symbol's vanishing.
3. The second variation is the number $\pi^{2}-4\pi^{2}\nu_m^{2}$, obtained from the $\natural$-square's centrality, with the wrong object $\pi^{2}+4\pi\nu_m\pi_t+4\pi^{2}\nu_m^{2}$ checked to $2.2\times10^{-16}$ and failing to cross zero where the right one does.
4. The mode form vanishes on shell — residuals of order $10^{-16}$ — while off shell at $k^{2}-4\pi^{2}\nu_m^{2}=2.740000$ the residuals are $5.58$ and $6.65$, and the zero set is the free one translated.
5. The number exists only at zero field strength, because the curvature is a $\natural$-antisymmetric pure vector that cannot be central, so the coupled compatibility condition is an element equation.

## One-Sentence Version

At a fixed wave number the coupled Dirac action is a quadratic form whose symbol is the free one with a translated argument, its second variation is the number $\pi^{2}-4\pi^{2}\nu_m^{2}$, and that number survives only where the field strength vanishes, since the curvature cannot be a central scalar.

## What This Simplification Omits

- The conventions section, the aside on the parent's test field's two modes, the detailed degeneracy discussion of the Legendre transform, the open questions and the notation table.

Kept: the claim; the symbol list; the translation identity with its residual; the stationarity line; the second variation with the centrality argument, the wrong object and the four-row table with its crossing; the on-shell and off-shell numbers with the congruence; the curvature argument with both residuals and the element-equation statement; and the per-mode charge, phase invariance with its deviation, Proca contrast and the adds/nothing-added division.
