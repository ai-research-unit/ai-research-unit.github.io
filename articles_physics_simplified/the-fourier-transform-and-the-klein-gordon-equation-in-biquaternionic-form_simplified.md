# __The Fourier Transform and the Klein–Gordon Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-klein-gordon-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Klein–Gordon operator has no first-order scalar square root because its symbol is a rank-four quadric while a product of two linear forms has rank at most two, and a constant complex vector coefficient restores a factorization only at the price of non-central factors that shift the cone, supply the mass, and remove one direction of propagation.

**Symbols:** $\tilde\Upsilon_\Phi=i\nu_t^{\prime}e_t+\vec\nu_\Phi$ the wave-number element with $2\pi\nu_t^{\prime}=\omega/c$; $\langle\cdot\rangle_\natural$ the quaternion norm; $\ell_1,\ell_2$ linear forms; $\vec F=-E-iH$ the constant complex vector coefficient with real vectors $E$ and $H$; $(\cdot,\cdot)$ the Euclidean inner product; $\nu_m=mc/h$; $r_t^{\prime}=ct^{\prime}$; $\theta_{\mathrm{pwp}}$ the plane-wave phase.

## The Load-Bearing Ideas

### 1. The symbol and its rank

The symbol of $\Box_\Phi-4\pi^2\nu_m^2$ is $-\langle\tilde\Upsilon_\Phi\rangle_\natural-4\pi^2\nu_m^2=2\pi\nu_t^{\prime 2}-4\pi^2\nu_\Phi^2-4\pi^2\nu_m^2$, a scalar quadratic form of rank four whose zero set is the two-sheeted mass hyperboloid; the operator has no first-order scalar square root, and the rank of that form is the reason.

The counting argument: a product of two linear forms $\ell_1\ell_2$ has symmetrized matrix $(\ell_1\ell_2^T+\ell_2\ell_1^T)/2$ of rank at most two, while the Klein–Gordon form has matrix $\operatorname{diag}(1,-1,-1,-1)$ of rank four, so the two ranks differ by two and no product of two linear forms reaches four. This is the parent's anticommutation argument and not a rival: the parent shows $B=-A$ and $A\vec e_\imath+\vec e_\imath A=0$ for all three units force $A=0$, and then the constant term $AB=-A^2$ cannot equal $-\nu_m^2$.

The zero set says what a factorization would have to look like: the hyperboloid has two sheets, and the two sheets are the two frequency branches $\omega=\pm c\sqrt{4\pi^2\nu_\Phi^2+4\pi^2\nu_m^2}$, so a factorization would have to split the quadric into two linear factors each vanishing on one sheet. What the obstruction is not: it is not an obstruction to a first-order system, since the conjugate pair writes the equation as a first-order system in the field and its rate of change, and that always exists; nor is it an obstruction to a first-order root on a carrier, since the operator does have a first-order spinor square root acting on a Peirce carrier.

### 2. The vector coefficient does factor, and the product is scalar

With a constant complex vector coefficient the operator does factor, and in momentum space both factors are linear and their product is the quadric: $(-\vec\zeta+\vec F-i\omega)(\vec\zeta-\vec F-i\omega)=(\vec\zeta-\vec F,\vec\zeta-\vec F)-\omega^2$. The product is scalar, and that is the whole mechanism: the two cross terms cancel because $i\omega$ is central and the two vector symbols commute with it, and what survives depends on $\vec F$ only through the shifted combination $\vec\zeta-\vec F$. The identity is measured on the symbols: over three hundred random draws of a wave number, a frequency and a complex coefficient, the product had vector part below $8.9\times10^{-16}$ and scalar part equal to the Euclidean quadratic form to the same order.

Two prices, both exact. First, the parent's: in the compensated operator $\Box_A+(\vec F,\vec F)+2i(\vec F,\vec\nabla_\Phi)$ the mass and the directional term both come from the one coefficient $\vec F$, so setting $\vec F=0$ removes both. Second, the rank argument's structural point: the factors are not central, their symbols being biquaternion-valued vectors with zero scalar part — not an accident but the same obstruction read as a rank statement. So the two statements are one statement: "the operator does not factor into first-order scalar operators" and "a vector coefficient whose norm supplies the mass does factor" are not in tension, the first forbidding central factors and the second supplying non-central ones. The compensation is visible: in the factored case the symbol is a perfect square in the shifted variable, $(\vec\zeta-\vec F)^2-\omega^2$, a difference of two squares whose spatial part is the square of one linear form.

### 3. The zero set: real part shifts, imaginary part masses

With $\vec F=-E-iH$ for real vectors, $\omega^2=(\vec\zeta-E)^2-|H|^2-2i(\vec\zeta-E)\cdot H$, so a real frequency requires $(\vec\zeta-E)\cdot H=0$, and on that surface $\omega^2=|\vec\zeta-E|^2-|H|^2$; the expansion is exact, verified to $7.1\times10^{-15}$ over four thousand random pairs.

A real coefficient gives a massless cone, displaced: for $H=0$ the constraint is empty and $\omega^2=|\vec\zeta-E|^2$ — the light cone with its apex at $\vec\zeta=E$, so the real part of the coefficient shifts the pattern and contributes no mass. An imaginary coefficient gives the mass and removes one direction: for $H\neq0$ the real solutions live in the plane through $\vec\zeta=E$ perpendicular to $H$, where the dispersion is a hyperboloid of mass $|H|$, with $\omega^2$ reaching $-0.250$ at $|H|=0.5$ and $-0.810$ at $|H|=0.9$.

The parent's $m^2=(\vec F,\vec F)=|E|^2-|H|^2+2i(E,H)$ is the comparison operator's mass and not this one; that number is positive for a real coefficient and changes sign at $|E|=|H|$, which is not where anything happens to the factored spectrum. The three comparison values are $0.640$ for a real coefficient with $|E|=0.8$, $0.390$ for $E=(0.8,0,0)$ with $H=(0,0.5,0)$, and $-0.560$ for $E=(0.5,0,0)$ with $H=(0.9,0,0)$, while the factored operator's mass vanishes only at $H=0$, where it is massless for every $E$. This tabulation does not claim that the three comparison values are three theories: the factored operator is a mathematical object with a constant coefficient, and whether a physical setting realises each regime is a separate question.

### 4. The polar form has no symbol

The polar parent's amplitude equation is not linear, and a nonlinear equation has no symbol: at fixed phase the amplitude equation is linear in $r$ but at fixed amplitude it is not additive in the phase, and the pair is coupled in both directions. Each direction fails a different test: superposing two amplitudes gave a residual of $1.4\times10^{-14}$ against a scale of $6.4$, while superposing two phases gave $2.0$ against a scale of $4.0$ — so the equation is linear in neither variable of the pair, taken as the pair. That is why the polar case yields a section and not a second factorization: there is no quadric to test for reducibility, because there is no quadratic form.

### 5. The denial that survives, and the limits

The informational sector is not the Fourier dual of the material sector: every transform here acts on a $\mathbb{B}$-valued function and returns a $\mathbb{B}$-valued function, and no step carries a field out of its sector. The factorization is not a Fourier discovery either: the parent proves the obstruction in position space by anticommutation and the vector exception there by composition, and the transform only shows both in momentum space.

Limits: constant coefficients are the licence, since a symbol exists only where the coefficients are constant and a position-dependent coefficient replaces it by a convolution; the separation into component form depends on the coefficients being central scalars, which is what makes the symbol a scalar function of $\tilde\Upsilon_\Phi$; the article does not re-derive the kernel, the light-cone $\delta$-layer, the Bessel-type kernel and the exponential weight being the parent's; and the companion's spectrum and this article's rank are different measurements of one object.

## Five-Sentence Summary

1. The Klein–Gordon symbol is a rank-four quadric, and no product of two linear forms has rank above two, so there is no first-order scalar square root.
2. The zero set's two sheets are the two frequency branches, which is what a factorization would have to split.
3. A constant complex vector coefficient does factor, the product of the two non-central symbols being scalar and verified to $8.9\times10^{-16}$.
4. Its real part shifts the cone and contributes no mass, its imaginary part supplies the mass and restricts propagation to a plane.
5. The polar form has no symbol at all because it is nonlinear, and the informational sector is not the Fourier dual of the material one.

## One-Sentence Version

The Klein–Gordon operator fails to factor into first-order scalars by a rank count, and a vector coefficient restores a factorization only with non-central factors that shift the cone and supply the mass.

## What This Simplification Omits

- The open questions, the summary, the notation table, the further reading, and the details of the kernel.

Kept: the claim; the symbol list; the symbol's scalar form and rank; the rank-counting argument with both matrices; the anticommutation cross-reference; the sheet structure and both branches; the two things the obstruction is not; the factorization display with the central-$i\omega$ mechanism and the $8.9\times10^{-16}$ check; both prices including the non-centrality; the one-statement reading; the perfect-square remark; the $E$/$H$ expansion with $7.1\times10^{-15}$; the displaced cone and the restricted hyperboloid with $-0.250$ and $-0.810$; the comparison-versus-factored mass distinction with all three values $0.640$, $0.390$, $-0.560$; the no-three-theories disclaimer; the polar nonlinearity with both residuals and scales; the sector denial and the not-a-Fourier-discovery remark; and the four limits.
