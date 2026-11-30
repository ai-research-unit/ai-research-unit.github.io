# __The Fourier Transform and the Coupled Schrödinger Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-coupled-schrodinger-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coupled symbol is the free symbol with its two arguments translated, $\sigma_{\mathrm{gco}}(\omega,\vec\nu_\Phi)=\sigma_{\mathrm{free}}(\omega+\frac{2\pi q\omicron_{\mathrm{pot}}}{h},\vec\nu_\Phi-\frac{q\vec A}{h})$, and that affine renaming is exact — so the coupling creates no new dispersion relation, leaves the curvature (and therefore the mass) untouched, and moves only the position and the width of the pole pair.

**Symbols:** $\omega$ the frequency; $f_{\mathrm{frq}}$ with $hf_{\mathrm{frq}}$ the energy; $\vec\nu_\Phi$ the wave vector; $q$ the coupling; $\omicron_{\mathrm{pot}}$ the electric potential; $\vec A$ the vector potential; $\vec\pi=h\vec\nu_\Phi-q\vec A$ the mechanical momentum; $\tilde H_{\mathrm{gco},\Psi}=(h_t-q\omicron_{\mathrm{pot}})e_t+i(\vec h_\Psi-q\vec A)$ the shifted Hamiltonian; $h_t$ the mean; $\lvert\vec h_\Psi\rvert$ the gap's half; $\nu_m$ the mass frequency; $m$ the mass; $\sigma$ the symbol.

## The Load-Bearing Ideas

### 1. Two settings, two symbols, and they do not compete

In the operator setting the Hamiltonian is $\hat H=-\frac{h^{2}}{4\pi^{2}}\Delta_\Phi/(2m)+V$ and the connection constant, and the frequency-space equation is $(hf_{\mathrm{frq}}+q\omicron_{\mathrm{pot}}-\frac{1}{2m}\sum_\imath(h\nu_{\Phi,k}+qA_\imath)^{2})\hat{\tilde\Xi}=0$: the symbol $\sigma_{\mathrm{gco}}=hf_{\mathrm{frq}}+q\omicron_{\mathrm{pot}}-\frac{1}{2m}\lvert h\vec\nu_\Phi-q\vec A\rvert^{2}$ is a central scalar, because the operator is central and second order in space and the algebra's vector structure does not appear. In the constant setting the symbol is the element $\sigma_{\mathrm{gco}}(\omega)=hf_{\mathrm{frq}}e_t-\tilde H_{\mathrm{gco},\Psi}$, whose determinant is $((hf_{\mathrm{frq}}-h_t+q\omicron_{\mathrm{pot}})^{2}-\lvert\vec h_\Psi-q\vec A\rvert^{2})^{2}$. The two do not compete: one is the symbol of the differential operator, the other of the ordinary differential equation, and they coincide on a plane wave of a constant Hamiltonian. Which symbol carries which finding: the translation identity is the operator setting's, the gap is the constant setting's.

### 2. The translation identity, and the sign that is not free

With $\sigma_{\mathrm{free}}(\omega,2\pi\vec\nu_\Phi)=hf_{\mathrm{frq}}-\lvert h\vec\nu_\Phi\rvert^{2}/(2m)$, the identity holds by substitution and cancellation of $\frac{h}{2\pi}$ in both arguments, and it needs no property of the algebra; verified over one hundred draws of $(\omega,\vec\nu_\Phi,\omicron_{\mathrm{pot}},\vec A)$. Every statement about the free symbol therefore transfers by a shift, exactly and not asymptotically — the coupling renames the arguments and the renaming is affine. It does not say that $\vec\nu_\Phi$ is the kinetic momentum: the shifted argument $h\vec\nu_\Phi-q\vec A$ is the mechanical momentum, one of the two invariant combinations, the other being the energy $hf_{\mathrm{frq}}+q\omicron_{\mathrm{pot}}$, and they are the symbol's only arguments. The sign of the frequency shift is plus and is fixed by the parent's temporal covariant derivative: taking $\omega-\frac{2\pi q\omicron_{\mathrm{pot}}}{h}$ instead would differ from the parent's equation by $2q\omicron_{\mathrm{pot}}$, so the opposite sign is excluded. The free symbol is recovered twice, by $\omicron_{\mathrm{pot}}=\vec A=0$ and by $q=0$, which is the check that the sign is the parent's. The translation is in two independent variables and not a rotation, and it is not the local symmetry — a local transformation is not a constant shift.

### 3. The curvature is invariant, the gap moves

Differentiating the operator symbol twice gives $\frac{\partial^{2}\sigma_{\mathrm{gco}}}{\partial\nu_{\Phi,k}^{2}}=-\frac{hc}{(2\pi)^{2}\nu_m}$ for each slot, independent of $\vec A$ and $\omicron_{\mathrm{pot}}$: a central difference at $2\pi\nu_x=0.4$ with step $10^{-4}$ returned $-0.588235294$, $-0.588235294$ and $-0.588235297$ for $\vec A=0$, $\vec A=(0.3,-0.2,0.5)$ and $2\vec A$, the spread being the step's. The vector potential enters inside a square, and a shift inside a square changes the first derivative and not the second, so the effective mass is the bare mass and the coupling does not renormalise it. The gap is the other way: the eigenvalues of $L_{\tilde H_{\mathrm{gco},\Psi}}$ are $(h_t-q\omicron_{\mathrm{pot}})\pm\lvert\vec h_\Psi-q\vec A\rvert$, so the gap is $2\lvert\vec h_\Psi-q\vec A\rvert$ — with $\lvert\vec h_\Psi\rvert=0.616441$ it is $1.232882$, and with $q\omicron_{\mathrm{pot}}=0.4$ alone it stayed $1.232882$ while the symbol's value at one frequency changed by exactly $-0.400000$. So a measurement of the gap determines $\lvert\vec h_\Psi-q\vec A\rvert$ and not $\vec h_\Psi$, and a measurement of the curvature determines $m$ and nothing else: the transform separates the mass from the vector potential. The gap is not a mass — the free gap $2\lvert\vec h_\Psi\rvert$ is twice a momentum, and the mass appears as the curvature.

### 4. Why the connection cannot split the symbol

Both potential components are central — $\omicron_{\mathrm{pot}}$ is real and multiplies $e_t$, $A_\imath$ is real and multiplies nothing — so $D_\imath$ commutes with the units and acts on each of the four complex coefficients separately and identically, and the four copies share one symbol with a common zero set. In frequency space $i\frac{h}{2\pi}D_t$ becomes $hf_{\mathrm{frq}}+q\omicron_{\mathrm{pot}}$ and $-i\frac{h}{2\pi}D_\imath$ becomes $h\nu_{\Phi,k}+qA_\imath$: numbers, not operators. The covariant derivatives do not commute and their commutator is the field strength, but in the symbol that commutator contributes nothing, because the symbol is the image of the operator at one wave vector. That is not a paradox: a constant $\vec A$ shifts the wave vector, while a constant $\vec B$ comes from a non-constant $\vec A$, and then the symbol ceases to exist at a single wave vector — the licence is constant coefficients, not constant field strength.

### 5. The poles, their spacing, and what survives

The zeros of the determinant are at $hf_{\mathrm{frq}}=h_t-q\omicron_{\mathrm{pot}}\pm\lvert\vec h_\Psi-q\vec A\rvert$, each twice: the free pair translated by $-q\omicron_{\mathrm{pot}}$ and with its half-gap enlarged to $\lvert\vec h_\Psi-q\vec A\rvert$. The spacing $2\lvert\vec h_\Psi-q\vec A\rvert$ is invariant and the position is not; under the local transformation both the mechanical momentum and the energy are invariant. The ranks are the free ranks — invertible off the zeros, rank two at a zero, rank zero at the single zero of a scalar Hamiltonian — and the connection changes none of the three. For $\vec h_\Psi=0$ and $\vec A=0$ the pair collapses to $h_t-q\omicron_{\mathrm{pot}}$, a scalar potential shifting the collapse point without opening a gap. The pole set is a locus in the space of the two invariants $\mathcal E$ and $\vec\pi$, and what the coupling adds is exactly one translation and one split, with no new prediction, solution or statement about a varying field strength.

## Five-Sentence Summary

1. The two settings carry two symbols, a scalar for the operator and an element for the constant Hamiltonian.
2. The coupled symbol is the free symbol at translated frequency and wave vector, and the shift's sign is fixed by the parent.
3. The curvature is unchanged by the connection, so the effective mass is the bare mass.
4. The gap becomes $2\lvert\vec h_\Psi-q\vec A\rvert$ and shifts in position by the scalar potential, its spacing invariant.
5. Centrality keeps the symbol one object with four identical copies, and the pole ranks are the free ranks.

## One-Sentence Version

Coupling translates the free Fourier symbol's two arguments without changing its curvature, so the mass is untouched and only the pole pair's position and width move.

## What This Simplification Omits

- The conventions' derivation of the two slots' signs; the detailed ranks' discussion; the degenerate-case ledger; the open questions; the limits on varying connection; the notation table and further reading.

Kept: the claim; the symbol list; both settings and their symbols; the translation identity with its two recoveries and the excluded sign; the curvature with its three numerical checks and the gap values; the centrality argument; and the pole set with its invariance.
