# __The Scalar Field Path Integral in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-scalar-field-path-integral-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The functional integral of the scalar sector is the operator formalism's generating functional written in a third language: the integration variable is a central-valued c-number field $\tilde\Xi=\xi_{\mathrm{scl}}e_t$, the source is central, the phase is $\theta_{\mathrm{act}}=\frac{2\pi\operatorname{Re}S}{h}$ with the $i$ of $\exp(i\theta_{\mathrm{act}})$ the central scalar imaginary, and the free Gaussian gives $Z[\tilde J_\Phi]=Z[0]\exp(-\int\mathrm d^{4}r\,\mathrm d^{4}y\,J^{*}(x)\mathcal G_F(x-y)J(y))$ — whose functional derivatives are the time-ordered correlators of the companion quantization, the commutator being no extra input but the statement $\delta\xi_{\mathrm{scl}}(x)/\delta\xi_{\mathrm{scl}}(y)=\delta(x-y)$.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with centre $\mathbb B_C$; $\tilde\Xi=\xi_{\mathrm{scl}}e_t$ the central field configuration with $\xi_{\mathrm{scl}}$ its complex coefficient; $\tilde R_\Phi=ir_t^{\prime}e_t+\vec r$ the position element, $r_t^{\prime}$ the time coordinate, $\tau$ the Euclidean time ($r_t^{\prime}=-i\tau$); $S$ the action, $\theta_{\mathrm{act}}=\frac{2\pi\operatorname{Re}S}{h}$ the action angle, $h$ the action quantum, $c$ the speed of light; $\tilde J_\Phi=Je_t$ the central source with $J$ its coefficient; $Z[\tilde J_\Phi]$ the generating functional, $Z_E$ its Euclidean form, $S_E$ the Euclidean action; $\mathcal G_F$ the Feynman propagator, the Green's function of $(\Box_\Phi-\mu^{2})$; $\mu$ the mass parameter, $\Box_\Phi$ the d'Alembertian, $\Delta_\Phi$ the spatial Laplacian; $A$ the quadratic form, $D_n$ a tridiagonal determinant with $D_n=aD_{n-1}-b^{2}D_{n-2}$; $\xi$ the background field, $g$ its coupling, $\lvert0_{\mathrm{in}}\rangle$, $\lvert0_{\mathrm{out}}\rangle$ the in and out vacua; $\xi_{\mathrm{fop}}$, $\pi_{\mathrm{fop}}$ the field and momentum operators; $N$ the lattice site count; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The integration variable is a central c-number field

The configurations are functions into the centre $\mathbb B_C$, so the action, the source and the measure are central, and the paths integrated over are classical configurations rather than operators — legitimate for a bosonic field precisely because the field commutes with the algebra. With a central source the generating functional is $Z[\tilde J_\Phi]=\int\mathcal D\tilde\Xi\exp(iS[\tilde\Xi]+i\int\mathrm d^{4}r[\operatorname{Sc}(\tilde J_\Phi^{*}\tilde\Xi)+\operatorname{Sc}(\tilde\Xi^{*}\tilde J_\Phi)])$, and the time-ordered correlators are its functional derivatives, $\langle0\lvert T\xi_{\mathrm{fop}}(x_1)\cdots\xi_{\mathrm{fop}}^{\dagger}(y_m)\rvert0\rangle=\frac{1}{Z[0]}(\frac{1}{i})^{n+m}\frac{\delta^{n+m}Z}{\delta J^{*}\cdots\delta J}\vert_{\tilde J_\Phi=0}$.

### 2. The free Gaussian and its inverse

The free action is quadratic, so the integral is the formal limit of the finite-dimensional Gaussian identity $Z_N(J)=\int\prod_i\mathrm d\xi_{\mathrm{scl},i}\exp(-\frac12\xi_{\mathrm{scl}}^{T}A\xi_{\mathrm{scl}}+J^{T}\xi_{\mathrm{scl}})=(2\pi)^{N/2}(\det A)^{-1/2}\exp(\frac12J^{T}A^{-1}J)$, with the two-point function the inverse of the quadratic form. For the complex configuration space the source is bilinear, $Z_N\propto(\det A)^{-1}\exp(J^{*}A^{-1}J)$, with the factor of two being exactly the counting of the central field's single complex component. In the continuum, $Z[\tilde J_\Phi]=Z[0]\exp(-\int\mathrm d^{4}r\,\mathrm d^{4}y\,J^{*}(x)\mathcal G_F(x-y)J(y))$, and $\langle0\lvert T\xi_{\mathrm{fop}}(x)\xi_{\mathrm{fop}}^{\dagger}(y)\rvert0\rangle=\mathcal G_F(x-y)$; the inverse-of-the-quadratic-form statement is verified on the lattice, where $AA^{-1}$ differed from the identity by $5.6\times10^{-16}$.

### 3. The equivalence with the operator formalism

On functionals of the configuration the momentum is represented by $\pi_{\mathrm{fop}}=-\frac{ih}{2\pi}\frac{\delta}{\delta\xi_{\mathrm{scl}}}$, so $[\xi_{\mathrm{fop}}(\vec r),\pi_{\mathrm{fop}}(\vec y)]=-i\frac{h}{2\pi}[\xi_{\mathrm{scl}}(\vec r),\frac{\delta}{\delta\xi_{\mathrm{scl}}(\vec y)}]=i\frac{h}{2\pi}\delta^{(3)}(\vec r-\vec y)$, the equal-time commutator the companion quantization imposes. The commutator is therefore not extra input: it is the statement $\delta\xi_{\mathrm{scl}}(x)/\delta\xi_{\mathrm{scl}}(y)=\delta(x-y)$, and the Gaussian integration then produces the Wightman and Feynman functions of the companion field article. The ordering is fixed by the convention that the momentum sits innermost, which is what makes the functional integral compute the time-ordered functions.

### 4. The Euclidean form and the lattice determinant

Continuing to imaginary time, $r_t^{\prime}=-i\tau$, so the material coordinate's time component becomes the real coefficient $ir_t^{\prime}\mapsto\tau$, turns the exponent into a sum of positive weights: $S_E[\tilde\Xi]=\int\mathrm d^{4}r_E[(\partial_\tau\xi_{\mathrm{scl}}^{*})(\partial_\tau\xi_{\mathrm{scl}})+\sum_\imath(\partial_{x_\imath}\xi_{\mathrm{scl}}^{*})(\partial_{x_\imath}\xi_{\mathrm{scl}})+\mu^{2}\xi_{\mathrm{scl}}^{*}\xi_{\mathrm{scl}}]$, and $Z_E=\int\mathcal D\tilde\Xi\exp(-S_E\frac{2\pi}{h})$. On a lattice the quadratic form of one degree of freedom is tridiagonal, with determinant obeying $D_n=aD_{n-1}-b^{2}D_{n-2}$, $D_0=1$, $D_1=a$, by expansion along the first row. The inverse $A^{-1}$ is the lattice propagator, and in the continuum limit the matrix becomes $(-\Box_\Phi+\mu^{2})^{-1}$; the per-volume limit of $\ln Z_E$ is the free-energy density of the Euclidean scalar.

### 5. The vacuum persistence amplitude

In an external background the functional integral gives $Z[\tilde Q_5]=\int\mathcal D\tilde\Xi\exp(iS[\tilde\Xi]-ig\int\mathrm d^{4}r\operatorname{Sc}(\tilde\Xi^{*}\tilde\Xi)\xi)$ and the vacuum persistence amplitude $\lvert\langle0_{\mathrm{out}}\lvert0_{\mathrm{in}}\rangle\rvert^{2}=\frac{\lvert Z[\tilde Q_5]\rvert^{2}}{\lvert Z[0]\rvert^{2}}$. For a homogeneous background with slow or sudden time dependence, the Gaussian in a time-dependent frequency gives the same two-mode squeezed state and the same coefficients as the operator treatment. The free determinant $[\det(\Box_\Phi-\mu^{2})]^{-1}$ is a central scalar, the inverse power being the Gaussian's — so the determinant is a number, not an element, and the algebra adds no ambiguity to it. Not claimed: the article does not construct the continuum measure and does not differ from the standard scalar field's predictions. Left open: the regularization and phase of the determinant, and the interacting theory's loop expansion, which the article states in outline only.

## Five-Sentence Summary

1. The integral is taken over central-valued c-number configurations with a central source and the central scalar imaginary in the phase.
2. Its free Gaussian is the standard one with the factor of two of a single complex component, giving $Z[\tilde J_\Phi]=Z[0]\exp(-\int J^{*}\mathcal G_FJ)$ and $AA^{-1}$ differing from the identity by $5.6\times10^{-16}$.
3. Its functional derivatives are the time-ordered correlators, and the canonical commutator is the functional derivative identity rather than extra input.
4. Continuing to imaginary time turns the exponent into positive weights, and the lattice's tridiagonal determinant reduces to $(-\Box_\Phi+\mu^{2})^{-1}$ in the continuum.
5. The vacuum persistence amplitude is $\lvert Z[\tilde Q_5]\rvert^{2}/\lvert Z[0]\rvert^{2}$, and the determinant is a central scalar because it is a number.

## One-Sentence Version

The biquaternion scalar path integral is the standard charged scalar's functional integral written over central-valued c-number configurations, and every structural gain is that centrality: the phase's imaginary is central, the determinant is a scalar, and the canonical commutator is the delta function of the functional derivative.

## What This Simplification Omits

- The conventions restatement; the phase-space form and the semiclassical kernel; the loop-expansion section; the biquaternion reading in full; the list of what is standard and what is open; the notation table and the further-reading list.

Kept: the claim; the symbol list; the central configuration and the generating functional; the Gaussian with the $5.6\times10^{-16}$ lattice check; the equivalence and the commutator; the Euclidean form and the tridiagonal determinant; and the vacuum persistence amplitude with the not-claimed list.
