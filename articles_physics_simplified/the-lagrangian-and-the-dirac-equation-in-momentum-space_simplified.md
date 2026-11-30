# __The Lagrangian and the Dirac Equation in Momentum Space (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-dirac-equation-in-momentum-space.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In momentum space each derivative becomes a multiplier, so the Dirac action becomes an algebraic quadratic form at each wave number, the real part becomes redundant because the bracket is the expectation of a Hermitian element, no integration by parts is needed, and the second variation is one central scalar $N(\tilde\Upsilon_\Phi)=k^2-4\pi^2\nu_m^2$ — which makes the action's zero and the propagator's pole one function read at its zero and at its inverse.

**Symbols:** $\tilde\Xi_L,\tilde\Xi_R$ the transforms of the field's two parts; $\tilde\Upsilon_\Phi=2\pi i\nu_t^{\prime}e_t+2\pi\vec\nu_\Phi$ the wave-number element with $2\pi\nu_t^{\prime}=\omega/c$; $k^2=4\pi^2\nu_t^{\prime2}-4\pi^2\nu_\Phi^2$; $\nu_m=mc/h$; $\mathrm{Sc}$ the coefficient of $e_t$; $\langle\cdot\rangle_\natural$ the norm (the central reduction of $2\pi i\tilde\Upsilon_\Phi^{\natural}2\pi i\tilde\Upsilon_\Phi$); $\mathcal{S}$ the symbol; $\mathcal{Q}(\vec\nu_\Phi)$ the charge per mode; $X$ the mode amplitude.

## The Load-Bearing Ideas

### 1. The transform is exact for a constant symbol

Every derivative is replaced by a multiplier, $\tilde\nabla_\Phi\mapsto2\pi i\tilde\Upsilon_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}\mapsto2\pi i\tilde\Upsilon_\Phi^{\natural}$, and the action becomes $S=\frac{hc}{4\pi}\int\frac{d^4k}{(2\pi)^4}\mathrm{Sc}[\tilde\Xi_L^{*}2\pi i\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_L+\tilde\Xi_R^{*}2\pi i\tilde\Upsilon_\Phi\tilde\Xi_R-2\pi\nu_m(\tilde\Xi_L^{*}\tilde\Xi_R+\tilde\Xi_R^{*}\tilde\Xi_L)]$ — the parent's four terms in the same order, with multipliers in place of derivatives.

Nothing differentiates anything: each term pairs the field at one wave number with the field at the same wave number through one element of $\mathbb{B}$, and there is no coupling between different wave numbers in the free case, so the action is a family of quadratic forms — a bookkeeping gain, not a physical one.

The licence is constancy: the mass is constant, so the free action transforms exactly and every display is exact; with a potential the symbol depends on position, the transform is a convolution, and the Hessian is not the symbol.

### 2. The real part becomes redundant

Because $2\pi i\tilde\Upsilon_\Phi$ is Hermitian, $\mathrm{Sc}(\tilde A^{*}2\pi i\tilde\Upsilon_\Phi\tilde A)=\overline{\mathrm{Sc}(\tilde A^{*}2\pi i\tilde\Upsilon_\Phi\tilde A)}$ for every element $\tilde A$: $\mathrm{Sc}(\tilde A^{*}H\tilde A)$ is real for every Hermitian $H$ and every $\tilde A$. The check covered one hundred random $\tilde A$ and as many random momenta, and the largest imaginary part of the bracket was $2.2\times10^{-15}$, so writing $\mathrm{Re}$ or not is the same functional.

This is the position-space mechanism seen twice: there the central $i$ sits in $R_t=ir_t^{\prime}$ and splits the four derivative directions into one anti-Hermitian and three Hermitian, and the real part cancels the one imaginary contribution; here the symbol's Hermiticity does that work. The real part was not decoration: without it the position-space functional is not real and the variation is not the pair; the claim is narrower — its work is done by the symbol once the transform is taken.

### 3. The variation is algebraic, and the second variation is one central scalar

The mode form $Q$ contains the amplitude and its conjugate and no derivative of either, so $\delta Q=\mathrm{Sc}[\delta X^{*}\mathcal{S}(\omega,2\pi\vec\nu_\Phi)X]$ with no integration by parts, no surface term and no boundary condition. Stationarity for every $\delta X^{*}$ forces $\mathcal{S}(\omega,2\pi\vec\nu_\Phi)X=0$, the symbol equation: the passage from action to equation is one line and exact.

Composing the pair, $2\pi i\tilde\Upsilon_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$ and $2\pi i\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, gives $2\pi i\tilde\Upsilon_\Phi^{\natural}2\pi i\tilde\Upsilon_\Phi\tilde\Xi_R=4\pi^2\nu_m^2\tilde\Xi_R$, and the left side is central: $2\pi i\tilde\Upsilon_\Phi^{\natural}2\pi i\tilde\Upsilon_\Phi=-\tilde\Upsilon_\Phi^{\natural}\tilde\Upsilon_\Phi=-\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=\langle2\pi i\tilde\Upsilon_\Phi\rangle_\natural=k^2$, both minus signs being $i^2$ and the middle step the norm's order-independence.

So the second variation is $\langle2\pi i\tilde\Upsilon_\Phi\rangle_\natural-4\pi^2\nu_m^2=k^2-4\pi^2\nu_m^2$ — a number, where the Hessian of a functional on a non-commutative algebra is normally an element or an operator. The check covered three momenta: on $k^2=7$ and on $k^2=0.4375$, $\langle\tilde\Upsilon_\Phi\rangle_\natural$ came out $-k^2$ and $\langle2\pi i\tilde\Upsilon_\Phi\rangle_\natural$ came out $+k^2$.

The mass must be subtracted as a central number and cannot sit inside the norm: $\langle2\pi i\tilde\Upsilon_\Phi-2\pi\nu_m\rangle_\natural=k^2+4\pi\nu_m2\pi\nu_t^{\prime}+4\pi^2\nu_m^2$, checked to $3.9\times10^{-16}$ over five momenta; on $2\pi\nu_t^{\prime}=1$, $2\pi\vec\nu_\Phi=(0.6,0,0)$ and $2\pi\nu_m=0.7$ the wrong object is $2.53$ and the right one is $0.64-0.49=0.15$.

### 4. Zero and pole are one object

The equation's solutions are supported exactly where the central scalar vanishes — the compatibility condition is $(k^2-\nu_m^2)\tilde\Xi_R=0$ — while the free propagator has its pole where the denominator $\langle\tilde\Upsilon_\Phi\rangle_\natural+\nu_m^2=-k^2+\nu_m^2$ vanishes, the negative of the second variation.

Writing $N(\tilde\Upsilon_\Phi)=k^2-4\pi^2\nu_m^2$, the variational statement is $N=0$ and the propagator is proportional to $1/N$: neither statement is more fundamental, and neither implies the other without the other's input. This is the precise sense in which the parent's third open question is closed — not by constructing the integral, but by showing that the extremum's object and the sum's kernel are one function's zero and its inverse, so a reader who takes the normalisation as an input has added a postulate the action did not need.

What the article does not claim: it does not evaluate the integral, compute a residue, or promote a bracket to a commutator, and it does not extend to an interacting mode where the Hessian is not central.

### 5. The constraints, the Legendre transform and the currents

At a mode the constraint is the frequency condition: the vanishing of the bracket's determinant is a quadratic in the frequency, because the two kinetic terms carry one power each and the mass couples them without one, so the dispersion surface has two sheets — meeting on the cone at $\nu_m=0$ and separated by $2\nu_m$ at finite mass — and the connection's temporal slot shifts the frequency while its spatial slots rotate the wave vector.

What is absent, and why: no Gauss law, because the connection is fixed at a mode; no boundary condition, because a variation at one momentum cannot see one; no restriction on the amplitude at a singular momentum. The Legendre transform is degenerate because the mode action is linear in the frequency: the derivative with respect to $\omega$ does not contain $\omega$, so the transform returns a condition on the amplitude rather than an energy, and its slope is $\frac{h}{2\pi}$ times the norm, the density per mode. The two branches are the two eigenvalues of the Hamiltonian at that wave number, distinguished by the sign of the eigenvalue and not by the sign of a root; on shell the form vanishes, so the transform must be taken before the equation is imposed.

The charge per mode is $\mathcal{Q}(\vec\nu_\Phi)=\frac{h}{2\pi}\mathrm{Sc}[X^{*}(\vec\nu_\Phi)X(\vec\nu_\Phi)]$ up to the element article's normalisation, and the step from the position-space charge to this display is Parseval's identity and nothing else; the energy is $E=\mathcal{S}(0,2\pi\vec\nu_\Phi)$, the symbol at zero frequency. The mass term shifts neither the charge nor the reality of the bilinear, entering the symbol and leaving the pairing alone; what it does is remove the zero-frequency mode from the spectrum.

What the transform adds: one identity — the action at a fixed frequency is the quadratic form whose kernel is the symbol — which turns the variational principle into linear algebra and the equation into a null space. What it relabels: the variational principle itself, since no new current appears and no equation is solved that the parent did not solve; an "action" at a mode is a density in frequency and wave number. What it cannot reach: the boundary term and the varying coefficient, which need position space, and the operator ordering, which is invisible at a constant symbol where left and right multiplication agree.

## Five-Sentence Summary

1. Because each derivative becomes a multiplier, the Dirac action at a fixed wave number is an algebraic quadratic form, exactly, for a constant symbol.
2. The multiplier is Hermitian, so the bracket is real for every field — largest imaginary part $2.2\times10^{-15}$ over one hundred random fields and momenta — and the real part removes nothing.
3. The variation is algebraic, so stationarity is the symbol equation with no boundary term, and composing the pair makes the second variation the central scalar $k^2-4\pi^2\nu_m^2$.
4. That scalar's zero is the shell and the propagator's pole is its inverse, so the action and the free kernel are one function read twice, with the normalisation not a free choice.
5. The constraint is the frequency condition with two dispersion sheets, the Legendre transform is degenerate and returns a condition rather than an energy, and the charge per mode is the amplitude's own bilinear.

## One-Sentence Version

In momentum space the Dirac action is an algebraic quadratic form per wave number whose second variation is the single central number $k^2-4\pi^2\nu_m^2$, so the variational zero and the propagator's pole are one function read at its zero and its inverse.

## What This Simplification Omits

- The conventions section's list of parent articles, the section on the constant-coefficient licence beyond the summary given, the full Legendre-transform discussion, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the multiplier map and the transformed action; the mode-by-mode reading; the licence; the Hermiticity argument with $2.2\times10^{-15}$ and the hundred-field check; the position-space comparison; the narrower claim about the real part; the variation with the positivity argument; the composed pair and the central reduction; the $k^2-4\pi^2\nu_m^2$ second variation; the three-momenta check at $k^2=7$ and $0.4375$; the wrong-object expression with $3.9\times10^{-16}$ and the $2.53$ versus $0.15$ numbers; the zero-pole identification with the denominator $-k^2+\nu_m^2$, $N=0$ and $1/N$; the non-claims; the frequency condition and two sheets; the absent items; the degenerate Legendre transform with its slope and the eigenvalue reading and the on-shell order; the charge per mode and the energy; the mass term's effect; the adds/relabels/cannot-reach ledger.
