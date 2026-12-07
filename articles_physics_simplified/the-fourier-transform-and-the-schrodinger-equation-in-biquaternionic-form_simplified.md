# __The Fourier Transform and the Schrödinger Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-schrodinger-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The Fourier transform of the constant-setting equation replaces the operator $i\frac{1}{2\pi}\partial_{t'}-\tilde H_\Psi$ by the element $f_{\mathrm{frq}}e_t-\tilde H_\Psi$, which is an element of the algebra and not a number — so its determinant is a perfect square with only two invariants, its zero set is real exactly when $\tilde H_\Psi$ is Hermitian, and a first-order equation has two isolated zeros where a second-order one has a shell.

**Symbols:** $\tilde\Xi$ the field; $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ the constant Hermitian Hamiltonian; $h_t$ its mean; $\lvert\vec h_\Psi\rvert$ its gap; $\omega$ the frequency; $f_{\mathrm{frq}}$ the frequency with $f_{\mathrm{frq}}$ the energy; $\tilde{Ξ}_{\mathrm{fop}}(\omega)=\int\mathrm{d}t'\,e^{i\omega t'}\tilde\Xi(t')$; $\sigma(\omega)=f_{\mathrm{frq}}e_t-\tilde H_\Psi$ the symbol; $\tilde Z$ a root of $-e_t$; $\nu_m$ the mass frequency; $h_\perp^{2}=h_x^{2}+h_y^{2}$.

## The Load-Bearing Ideas

### 1. The symbol is an element, and the determinant is a perfect square

With $\partial_{t'}\mapsto-i\omega$, the transform of $i\frac{1}{2\pi}\partial_{t'}\tilde\Xi=\tilde H_\Psi\tilde\Xi$ is $(f_{\mathrm{frq}}e_t-\tilde H_\Psi)\tilde{Ξ}_{\mathrm{fop}}(\omega)=0$, and the bracket is the symbol. In the scalar theory the symbol multiplies and commutes, so one scalar function of $\omega$ serves all coefficients; here it acts by left multiplication on a four-dimensional complex space, so the four coefficients are coupled and the determinant is a perfect square. The reason is that the array is a tensor product on a four-dimensional carrier, and it would be a different power on a carrier of another dimension. Diagonalising the array is not an operation of the algebra: the change of basis mixes $e_t$ with $\vec e_\imath$ and is not multiplication by an element. Two invariants carry the whole spectrum, because a change of basis preserves trace and determinant: the trace fixes the mean $(f_{\mathrm{frq}}-h_t)$ and the determinant fixes the gap $\lvert\vec h_\Psi\rvert$. The position-space reading matches: the phase runs at the mean and the rotor at the gap.

### 2. Centrality is what makes the zero set real

$L_{\tilde H}$ is self-adjoint for the pairing $\mathrm{Sc}(\cdot^{*}\cdot)$ exactly when $\tilde H^{*}=\tilde H$, since $\langle L_{\tilde H}X,Y\rangle=\mathrm{Sc}((\tilde HX)^{*}Y)=\mathrm{Sc}(X^{*}\tilde H^{*}Y)=\langle X,L_{\tilde H}Y\rangle$ and the middle step uses the hypothesis and nothing else; a self-adjoint array has real eigenvalues. So for every Hermitian Hamiltonian the two numbers are real and the zero set is two points of the real axis — the reality of the spectrum is the centrality of the unit, stated as an operator property. Verified over one hundred draws, with $h_t$ and $\vec h_\Psi$ real and the array built from the coefficient basis: every eigenvalue real to $3.1\times10^{-16}$, every sorted list matching $\{h_t-\lvert\vec h_\Psi\rvert,h_t+\lvert\vec h_\Psi\rvert\}$. Centrality does not make the symbol scalar: the vector part survives as the gap, so a Hermitian Hamiltonian with $\vec h_\Psi\ne0$ has two distinct frequencies.

### 3. A non-central root gives a Hermitian pencil with complex zeros

Replacing $i$ by $\tilde Z$ with $\tilde Z^{2}=-e_t$ sends the symbol to $\sigma_{\tilde Z}(\omega)=f_{\mathrm{frq}}(-i\tilde Z)-\tilde H_\Psi$; $-i\tilde Z$ is Hermitian and every root of $-e_t$ is anti-Hermitian, so the symbol is a Hermitian pencil of two Hermitian arrays. But a Hermitian pencil with an indefinite mass term has complex zeros: self-adjointness of each term does not make the zeros real, definiteness does. For $\tilde Z=\vec e_z$, $\det\sigma_{\vec e_z}(\omega)=(h_t^{2}-(f_{\mathrm{frq}}+h_z)^{2}-h_\perp^{2})^{2}$ with $h_\perp^{2}=h_x^{2}+h_y^{2}$, verified over one hundred draws to $1.4\times10^{-14}$; the zeros are $f_{\mathrm{frq}}=-h_z\pm\sqrt{h_t^{2}-h_\perp^{2}}$, real exactly on the cone $h_t^{2}\ge h_x^{2}+h_y^{2}$. Over one hundred draws all four roots were real in $32$ draws for $\vec e_z$, $30$ for $\vec e_x$ and $37$ for $(\vec e_x+\vec e_z)/\sqrt2$, and for $\vec e_z$ the cone condition held in exactly the same $32$. So reality is a cone and not a theorem: for the central unit the cone is everything, for a quaternion root it is a proper subset depending on the root's axis.

### 4. The zero set is two points, not a shell, and it is even about the mean

A first-order equation has no dispersion surface: the symbol depends on $\omega$ alone, because the constant setting carries no spatial derivative, so its zero set is a subset of the real line. The Klein–Gordon symbol is $\nu_t'^{2}-\nu_\Phi^{2}-\nu_m^{2}$ with $2\pi\nu_t'=\omega/c$ and its zero set is a two-sheeted hyperboloid; the first-order equation's dispersion relation defines the frequency rather than constraining the field. The count agrees: the symbol is one element times one number, four complex conditions on four complex unknowns, so a fifth condition would have nothing to be.

| Equation | Order in time | Symbol's $\omega$-dependence | Symmetry of the zero set | Partner of a mode at $\omega$ |
| --- | --- | --- | --- | --- |
| Schrödinger | first | affine | $\omega\mapsto4\pi h_t-\omega$ | $4\pi h_t-\omega$ |
| Klein–Gordon | second | quadratic | $\omega\mapsto-\omega$ | $-\omega$ |
| Dirac | second | quadratic through the norm | $\omega\mapsto-\omega$ | $-\omega$ |

The determinant is a quadratic in $(f_{\mathrm{frq}}-h_t)^{2}$, so it is even about $\omega=2\pi h_t$ and not about zero, and the symmetry is exact for every Hermitian $\tilde H_\Psi$. With $h_t=0.4$, $\lvert\vec h_\Psi\rvert=0.616441$ and the frequency in units of $\nu_mc$, the zeros are at $\omega=-1.3599$ and $\omega=6.3865$; at $\omega=1.2$ the determinant is $0.1131$ and at $\omega=-1.2$ it is $0.0009$. The table is not a statement that negative-frequency solutions of the second-order equations are particles; it is about zero sets. It explains why the Schrödinger equation has no pair creation: the mirror of a solution is not a solution of the same equation unless $\omega$ maps to itself; when $h_t=0$ the symmetry does become $\omega\mapsto-\omega$, the closest the first-order case comes to the second-order one.

### 5. The count of poles, and what the transform does not do

The determinant's zero is double because each eigenvalue is doubly degenerate, but the resolvent $\sigma^{-1}$ has simple poles: for scalar $\vec h_\Psi=0$ there is one distinct zero with multiplicity $4$ and rank $0$ at the zero, the null space being the whole carrier; for general Hermitian $\tilde H_\Psi$ there are two distinct zeros with multiplicity $2$ each and rank $2$ at a zero; the off-shell rank is $4$, which is the statement that the free propagator exists. The transform does not leave the algebra or the sector: every transform acts on a $\mathbb{B}$-valued function and returns one. The symbol is not the spectrum of the operator setting: with $\tilde H_\Psi=He_t$ and $H=-\frac{1}{4\pi^{2}}\Delta_\Phi/(2m)+V$ the frequency-space object is a convolution, and a symbol exists only for constant coefficients. The article does not re-derive the solution: the flow, its $*$-unitarity and its two rates are the parent's, and what is added is the shape of the zero set and the rank of the symbol.

## Five-Sentence Summary

1. The transform turns the operator into the element $f_{\mathrm{frq}}e_t-\tilde H_\Psi$, whose determinant is a perfect square fixed by mean and gap.
2. Hermiticity of the Hamiltonian makes the symbol self-adjoint, and hence makes the zeros real.
3. A non-central root yields a Hermitian pencil whose zeros are real only on a cone.
4. The zero set is two points on the real line, even about $h_t$ rather than about zero.
5. The resolvent has one double pole for a scalar Hamiltonian and two simple poles otherwise, with rank $4$ off shell.

## One-Sentence Version

The biquaternionic Fourier symbol is an element whose four-dimensional determinant is a perfect square vanishing at two real points exactly when the Hamiltonian is Hermitian.

## What This Simplification Omits

- The conventions list; the discussion of the parent's theorem restated in frequency space; the open questions; the limits section's detail on non-Hermitian coefficients; the notation table and further reading.

Kept: the claim; the symbol list; the element-versus-number reading; the self-adjointness proof with its $3.1\times10^{-16}$ verification; the non-central cone with the $1.4\times10^{-14}$ check and the $32$/$30$/$37$ counts; the symmetry table with the numerical example; and the pole counts.
