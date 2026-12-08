# __The Fourier Transform and the Dirac Equation in Biquaternionic Form (simplified)__

----> <a href="the-fourier-transform-and-the-dirac-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Fourier transform turns the mixed position-space Dirac operator — anti-Hermitian gradient beside Hermitian mass coefficient — into a pure multiplier whose entries are all Hermitian; the light cone is exactly the locus where the wave-number element divided by $2i\nu_t^{\prime}$ is idempotent, the transform preserves the Hermitian form by Plancherel and breaks the quaternionic norm because its scalar part is holomorphic, and the interval survives only as the level set $-\nu_m^2$ of the symbol.

**Symbols:** the symbol rule $\partial/\partial R_\imath\mapsto2\pi\rho\,\omega_\imath$ with $\rho$ a root of $-1$, taken $\rho=i$; $\theta_{\mathrm{pwp}}=p\cdot x$; $\tilde\Upsilon_\Phi=\tilde P_\Phi=i\nu_t^{\prime}e_t+\vec\nu_\Phi$ with $2\pi\nu_t^{\prime}=\omega$, in $\mathbb{B}_\Phi$ and anti-Hermitian, while $2\pi i\tilde\Upsilon_\Phi\in\mathbb{B}_\Psi$ is Hermitian; $\vec u_n=2\pi\vec\nu_\Phi/(2\pi\nu_t^{\prime})$ the momentum's direction; $\tilde\Pi_{\mathrm{id}}$ the wave-number projector; $\mathrm{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The symbol: mixed in position space, pure in momentum space

On a plane wave $\tilde\nabla_\Phi e^{-i\theta_{\mathrm{pwp}}}=2\pi i\tilde\Upsilon_\Phi e^{-i\theta_{\mathrm{pwp}}}$ and $(\tilde\nabla_\Phi)^{\natural}e^{-i\theta_{\mathrm{pwp}}}=2\pi i\tilde\Upsilon_\Phi^{\natural}e^{-i\theta_{\mathrm{pwp}}}$, so in momentum space the operator is the multiplier $\mathcal{D}(\tilde\Upsilon_\Phi)=\begin{pmatrix}-2\pi\nu_m & 2\pi i\tilde\Upsilon_\Phi\\ 2\pi i\tilde\Upsilon_\Phi^{\natural} & -2\pi\nu_m\end{pmatrix}$ acting on the column of the two parts.

The diagonal entries are the real central number $-\nu_m$, Hermitian; the off-diagonal entries are $2\pi i\tilde\Upsilon_\Phi$, which is $-\nu_t^{\prime}e_t+i\vec\nu_\Phi$ with real temporal coefficient, and its $\natural$-conjugate. "Pure $\mathbb{B}_\Psi$" means each entry is Hermitian, not that the operator is one element of the Hermitian sector — the sector is a real subspace, not an algebra, so a matrix of its elements is the only object that could be the symbol.

In position space the gradient is anti-Hermitian for the pairing, $(\tilde\nabla_\Phi)^{*}=-(\tilde\nabla_\Phi)^{\natural}$, so its left multiplication is anti-self-adjoint while the mass coefficient is Hermitian: the position-space operator has no single Hermiticity character, and the transform is the difference. The sector change is one central $i$, used in one place: the same $i$ inside the material time that makes the temporal kinetic term self-adjoint without disturbing the spatial ones.

### 2. The massless shell is the idempotent variety

$\tilde\Upsilon_\Phi^2-2i\nu_t^{\prime}\tilde\Upsilon_\Phi=(-\nu_t^{\prime2}e_t+2i\nu_t^{\prime}\vec\nu_\Phi-\nu_\Phi^2e_t)-(-2\nu_t^{\prime2}e_t+2i\nu_t^{\prime}\vec\nu_\Phi)=(\nu_t^{\prime2}-\nu_\Phi^2)e_t$: the right side is the interval, vanishing exactly where $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_t^{\prime2}+\nu_\Phi^2$ vanishes, which is the light cone.

So on the cone $\tilde\Upsilon_\Phi^2=2i\nu_t^{\prime}\tilde\Upsilon_\Phi$, and dividing by the temporal part gives the projector $\tilde\Pi_{\mathrm{id}}=\frac{\tilde\Upsilon_\Phi}{2i2\pi\nu_t^{\prime}}=\frac12(e_t-i\vec u_n\cdot\vec e)$ with $\vec u_n$ a real unit vector. The defect of idempotency is the interval in closed form: $\tilde\Pi_{\mathrm{id}}^2-\tilde\Pi_{\mathrm{id}}=-\frac{\nu_t^{\prime2}-\nu_\Phi^2}{4\nu_t^{\prime2}}e_t$ — off the cone the object fails to be a projector by exactly the interval over four times the frequency squared, and a central multiple of $e_t$ is the sharpest form the statement can take.

The other sign of $\vec u_n$ gives the other projector: $\tilde\Pi_{\mathrm{id},\pm}=\frac12(e_t\pm i\vec u_n\cdot\vec e)$ with $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0$ and $\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$ — two orthogonal rank-one projectors summing to the identity, so the sign of the momentum's direction is the only discrete data the cone carries.

Because $\tilde\Upsilon_\Phi=2i\nu_t^{\prime}\tilde\Pi_{\mathrm{id},-}$ and $\tilde\Upsilon_\Phi^{\natural}=2i\nu_t^{\prime}\tilde\Pi_{\mathrm{id},+}$, the massless member $2\pi i\tilde\Upsilon_\Phi w=0$ is $\tilde\Pi_{\mathrm{id},-}w=0$, solved by $w=\tilde\Pi_{\mathrm{id},+}u$ for arbitrary $u$, with the mirror statement for the conjugate member: the two solution spaces are the two complementary minimal left ideals, and the sign of the direction selects which member gets which.

### 3. What the transform preserves and what it breaks

The Hermitian form survives: the kernel is central, so the transform acts on each coefficient separately, and a unitary transform on coefficients preserves the modulus-squared sum — this is Plancherel, and it is why every amplitude the corpus computes in momentum space is a Hermitian-pairing amplitude.

The quaternionic norm does not survive, and its failure is not a normalization: $\mathrm{Sc}(ff^{\natural})=\sum_\alpha c_\alpha^2$ is a holomorphic quadratic form in the complex coefficients, with no conjugate anywhere. The numbers are unambiguous: on the same 64 samples the summed scalar part went from $-16.861768-42.722374\,i$ in position space to $-15.112387-17.526486\,i$ in momentum space — the real part moved by a tenth and the imaginary part changed by more than a factor of two; for a real 64-sample field it went from $56.651597$ to $-6.686526$, and the exact identity behind the number is $\sum_\imath\mathcal F[\{c_\alpha\}]_{\imath}^2=\sum_nc_nc_{-n}$, which held to $1.6\times10^{-13}$.

So the transform of the norm is the reflected overlap of the field with itself, not the norm, and the two agree only for a field symmetric under reflection. The reason is that one form is holomorphic and the other is not: the Hermitian form pairs a coefficient with the conjugate of another, the quaternionic norm pairs a coefficient with itself, and a unitary change of basis respects the first and cannot respect the second. The consequence is exact: the quaternionic norm is indefinite — negative on the centre — so it could never have been a norm on a space; what it can be is a quadratic form evaluated on a single element.

### 4. The interval as a level set

On the symbol both forms are evaluable and they disagree: $\langle\tilde\Upsilon_\Phi\rangle_\natural=-\nu_t^{\prime2}+\nu_\Phi^2$ is indefinite with hyperboloid level sets, while $\mathrm{Sc}(\tilde\Upsilon_\Phi^{*}\tilde\Upsilon_\Phi)=\nu_t^{\prime2}+\nu_\Phi^2$ is positive with sphere level sets. On the mode $2\pi\nu_\Phi=3$, $2\pi\nu_t^{\prime}=5$ the first is $-16$ and the second $34$; the first takes the value $-\nu_m^2$ at $2\pi\nu_m=4$, so that mode lies on the shell. The Dirac addition is the value and the degeneration: the level is $-\nu_m^2$, so the shell is the level set of the symbol's own quaternionic norm at minus the mass squared, and at $\nu_m=0$ the level is $0$ and the level set is the cone.

This is why the corpus says the interval is the symbol: a quadratic form that cannot survive as a norm on fields survives as a level set on the multiplier, and the transform is what makes the multiplier the only object it can be evaluated on.

### 5. Checks, limits, and the denial restated

The computations were checked: over five random null momenta $|\tilde\Pi_{\mathrm{id}}^2-\tilde\Pi_{\mathrm{id}}|$ came out at most $5.6\times10^{-17}$, $|2\,\mathrm{Sc}\,\tilde\Pi_{\mathrm{id}}-1|$ at most $1.1\times10^{-16}$, the same defect formula held off the cone to $2.8\times10^{-17}$ at five further momenta, and one off-cone instance with $2\pi\nu_t^{\prime}=1$ and $2\pi\nu_\Phi=0.7$ gives a defect of $0.1275$. The orthogonal product $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0$ was checked at $5.6\times10^{-17}$ over the same five momenta, and the two kernels were checked over four null momenta.

The limits: the symbol is a constant element only where the operator's coefficients are constant, so the free equation transforms exactly and with a potential the symbol depends on position; the transform's image is always $\mathbb{B}$-valued and the sector statements are about coefficients; and Plancherel holds for a root with $\rho^{*}=-\rho$, which the central imaginary satisfies, no display depending on the constant or the sign of the exponent. The denial, stated once: the transform acts on $\mathbb{B}$-valued functions and returns $\mathbb{B}$-valued functions — a $\mathbb{B}_\Phi$-valued field does not become $\mathbb{B}_\Psi$-valued, and every sector flip is a statement about the coefficient of one multiplier. Nothing here is a new prediction or a new solution: the equation, its solutions and the physics are the parent's, and what the transform adds is where the light cone sits in the wave-number variables and what it does to the two forms the algebra carries.

## Five-Sentence Summary

1. In position space the Dirac operator is mixed, with an anti-Hermitian gradient beside a Hermitian mass, while in momentum space it is a multiplier whose every entry is Hermitian.
2. The transform is multiplication by one central $i$, and the light cone is exactly where $\tilde\Upsilon_\Phi/(2i\nu_t^{\prime})$ is idempotent, with defect the interval over four times the frequency squared.
3. On the cone the projector is $\frac12(e_t-i\vec u_n\cdot\vec e)$, its two signs are orthogonal complementary projectors, and they select the two minimal left ideals the two massless members annihilate.
4. Plancherel preserves the Hermitian form, but the quaternionic norm is holomorphic and becomes the reflected overlap, moving from $-16.861768-42.722374i$ to $-15.112387-17.526486i$ on 64 samples.
5. The indefinite quadratic structure survives only on the symbol, where the shell is the level set $-\nu_m^2$ and the cone the level $0$.

## One-Sentence Version

The Fourier transform converts the mixed position-space Dirac operator into a Hermitian-entry multiplier, identifies the light cone with the idempotent variety of the wave-number element, preserves the Hermitian form while breaking the holomorphic quaternionic norm, and leaves the interval as the level set $-\nu_m^2$ of the symbol.

## What This Simplification Omits

- The generalisation of the corpus's null-vector display, the detailed derivation of the symbol entries, the open-questions section, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the plane-wave gradient identities and the full symbol matrix; the entry-by-entry Hermiticity and the meaning of "pure $\mathbb{B}_\Psi$"; the position-space asymmetry with $(\tilde\nabla_\Phi)^{*}=-(\tilde\nabla_\Phi)^{\natural}$; the central-$i$ mechanism; the squaring identity and its interval value; the projector, the defect formula in closed form and the off-cone reading; the two signs, orthogonality and completeness; the only discrete datum of the cone; the two ideal kernels; Plancherel and its use; the holomorphic quadratic form; both numeric pairs with the tenth/factor-of-two reading; the identity $\sum\mathcal F[\{c_\alpha\}]^{2}=\sum c_nc_{-n}$ at $1.6\times10^{-13}$; the reflection reading; the holomorphic-versus-antiholomorphic reason; the indefiniteness consequence; both symbol values on $2\pi\nu_\Phi=3$, $2\pi\nu_t^{\prime}=5$ and the shell at $2\pi\nu_m=4$; the level-set reading at $-\nu_m^2$ and $0$; all five tolerance values ($5.6\times10^{-17}$, $1.1\times10^{-16}$, $2.8\times10^{-17}$, $0.1275$, four kernels); the three limits; the denial about sector flipping; and the no-new-prediction statement.
