# __The Fourier Transform and the Schrödinger Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-schrodinger-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. With $h=1$ the energy is a frequency, $\hbar=1/(2\pi)$, and the constant-setting operator is $2\pi E$.

**Claim.** The transform of the constant-setting equation replaces the operator $i\partial_{t'}-2\pi E$ by the number $2\pi(f_{\mathrm{frq}}-E)$, with $f_{\mathrm{frq}}=\omega/(2\pi)$. The symbol is a number and not an array, its zero set is one point at $\omega=2\pi E$, the zero is real because the operator is real, and the frequency symmetry is a reflection about $E$ rather than about zero.

**Symbols:** $\Xi$ the field, one complex number at each point; $E$ the energy, a real constant in the constant setting; $\omega$ the angular frequency; $f_{\mathrm{frq}}=\omega/(2\pi)$ the frequency, $f_{\mathrm{frq}}=\omega\hbar$ at $\hbar=1/(2\pi)$; $\sigma(\omega)=2\pi(f_{\mathrm{frq}}-E)$ the symbol; $R=\sigma^{-1}$ the frequency-space propagator; $\vec w$ a real vector part, used only in the excluded element-valued case.

## The Load-Bearing Ideas

### 1. The symbol is a number, and one condition exhausts it

With $\partial_{t'}\mapsto-i\omega$, the transform of $i\partial_{t'}\Xi=2\pi E\Xi$ is

$$
2\pi\big(f_{\mathrm{frq}}-E\big)\Xi_{\mathrm{fop}}(\omega)=0,\qquad \Xi_{\mathrm{fop}}(\omega)=\int\mathrm{d}t'\,e^{i\omega t'}\Xi(t'),
$$

so the bracket is the symbol and it is a complex number. The count is one condition on one unknown, and no condition is left over to be a shell. **There is no determinant here, and the reason is that a number has no eigenvalues to spread into one.**

### 2. The zero is real for free

The symbol is real when $E$ is real, so its zero is real. This is not a theorem about a cone but a property of a real number: the operator is real, the coefficient is real, the zero is real. **For a complex $E$ the zero leaves the real axis at $\omega=2\pi E$ with $\mathrm{Im}\,E\neq0$, and that is decay or growth.**

### 3. The zero set is one point, not a shell

A first-order equation carries no spatial derivative in the constant setting, so the symbol depends on $\omega$ alone and its zero set is a subset of the real line. The Klein–Gordon symbol is $\nu_t'^{2}-\nu_\Phi^{2}-\nu_m^{2}$ with $2\pi\nu_t'=\omega$, and its zero set is a two-sheeted hyperboloid. **The first-order equation's dispersion relation defines the frequency; it constrains nothing.** That is why it has one point where the second-order equation has a surface.

### 4. The symmetry is a reflection about the energy

$\sigma(2E-f_{\mathrm{frq}})=-\sigma(f_{\mathrm{frq}})$, so the zero set is invariant under $\omega\mapsto4\pi E-\omega$ and the symbol is odd about $E$ and not about zero. With $E=0.4$ the zero is at $f_{\mathrm{frq}}=0.4$; at $f_{\mathrm{frq}}=0.6$ the symbol is $0.4\pi$ and at $f_{\mathrm{frq}}=0.2$ it is $-0.4\pi$. **The modulus is even about $E$ and the sign flips.**

| Equation | Order in time | Symbol's $\omega$-dependence | Symmetry of the zero set | Partner of a mode at $\omega$ |
| --- | --- | --- | --- | --- |
| Schrödinger | first | affine | $\omega\mapsto4\pi E-\omega$ | $4\pi E-\omega$ |
| Klein–Gordon | second | quadratic | $\omega\mapsto-\omega$ | $-\omega$ |
| Dirac | second | quadratic through the norm | $\omega\mapsto-\omega$ | $-\omega$ |

**What the table explains.** The Schrödinger equation has no pair creation, and the reason is one line: the mirror of a solution is a solution of the same equation, but the mirror is $\omega\mapsto4\pi E-\omega$ and not $\omega\mapsto-\omega$. **There is no charge-conjugation symmetry because there is no second time derivative to supply one.** When $E=0$ the symmetry does become $\omega\mapsto-\omega$, the closest the first-order case comes to the second-order one.

### 5. The propagator, and what the element-valued writing had

The propagator is $R=\sigma^{-1}=1/\bigl(2\pi(f_{\mathrm{frq}}-E)\bigr)$: one simple pole at $f_{\mathrm{frq}}=E$ with residue $1/(2\pi)$, and the pole's real part is the energy.

**What the element-valued writing had, and why none of it survives.** There the symbol was a $4\times4$ array acting by left multiplication, its determinant a perfect square, its spectrum two eigenvalues with double degeneracy, its zero set two points even about a mean, and for a non-central root a cone $E^{2}\ge w_x^{2}+w_y^{2}$ of real zeros. **Every one of those numbers was the carrier's dimension**: a four-dimensional carrier has a determinant, a squared one has two eigenvalues, and an indefinite mass term has a cone. The scalar equation has a one-dimensional carrier, so it has one number, one zero and no cone. **The passage from a selection problem to a definition is the whole of what the migration did.**

## Five-Sentence Summary

1. The transform turns the operator $i\partial_{t'}-2\pi E$ into the number $2\pi(f_{\mathrm{frq}}-E)$, and the number is the symbol.
2. One condition on one unknown, so there is no determinant and nothing to be a shell.
3. The zero is real because the operator is real, and it is a single point at $\omega=2\pi E$.
4. The symmetry is a reflection about $E$ rather than about zero, which is the absence of the antiparticle read on the symbol.
5. The old determinant, its two eigenvalues and its cone were the dimension of a carrier this equation does not have.

## One-Sentence Version

The transform of the scalar Schrödinger equation replaces one differential operator by one number, whose single real zero at $\omega=2\pi E$ and affine symmetry about $E$ are the whole of the spectrum and the whole of the absence of pair creation.

## What This Simplification Omits

- The element-valued pencil $\sigma_{Z_{\mathrm{nc}}}=f_{\mathrm{frq}}(-iZ_{\mathrm{nc}})-H_{\mathrm{nc}}$ and its cone count; the finite-difference residual check; the rank table; the limits and open questions; the notation table and further reading.

Kept: the claim; the symbol list; the transform and the count; the reality of the zero; the point-versus-shell contrast; the reflection table with the numbers; the propagator and residue; and the ledger of what the retired carrier supplied.
