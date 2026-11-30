# __The Fourier Transform and the Coupled Dirac Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-coupled-dirac-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Under the transform the gradient becomes the multiplier $2\pi i\tilde\Upsilon_\Phi$, so the coupling's transform is a multiplier exactly when $\tilde A_\Phi$ is constant — equivalently exactly when the field strength vanishes — a profile of degree $d$ giving a momentum-space operator of order $d$; the shift of the wave number is therefore a translation that cannot resize the norm, and local invariance with a linear phase is a rigid translation of the spectrum's support.

**Symbols:** $\tilde\nabla_\Phi$ the gradient, $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi iϙ}{h}\tilde A_\Phi$ the covariant derivative with $\tilde A_\Phi$ the connection and $ϙ$ the charge; $\tilde\Upsilon_\Phi=2\pi i\nu_t^{\prime}e_t+2\pi\vec\nu_\Phi$ the wave-number element with $2\pi\nu_t^{\prime}=\frac{\omega}{c}$; $\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+\frac{ϙ}{h}\tilde A_\Phi$; $\natural$ the quaternion conjugate and norm pairing, $\langle\cdot\rangle_\natural$ the norm; $m$ the mass, $\nu_m=\frac{mc}{h}$, $h$ the action quantum, $c$ the speed of light; $\digamma_{\mathrm{cph}}=\exp(i\theta_{\mathrm{cph}})$ the central phase with $\theta_{\mathrm{cph}}=\frac{2\piϙ\Gamma}{h}$ and $\Gamma$ the phase function; $\tilde A_\Phi=ia_te_t+\vec a$ with $a_t,\vec a$ real, $p^{\prime}=h\tilde\Upsilon_{\Phi,\mathrm{gco}}$ the kinetic four-momentum; $\mathcal D$ the symbol; $L$ the grid length and $m$ the integer mode index in the bench.

## The Load-Bearing Ideas

### 1. The symbol, and the entries that stop being conjugates

The transform rules are $\tilde\nabla_\Phi\mapsto2\pi i\tilde\Upsilon_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}\mapsto2\pi i\tilde\Upsilon_\Phi^{\natural}$, so on a plane wave the coupled operator is $2\pi i\tilde\Upsilon_\Phi+\frac{iϙ}{h}\tilde A_\Phi=i(\tilde\Upsilon_\Phi+\frac{ϙ}{h}\tilde A_\Phi)=2\pi i\tilde\Upsilon_{\Phi,\mathrm{gco}}$ — the derivative is a multiplier in every setting, the connection in one. The free symbol is $\natural$-symmetric and the coupled one is not: the two off-diagonal entries $2\pi i\tilde\Upsilon_\Phi$ and $2\pi i\tilde\Upsilon_\Phi^{\natural}$ are conjugates, while $2\pi i\tilde\Upsilon_\Phi+\frac{iϙ}{h}\tilde A_\Phi$ and its conjugate differ unless $\tilde A_\Phi^{\natural}=\pm\tilde A_\Phi$, which is the parent's electric–magnetic split read as a symmetry of the symbol. The diagonal entries do not move: they are $-2\pi\nu_m$ in both slots, a real central number the connection cannot touch, because the mass coefficient is a scalar multiplying the field. Under the constant-connection licence of this section the symbol is Hermitian in every entry, a sum of two Hermitian elements, checked over one hundred random material-sector connections.

### 2. The criterion and the ladder of orders

| profile degree $d$ of $\tilde A_\Phi$ | momentum-space operator |
| --- | --- |
| $d=0$, constant | a multiplier |
| $d=1$, linear | first-order differential operator |
| $d=2$, quadratic | second-order differential operator |
| general | a convolution, with no symbol at a wave number |

The mechanism is one theorem: the transform of a product is a convolution, $\mathcal F[fg]=\mathcal F[f]*\mathcal F[g]$, so a multiplication becomes an integral operator whose kernel is the transform of the multiplier. The coupling is a multiplier if and only if its transform is a delta, and that holds if and only if $\tilde A_\Phi$ is constant: on a grid of $64$ samples a constant multiplier's transform carried the fraction $1.0000000000000000$ of its weight in one bin and $0.00\times10^{0}$ in every other, and a field supported on three wave numbers came back supported on the same three. With a linear profile $A(x)=ax$ the product's transform was reproduced by the first-order operator $ia\frac{L}{2\pi}\frac{\mathrm d}{\mathrm dm}$ with residual $1.38\times10^{-16}$ of the peak over the whole grid; with a quadratic profile the second-order operator fitted with residual $2.35\times10^{-16}$ while the best first-order operator left $1.99\times10^{-1}$, so the fit discriminates in both directions. The middle rung is the load-bearing one because of local invariance: a constant connection is a gradient on flat space, so the multiplier case is the zero-curvature case, and a linear connection with constant field strength is not a gradient; hence the coupling is a multiplier in some representative exactly when the field strength vanishes, and when the curvature is nonzero no representative removes the operator character. The criterion does not say a non-constant coupling is a small correction, nor that the order is a property of the physics: a weak linear connection spreads a single mode over all sixty-four, a strong constant one spreads nothing.

### 3. Local invariance with a linear phase is a translation

The parent's law is $\tilde\Xi_2=\digamma_{\mathrm{cph}}\tilde\Xi$ with $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$; local invariance is a translation in momentum space when the central phase is linear, and a phase is linear in the position exactly when its gradient is constant. One mode at index $11$ of $128$, multiplied by a linear $\exp(i\theta_{\mathrm{cph}})$, came back as one mode at index $24$ for a representative gradient of thirteen modes and at index $40$ for another; one mode multiplied by a quadratic central phase came back occupying $128$ of $128$ modes, with the largest single coefficient carrying $0.465$ of the total weight, and no translation reproduces that spectrum. What the translation buys: for a linear central phase the covariant wave number is the canonical one shifted by a constant, the support moves rigidly, and every statement about the spectrum that depends on shape is unchanged — which is why the constant-potential case of the parent is solvable in closed form.

### 4. The shift translates the norm and cannot resize it

At constant $\tilde A_\Phi$ the norm is the interval at the shifted argument, $\langle2\pi i\tilde\Upsilon_{\Phi,\mathrm{gco}}\rangle_\natural=(2\pi\nu_t^{\prime}+\frac{ϙ}{h}a_t)^{2}-\left|2\pi\vec\nu_\Phi+\frac{ϙ}{h}\vec a\right|^{2}=\frac{(2\pi)^{2}p^{\prime 2}}{h^{2}}$ with $\tilde A_\Phi=ia_te_t+\vec a$. The reason is that a translation cannot change a shape: the norm is one fixed quadratic form of four real numbers, evaluated at the translated numbers it is the same form at a new origin, and the surface is congruent to the free one by a translation rather than a Lorentz transformation. The temptation to write the norm of the sum as the sum of the norms is rejected: over fifty random pairs of momenta and connections the correct identity held with deviation $0.0$ while the additive form failed. With $\tilde P_{\Phi,\mathrm{gco}}=h\tilde\Upsilon_{\Phi,\mathrm{gco}}$ the same identity reads $\langle i\tilde P_{\Phi,\mathrm{gco}}\rangle_\natural/\frac{h^{2}}{4\pi^{2}}=p^{\prime 2}/\frac{h^{2}}{4\pi^{2}}$, again with deviation $0.0$. The clause that must travel with it: all of this holds at constant $\tilde A_\Phi$; for a position-dependent connection there is no single shifted argument at a point and no norm to evaluate.

### 5. Limits and what the article does not do

The symbol exists where the connection is constant and the ladder's floors are exact there; a position-dependent connection replaces the symbol by a convolution, still self-adjoint for the Hermitian pairing because the position-space multiplier is. The order of the operator is representative-dependent and not invariant, while the floor of the ladder — the vanishing of the curvature — is; a reader who takes the order for a physical quantity will find it changing. The abelian component form matters: the parent's coupling separates into components because the coefficients are central scalars, and the convolution theorem used is the central-kernel form. The transform carries $\mathbb B$-valued functions to $\mathbb B$-valued functions and does not carry a material-sector field to an informational-sector field, and there is no new prediction and no new solution: the equation, its transformation law, its constant-potential solutions and its Larmor rate are the parent's.

## Five-Sentence Summary

1. The gradient becomes $2\pi i\tilde\Upsilon_\Phi$ under the transform, so the coupled symbol is $2\pi i\tilde\Upsilon_{\Phi,\mathrm{gco}}$ and its off-diagonal entries cease to be conjugates unless the connection is purely electric or purely magnetic.
2. Because a product transforms to a convolution, the coupling is a multiplier exactly when the connection is constant, equivalently when the field strength vanishes.
3. A profile of degree $d$ gives an operator of order $d$, with residuals $1.38\times10^{-16}$ for the linear bench and $2.35\times10^{-16}$ against $1.99\times10^{-1}$ for the quadratic one.
4. Local invariance with a linear phase translates the spectrum's support rigidly, one mode at index $11$ going to $24$ or $40$ of $128$, while a quadratic phase spreads one mode over all $128$.
5. The shift translates the norm and cannot resize it — $p^{\prime 2}$ at the shifted argument, with the additive error rejected at deviation $0.0$ — and the order is representative-dependent while the zero-curvature floor is not.

## One-Sentence Version

Transforming the coupled equation turns the gradient into a multiplier and the coupling into a convolution whose order is the degree of the connection's profile, so the coupling is a multiplier exactly at zero field strength, the constant-potential shift is a rigid translation of the mass shell, and the operator's order is a property of the representative rather than of the physics.

## What This Simplification Omits

- The sector statements in full, the position-dependent-symbol discussion, the companion polar article's comparison, the open questions and the notation table.

Kept: the claim; the symbol list; the symbol with the conjugate-entry failure and the untouched diagonal; the ladder table with the convolution mechanism and all bench residuals; the transformation law with the mode counts; the norm identity with the guard; and the limits with the representative-dependence clause.
