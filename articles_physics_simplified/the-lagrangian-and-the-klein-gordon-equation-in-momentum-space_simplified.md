# __The Lagrangian and the Klein–Gordon Equation in Momentum Space (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-klein-gordon-equation-in-momentum-space.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Under the Fourier transform the Klein–Gordon equation becomes the eigenvalue problem $(\omega^2/c^2-4\pi^2\nu_\Phi^2)\tilde\Xi_0=\tilde M\tilde\Xi_0$ for left multiplication by the constant potential, the shape of the spectrum is fixed by one algebraic identity, and the article's governing thesis is that the free symbol is a central scalar commuting with everything, so the free scalar theory carries no sector content at all and every sector statement at Klein–Gordon level belongs to the potential.

**Symbols:** $\tilde\Xi=\tilde\Xi_0\exp(-i\theta_{\mathrm{pwp}})$ a positive-frequency plane wave with $\theta_{\mathrm{pwp}}=\omega r_t^{\prime}-2\pi\vec\nu_\Phi\cdot\vec r$; $\tilde\Upsilon_\Phi=i\nu_t^{\prime}e_t+\vec\nu_\Phi$ with $2\pi\nu_t^{\prime}=\omega/c$; $\tilde M$ the constant potential, $a e_t+i\vec v\cdot\vec e$ when Hermitian and $ia e_t+\vec v\cdot\vec e$ when anti-Hermitian, with $a$ and $\vec v$ real; $L(\tilde M)$ left multiplication; $\eta$ an eigenvalue; $\nu_m=mc/h$; $X$ the amplitude; $\mathcal{S}$ the symbol; $\mathcal{Q}$ the charge per mode.

## The Load-Bearing Ideas

### 1. The momentum-space equation, and the parent's bookkeeping defect repaired

Substituting the plane wave into $(\Box_\Phi-\tilde M)\tilde\Xi=0$ gives in one line $(\omega^2/c^2-4\pi^2\nu_\Phi^2)\tilde\Xi_0=\tilde M\tilde\Xi_0$; the right side is left multiplication, and that is the whole content — the transform does the same left multiplication at each wave number, because the coefficient is constant.

The parent printed $(\omega^2-c^24\pi^2\nu_\Phi^2)\tilde\Xi_0=\tilde M\tilde\Xi_0$, which is dimensionally wrong: with $\tilde M=4\pi^2\nu_m^2e_t$ the right side has dimension $\mathrm{L}^{-2}$ while the left has $\mathrm{T}^{-2}$, differing by $c^2$. The repair is measured: on $c=2$, $2\pi\nu_m=1.4$, $2\pi\vec\nu_\Phi=(0.9,-0.5,0.3)$ and $\tilde M=4\pi^2\nu_m^2e_t+i(0.3,-0.2,0.5)\cdot\vec e$, the two eigenvalues are $2.576441$ and $1.343559$; the corrected left side returns them to all printed digits, while the parent's $\omega^2-c^2\nu_\Phi^2$ returns $10.305766$ and $5.374234$ — the same numbers times $c^2=4$ — so the residual of the corrected form is $0.0$ and the discrepancy of the uncorrected form is exactly the factor.

What the transform buys is a diagonal basis for the coupling: a non-central $\tilde M$ couples the four coefficients through one $4\times4$ matrix acting on one four-component amplitude, whose eigenvectors are the channels — the transform does not remove the coupling, it exhibits the basis in which the coupling is diagonal. And the count doubles: each eigenvalue $\eta$ gives $\omega^2=c^2(4\pi^2\nu_\Phi^2+\eta)$, hence two frequencies $\pm c\sqrt{\nu_\Phi^2+\eta}$, one per sign of $\omega$; the eigenvalue problem fixes the dispersion but not the sign, and no choice of $\vec\nu_\Phi$ removes the negative root. The licence: everything here needs $\tilde M$ constant, because the symbol exists only there, and a position-dependent $\tilde M$ replaces the matrix by a convolution with no eigenvalue problem.

### 2. The spectrum of left multiplication

For a Hermitian $\tilde M=ae_t+i\vec v\cdot\vec e$, the spectrum is $\{a+|\vec v|,a+|\vec v|,a-|\vec v|,a-|\vec v|\}$. The proof is one identity: with $q=\vec v\cdot\vec e$ the pure vector part, $q^2=-|\vec v|^2e_t$, so $L(q)^2=-|\vec v|^2I$ and $L(q)$ has the eigenvalues $\pm i|\vec v|$, each twice — giving the display.

Measured: over three hundred random draws the sorted computed spectrum matched the sorted display to $3.1\times10^{-15}$, and the characteristic polynomial matched $(x-a)^2-|\vec v|^2$ squared, coefficient by coefficient, to $1.6\times10^{-13}$, so the doubling is not a numerical accident. Two eigenvalues and four frequencies: the parent's "four branches" counts the second kind and hides the first. The doubling is the central complex structure and the sectors sit inside each branch, because $i$ is central so $L(\tilde M)(i\tilde\Xi)=iL(\tilde M)\tilde\Xi$ — which is the momentum-space form of the parent's own verdict that the split of a Klein–Gordon field into sectors fails. The anti-Hermitian case has the same shape with $i$ in front: $\mathrm{eig}L(\tilde M)=i(a\pm|\vec v|)$, each twice, with the real part of every eigenvalue below $8.9\times10^{-16}$ and the sorted spectrum matching to $3.6\times10^{-15}$ — purely imaginary, exactly what disqualifies the case.

### 3. The selection rule, and what the excluded case looks like

The potential term of the action is $\mathrm{Sc}(\tilde\Xi^{*}\tilde M\tilde\Xi)$; since $\langle A,B\rangle=\mathrm{Sc}(A^{*}B)$ is a positive-definite Hermitian form, that number is real when $\tilde M$ is Hermitian and purely imaginary when $\tilde M$ is anti-Hermitian, and the kinetic term is already real for every field. Measured: over three hundred random pairs with a Hermitian potential the imaginary part was below $3.6\times10^{-15}$; over three hundred with an anti-Hermitian potential the real part was below $7.1\times10^{-15}$ — the two halves of the selection rule, structural and not numerical.

So the material sector $\mathbb{B}_\Phi$ is excluded by the reality of $S$. If one keeps the anti-Hermitian potential anyway, the equation still has plane-wave solutions, with $\omega^2/c^2=4\pi^2\nu_\Phi^2+i\eta$ for real $\eta$ — but the frequency is complex for every wave number, and a complex frequency is growth or decay in time with no propagation threshold, so the mode is not a wave. The comparison with the Dirac family is exact: there the symbol is first order and the object that must be Hermitian is the symbol itself, because a first-order equation is a flow and a flow wants a unitary generator.

### 4. The tachyon threshold

The lower branch $a-|\vec v|$ is the threshold: with $\eta=a-|\vec v|$ the dispersion is $\omega^2=c^2(4\pi^2\nu_\Phi^2+a-|\vec v|)$, so at small wave number a negative lower branch makes the frequency imaginary; the condition for a non-negative spectrum is $a\ge|\vec v|$. At $a=|\vec v|$ the lower branch vanishes and its dispersion is the cone $\omega^2=c^24\pi^2\nu_\Phi^2$, while the upper branch has $\eta=2|\vec v|$. The occurrence is common: over three hundred draws with $a$ and $\vec v$ standard normal in three dimensions, the lower branch was negative in $276$ — so a potential whose scalar part is not larger than the length of its vector part has a tachyon branch, the generic case for unconstrained coefficients. What the threshold is not: not a bound on a state's energy and not a statement about the sign of the charge.

### 5. Why the free case says nothing

With $\tilde M=4\pi^2\nu_m^2e_t$ the four eigenvalues coincide at $\nu_m^2$, the symbol commutes with every element of $\mathbb{B}$, and no sector statement can be made: the eigenvalue problem degenerates. This is the parent's conclusion in one line, and the article's thesis is this finding read backwards — because the free symbol is central and carries no sector content, every sector statement at Klein–Gordon level must come from the potential.

### 6. The Legendre transform

The mode action is quadratic in $\omega$, so its derivative is linear and the transform inverts; the inverse image of the energy is two frequencies, the two branches. The two branches meet where the discriminant vanishes, $\vec\nu^2+\nu_m^2=0$, which is the tachyon threshold — and in the transform's language it is the discriminant of the symbol's frequency dependence, so the threshold is a property of the form and not a statement about a particle's mass. The transform adds the slope: the derivative of the action with respect to $\omega$ is the density per mode, and the slope's sign is the branch's sign. One caution: the transform is taken at fixed wave number and fixed amplitude, before the equation is imposed; on shell the form vanishes and the transform of zero is zero, so the order matters.

### 7. The constraint is the mass shell, and the denial that survives

In this chart the field equation is an eigenvalue problem, and the constraint sits in its singular set: the eigenvalue $\tilde M$ contributes $\nu_m^2$ on the central part and nothing on the spatial ones, so the singular set is $\omega^2/c^2-4\pi^2\nu_\Phi^2=4\pi^2\nu_m^2$ on the branch — the mass shell. A constant connection translates the frequency and rotates the wave vector, leaving the separation at $2\nu_m$, which is why the dispersion relation here and the parent's agree. What is absent: no Gauss law, because the connection is fixed at a mode; no boundary condition, because a variation at one momentum cannot see one; no restriction on the amplitude at a singular momentum.

The denial that survives: the informational sector is not the Fourier dual of the material sector — every transform here acts on a $\mathbb{B}$-valued function and returns a $\mathbb{B}$-valued function, and no step carries a field out of its sector. A second denial: the eigenvalues of $L(\tilde M)$ are complex numbers, and their real or imaginary character is a statement about $\tilde M$'s sector and not about the field's.

### 8. The charge per mode, and the ledger

The charge at a mode is $\mathcal{Q}(\vec\nu_\Phi)=\frac{h}{2\pi}\mathrm{Sc}[X^{*}(\vec\nu_\Phi)X(\vec\nu_\Phi)]$ up to the normalisation the element article fixes, the total charge being this density integrated over the wave numbers — Parseval's identity and nothing else. The energy is the symbol at zero frequency, $E=\mathcal{S}(0,2\pi\vec\nu_\Phi)$, the Hamiltonian being the generator of the frequency, and on the shell the two agree with the dispersion. The mass term shifts neither the charge nor the reality of the bilinear: it enters the symbol and leaves the pairing alone, and it removes the zero-frequency mode from the spectrum. What the transform adds is one identity — the action at a fixed frequency is the quadratic form whose kernel is the symbol — which turns the variational principle into linear algebra; what it relabels is the principle itself, adding no physics and no new current; what it cannot reach is the boundary term, the varying coefficient and the operator ordering, the first two needing position space and the third being invisible at a constant symbol.

The variation is algebraic: $\delta Q=\mathrm{Sc}[\delta X^{*}\mathcal{S}(\omega,2\pi\vec\nu_\Phi)X]$ with no integration by parts, no surface term and no boundary condition, because no derivative is varied; stationarity for every $\delta X^{*}$ forces $\mathcal{S}X=0$, by the positivity argument that chooses $\delta X^{*}$ equal to the bracket so the scalar part becomes a sum of squared moduli — one line, exact. What is lost: a variation at a mode cannot see a boundary condition, a topological charge or a spatially varying coefficient, because a mode is defined only where the coefficients are constant.

## Five-Sentence Summary

1. The Fourier transform turns the Klein–Gordon equation into an eigenvalue problem for left multiplication by the constant potential, after repairing the parent's missing factor of $c^2$.
2. The spectrum of a Hermitian potential is $a\pm|\vec v|$, each eigenvalue doubled, giving four frequencies and not four eigenvalues.
3. Reality of the action forces a Hermitian potential, excluding the material sector, whose imaginary spectrum gives a complex dispersion that is not a wave.
4. The lower branch $a-|\vec v|$ sets the tachyon threshold $a\ge|\vec v|$, generic for unconstrained coefficients, and the free case has a central symbol with no sector content.
5. The constraint in this chart is the mass shell, the informational sector is not the material sector's Fourier dual, and the mode action reduces the variational principle to linear algebra.

## One-Sentence Version

In momentum space the Klein–Gordon equation is one eigenvalue problem for left multiplication by the constant potential, whose spectrum carries the selection rule, the tachyon threshold and the denial of any sector content in the free symbol.

## What This Simplification Omits

- The open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the eigenvalue equation; the full dimensional repair with the $c=2$ case and all four printed numbers plus the zero residual; the diagonal-basis reading and the doubled frequency count; the constant-coefficient licence and its failure for varying $\tilde M$; the spectrum display with the $q^2=-|\vec v|^2e_t$ proof; the $3.1\times10^{-15}$ and $1.6\times10^{-13}$ checks; the "four branches" reading; the central-$i$ sector statement; the anti-Hermitian case with $8.9\times10^{-16}$ and $3.6\times10^{-15}$; both halves of the selection rule with $3.6\times10^{-15}$ and $7.1\times10^{-15}$; the excluded case's imaginary spectrum and complex dispersion; the Dirac comparison; the threshold inequality, the massless case and $276$ of $300$; what the threshold is not; the free-case degeneracy and the governing thesis; the Legendre transform with the discriminant and the slope; the on-shell caution; the mass-shell constraint, the connection statement and the three absences; both denials; the charge per mode with Parseval; the energy as the symbol at zero frequency; the mass term's effect; the adds/relabels/cannot-reach ledger; the algebraic variation with the positivity argument; and what a mode cannot see.
