# __The Fourier Transform and the Klein–Gordon Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-klein-gordon-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The seed identity $\tilde\nabla_\Phi S_{\tilde\Xi}=\tilde P_\Phi$ makes the transform's phase the action, the amplitude is what spreads the support, and the quantum potential is the residue of the missing symbol — so the polar theory has a symbol exactly when the amplitude is constant.

**Symbols:** $S_{\tilde\Xi}$ the action with $\theta_{\mathrm{pha}}=\frac{2\pi}{h}S_{\tilde\Xi}$; $\varrho\ge0$ the amplitude and $\rho_{\mathrm{num}}=\varrho^2$; $\tilde P_\Phi=i(E/c)e_t+\vec p$ the four-momentum with $E=-c\partial S_{\tilde\Xi}/\partial r_t^{\prime}$; $\tilde\Upsilon_\Phi=\tilde\nabla_\Phi S_{\tilde\Xi}/h$ the wave number; $\theta_{\mathrm{pwp}}=\mathrm{Sc}(\tilde\Upsilon_\Phi\tilde R_\Phi^\natural)$ the plane-wave phase; $\Box_\Phi/\varrho$ the curvature bracket; $\mathcal{F}$ the transform; $k_\theta$ the phase's wave number; $\hat r$ the transform of $\varrho$.

## The Load-Bearing Ideas

### 1. The phase of the transform is the action

Since $\tilde\Upsilon_\Phi=\tilde\nabla_\Phi S_{\tilde\Xi}/h$, pairing it with $\tilde R_\Phi$ returns $\frac{2\pi S}{h}$ whenever $S$ is linear, because a linear function is recovered from its gradient, so $\theta_{\mathrm{pwp}}=\mathrm{Sc}(\tilde\Upsilon_\Phi\tilde R_\Phi^\natural)=\frac{S_{\tilde\Xi}}{h}=\theta_{\mathrm{pha}}$ — the transform's angle and the action's angle are one number.

What the seed explains is the transform's own kernel: in element form $\mathrm{Sc}(\tilde\Upsilon_\Phi\tilde R_\Phi^\natural)$ is written as the natural pairing of a wave number with a position — a construction — and the polar identity says the same number is physical, being the action over $h$ with a gradient. The count is exact and single-mode: on a grid of $128$ samples a field $e^{-i\theta}$ with linear $\theta$ whose gradient is nine grid units of wave number came back occupying one sample of the transform, at the predicted index, with coefficient $1.000$ and every other coefficient below $5.0\times10^{-16}$ of it — the phase alone never produces a second occupied mode. The identity also fixes the sign, and the sign is the parent's: with $E=-c\partial S/\partial r_t^{\prime}$ the temporal slot of $\tilde\nabla_\Phi S$ is $+iE/c$, the temporal slot of $\tilde P_\Phi$. What it does not say: it does not say the phase of a general field is the action of a classical path, nor that $\theta_{\mathrm{pha}}$ is linear — it says that wherever both objects are defined, the transform's angle is the action's angle.

### 2. The amplitude is what spreads the support

For $\varrho e^{-i\theta}$ with linear $\theta$, the transform is the transform of the amplitude translated by the wave number: $\mathcal{F}[\varrho e^{-i\theta}](k)=\hat r(k-k_\theta)$ — the proof being the shift rule and nothing else, since a unit-modulus exponential of a linear phase translates the argument and the amplitude multiplies it. Measured as a convolution check: for a Gaussian amplitude of width $0.6$ times a linear phase, the transform of the product equalled the shifted transform of the amplitude alone to $2.6\times10^{-16}$ of the peak, and the peak coefficient equalled $\hat r(0)=0.239365$ — the amplitude's mean and not its maximum, as the shift rule requires.

The counts are the same counts, and that is the structural point: on a grid of $128$ samples the occupied count for $\varrho e^{-i\theta}$ matched that for $\varrho$ alone in every case — $1$ for a constant amplitude, $2$ for $\cos$, $49$ for a Gaussian of width $0.3$, $128$ for a Gaussian of width $1.2$ — with the phase absent from the count. So a symbol exists for the polar theory exactly when the amplitude is constant: a symbol is one coefficient at one wave number, and by the shift rule the coefficients are those of $\hat r$ moved, which are single-valued only when $\hat r$ is. The reading of the word changes with the count: for a constant amplitude the word has one free entry, the phase, read exactly through its gradient; for a varying amplitude it has two, and the transform reads $\hat r$ and $k_\theta$. A constant amplitude is where the two readings meet, since the free theory's plane waves have constant amplitude.

### 3. The quantum potential is the residue

Dividing the amplitude equation and multiplying by $-1$ gives $\langle\tilde\Upsilon_\Phi\rangle_\natural=-4\pi^2\nu_m^2+\frac{\Box_\Phi\varrho}{\varrho}$ — the free dispersion relation with one term added, and that term is the whole difference between the polar theory and a theory with a symbol. It is a residue, not a coefficient: it is local in $\varrho$, not a function of the wave number, and no symbol can contain it, since a symbol is a function of $\tilde\Upsilon_\Phi$ alone while this depends on the solution — two fields with the same wave number and different amplitudes have different equations.

Its size separates curvature from spread: the maximum of $|\Box_\Phi\varrho/\varrho|$ was $0.000$ for a constant amplitude, $0.999$ for $\cos x$, $3.775$ for a Gaussian of width $1.2$ and $1155.53$ for a Gaussian of width $0.3$ — the narrower amplitude having the larger curvature, as expected. But $\Box_\Phi\varrho=0$ is strictly weaker than constancy: an affine amplitude in one coordinate satisfies it and is not constant, so the quantum potential vanishes for it while its transform is not single-valued — which is why the symbol condition is stated in the amplitude finding and not here.

### 4. The transport equation has no symbol either, for a second reason

The transport equation is quadratic in the amplitude: it reads $\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec\nabla_\Phi S)-\partial_{r_t^{\prime}}(\rho_{\mathrm{num}}\partial_{r_t^{\prime}}S)=0$ with $\rho_{\mathrm{num}}=\varrho^2$, and under the transform the divergences become products of transforms, so there is no single coefficient per wave number. The two equations fail differently and the difference is worth keeping: the amplitude equation fails because its coefficient depends on the solution, the transport equation because it is nonlinear in the amplitude — the first failure is a coefficient's, the second a product's. The polar variational parent sharpens this: its momenta are genuine Legendre conjugates to the polar parameters and its Hamiltonian structure is well defined, but that structure is not a symbol.

### 5. The Legendre denial

An invertible Legendre transform is not a Fourier transform: the polar variational parent's four momenta are derivatives of the Lagrangian density with respect to the rates of the polar parameters, taken at each event, and a Legendre transform between a field and its conjugate momentum exchanges variables at one event, while the Fourier transform exchanges a function with a function of wave number. The denial has teeth because the two can look alike — both invertible, both exchanging a function with a transform, both used to simplify an equation — and what separates them is what the variables are. So the article transforms the field and not the parameters: every display is a transform in $\tilde R_\Phi$, with $\varrho$ and $\theta_{\mathrm{pha}}$ carried along as coefficients, and nothing transforms $\varrho$ or $\theta_{\mathrm{pha}}$ themselves.

Limits: the constant-amplitude case is the licence, so every statement about a symbol is confined to it and for a varying amplitude there is no symbol; a central field is assumed throughout, since the word with a central exponential describes one coefficient, a general field being four independent copies with four unrelated phases; and the denial is restated as a limit — every transform acts on a $\mathbb{B}$-valued function and returns one, the word is a bijection so the substitution adds and removes nothing, and no step carries a field out of its sector.

## Five-Sentence Summary

1. The seed identity makes the transform's phase equal the action's phase, verified as a single occupied mode with every other coefficient below $5.0\times10^{-16}$.
2. The amplitude translates the transform's support and decides its width, verified to $2.6\times10^{-16}$ with occupied counts of $1$, $2$, $49$ and $128$.
3. So a symbol exists exactly when the amplitude is constant, since only then is there one coefficient per wave number.
4. The quantum potential $\Box_\Phi\varrho/\varrho$ is the residue of the missing symbol, a functional of the solution and not a coefficient.
5. The transport equation fails for a different reason, being quadratic in the amplitude, and a Legendre transform is not a Fourier transform.

## One-Sentence Version

The transform reads the polar word exactly — phase as action, amplitude as spread — and a symbol exists precisely when the amplitude is constant, the quantum potential being the residue when it is not.

## What This Simplification Omits

- The open questions, the summary, the notation table, the further reading, and the details of the Lagrangian density.

Kept: the claim; the symbol list; the phase identity with its proof and the kernel reading; the $1.000$ coefficient and the $5.0\times10^{-16}$ bound; the sign remark; what the finding does not say; the shift rule and the $2.6\times10^{-16}$, $0.239365$ check; all four occupied counts; the symbol-exists-exactly-when-constant argument; the two readings of the word and their meeting; the residue formula with both reasons it is not a coefficient; all four curvature values; the affine-amplitude gap and where the symbol condition is stated; the transport equation's quadratic failure and the contrast with the amplitude's; the variational-parent remark; the Legendre-versus-Fourier denial with its "looks alike" explanation; and the three limits.
