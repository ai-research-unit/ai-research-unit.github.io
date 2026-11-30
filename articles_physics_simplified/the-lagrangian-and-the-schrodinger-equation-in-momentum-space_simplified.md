# __The Lagrangian and the Schrödinger Equation in Momentum Space (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-schrodinger-equation-in-momentum-space.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For a field of one frequency, $\tilde\Xi=e^{-i\omega t'}\tilde X$, the parent's real action becomes the quadratic form $S_\omega[\tilde X]=\int\mathrm{d}t'\,\langle\tilde X,\sigma(\omega)\tilde X\rangle$ whose kernel is the symbol $\sigma(\omega)=hf_{\mathrm{frq}}e_t-\tilde H_\Psi$, and the article's sharpest result is a separation: the action stays real for every anti-Hermitian root of $-e_t$, but the spectrum is real only for the central one, so the variational principle says nothing about whether the frequency is real.

**Symbols:** $\tilde X$ the constant amplitude; $\omega$ the frequency; $f_{\mathrm{frq}}=\omega/2\pi$; $h$ Planck's constant; $\sigma(\omega)$ the symbol; $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ the Hermitian Hamiltonian coefficient; $\tilde Z$ a root, $\tilde Z^{2}=-e_t$; $\langle X,Y\rangle=\mathrm{Sc}(X^{*}Y)$ the Hermitian pairing; $Q_N$ the charge; $E$ the energy; $c_j$ the mode coefficients; $\vec\nu_\Phi$ the wave numbers.

## The Load-Bearing Ideas

### 1. One substitution turns the action into a quadratic form whose kernel is the symbol

Put $\tilde\Xi=e^{-i\omega t'}\tilde X$ with $\tilde X$ constant: then $\partial\tilde\Xi=-i\omega\tilde\Xi$, the antisymmetrised kinetic density is $hf_{\mathrm{frq}}\mathrm{Sc}(\tilde X^{*}\tilde X)$, and the action becomes $S_\omega[\tilde X]=\int\mathrm{d}t'\,\mathrm{Sc}[\tilde X^{*}(hf_{\mathrm{frq}}e_t-\tilde H_\Psi)\tilde X]=\int\mathrm{d}t'\,\langle\tilde X,\sigma(\omega)\tilde X\rangle$. The quadratic form's kernel is the companion article's symbol, element for element, verified over one hundred draws of $(\tilde X,h_t,\vec h_\Psi,\omega)$ with difference zero to machine precision. The form is the action's density, not its value: the frequency is a parameter of the functional; stationarity returns $\sigma(\omega)\tilde X=0$, and on shell the form vanishes because a solution is a kernel vector. The substitution does not discretise and does not assume a single frequency for a general field, which is a sum of such terms.

### 2. Reality of the action is weaker than reality of the spectrum

With the root written in, the kinetic density is $K=\frac{hc}{4\pi}(\tilde\Xi^{*}\tilde Z\partial\tilde\Xi-(\partial\tilde\Xi^{*})\tilde Z\tilde\Xi)$, whose conjugate equals it exactly when $\tilde Z^{*}=-\tilde Z$: the action is real exactly when the root is anti-Hermitian, and every root of $-e_t$ is — verified for all four roots on a grid of sixty-four points to $8.7\times10^{-16}$ on the imaginary part. Reality uses only the root's type: not its centrality, not any commutation with the Hamiltonian. The spectrum is another matter — the frequencies are the zeros of $\det(hf_{\mathrm{frq}}(-i\tilde Z)-\tilde H_\Psi)$, which for $\tilde Z=\vec e_z$ is $(h_t^{2}-(hf_{\mathrm{frq}}+h_z)^{2}-h_\perp^{2})^{2}$ with $h_\perp^{2}=h_x^{2}+h_y^{2}$, verified to $1.4\times10^{-14}$, giving $hf_{\mathrm{frq}}=-h_z\pm\sqrt{h_t^{2}-h_\perp^{2}}$, real exactly on the cone $h_t^{2}\ge h_x^{2}+h_y^{2}$. One hundred draws with coefficients uniform in $[-1,1]$ measure the gap:

| Root | Real action | Real spectrum |
| --- | --- | --- |
| $i$ | $100/100$ | $100/100$ |
| $\vec e_z$ | $100/100$ | $32/100$ |
| $\vec e_x$ | $100/100$ | $30/100$ |
| $(\vec e_x+\vec e_z)/\sqrt2$ | $100/100$ | $37/100$ |

The parent's uniformity requirement is a commutant condition, $\tilde H_\Psi\tilde Z^{-1}=\tilde Z^{-1}\tilde H_\Psi$, satisfied for every Hamiltonian only by the central root; the two requirements are genuinely different, and reality of the spectrum does not imply a real action for a non-Hermitian coefficient.

### 3. The boundary term, the Legendre transform, and the constraint

Varying $\tilde\Xi^{*}$ and integrating by parts gives $\delta S=\int\mathrm{d}t'\mathrm{Sc}[\delta\tilde\Xi^{*}(\frac{h}{2\pi}c\tilde Z\partial\tilde\Xi-\tilde H_\Psi\tilde\Xi)]-\frac{hc}{4\pi}[\mathrm{Sc}(\delta\tilde\Xi^{*}\tilde Z\tilde\Xi)]_{\mathrm{bdy}}$, and the boundary term vanishes when the variation vanishes at both ends — a condition on the variation and not on the field's value, the same for every root. Because the action is real, $\delta S=2\operatorname{Re}\int\mathrm{d}t'\mathrm{Sc}[\delta\tilde\Xi^{*}E]$ with $E=\frac{h}{2\pi}c\tilde Z\partial\tilde\Xi-\tilde H_\Psi\tilde\Xi$, so two variations cost one; the bracket vanishes as an element by non-degeneracy of $\mathrm{Sc}(XY)$, and for $X=E^{*}$ the Hermitian pairing gives $\mathrm{Sc}(E^{*}E)=\sum_\imath\lvert E_\imath\rvert^{2}$, a sum of moduli. The Legendre transform is trivial and non-degenerate: $\partial\sigma/\partial\omega=\frac{h}{2\pi}$ for every $\tilde H_\Psi$, verified by a central difference at $\omega=0.7$ giving $1.000000000000$ at a step of $10^{-2}$, so the map from frequency to time derivative is invertible everywhere, there is no constraint surface and no multiplier. The constraint the action imposes is therefore the frequency itself: the variation at fixed frequency is algebraic, and the constraint is purely kinematic — no Gauss law, no boundary condition, no constraint on the amplitude at a root.

### 4. The charge per mode, and Parseval as its transform

At one mode the Noether charge's summand is $\mathcal Q(\vec\nu_\Phi)=\frac{h}{2\pi}\mathrm{Sc}[X^{*}(\vec\nu_\Phi)X(\vec\nu_\Phi)]$ up to the parent's normalisation, the step from position space being Parseval's identity and nothing else. Writing $\tilde\Xi=\sum_jc_je^{-i\omega_jt'}\tilde X_j$ with orthonormal $\tilde X_j$ of unit Hermitian norm gives $Q_N=\sum_j\lvert c_j\rvert^{2}$; on a grid of $4096$ points a superposition of three integer modes gave $\sum_j\lvert c_j\rvert^{2}=1.562500000000$, equal to the grid norm to the last printed digit. The energy is $E=\sum_jhf_{\mathrm{frq},j}\lvert c_j\rvert^{2}$, the same grid giving $4.867427$ against $4.867500$ from the coefficients, the difference $7.3\times10^{-5}$ being the finite-difference gradient's error and not structural. $Q_N$ counts and $E$ weighs; the weights are the symbol's eigenvalues, which is the sense in which the symbol is the action's Legendre transform. Not claimed: the coefficients are not probabilities and are not normalised — the charge is a real number and the algebra supplies no probability rule.

### 5. What the principle adds and what it relabels

It adds one identity and one separation: the symbol is the fixed-frequency action's kernel, so the two companion articles describe one object; and the reality of the action is weaker than the reality of the spectrum. All four roots are variational and only one gives a real spectrum for every Hamiltonian — the sharpest statement of the article, and one the element-form and polar companions cannot make, because they do not vary the root. It adds no new prediction, no new solution and no closure of the operator setting; the variational principle is the parent's and the transform is the companion's, and the article joins them.

## Five-Sentence Summary

1. A single-frequency field reduces the action to a quadratic form whose kernel is the symbol $hf_{\mathrm{frq}}e_t-\tilde H_\Psi$.
2. The action is real for every anti-Hermitian root, but the spectrum is real only for the central root.
3. The boundary term vanishes with the variation, the on-shell action is zero, and the Legendre transform has slope $\frac{h}{2\pi}$ with no constraint.
4. The charge per mode is $\frac{h}{2\pi}\mathrm{Sc}(X^{*}X)$, so Parseval gives $Q_N=\sum_j\lvert c_j\rvert^{2}$ and $E=\sum_jhf_{\mathrm{frq},j}\lvert c_j\rvert^{2}$.
5. Variationality follows from the root's type alone and therefore cannot decide whether the frequency is real.

## One-Sentence Version

In momentum space the action is the symbol's quadratic form, and its reality constrains only the root's Hermiticity, not the reality of the spectrum.

## What This Simplification Omits

- The conventions section; the constant-coefficient licence; the zero-pole-resolvent discussion; the free-case degeneracy; the operator-setting limits; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the quadratic form with its verification; the reality-versus-spectrum separation with the four-root table and both determinant checks; the boundary term and Legendre slope; the mode charge with the grid numbers; and the added/relabelled ledger.
