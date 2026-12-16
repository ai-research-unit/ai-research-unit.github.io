# __The Fourier Transform and the Proca Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-proca-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In frequency space the Proca chart's empty bracket slot has a name, and the name is parity: the Proca symbol is even in the four-wave-number, so it has no imaginary central part and cannot generate a phase, while the branch label and the chart's failure set survive the transform only as statements about amplitudes — the branch as an indefinite quadratic form, not a spectral property, and the failure set as the amplitude cone.

**The potency names.** The massless frequency support is $\Sigma_{01}\cup\Sigma_{00}$: the **scaled idempotents** and the **nilpotents**.

**Symbols:** $\tilde\Upsilon_\Phi=2\pi i\nu_t^{\prime}e_t+2\pi\vec\nu_\Phi$ the wave-number element; $k^2=4\pi^2\nu_t^{\prime2}-4\pi^2\nu_\Phi^2$; $\nu_m=m$; $\sigma$ the Proca symbol; $\varrho\ge0$ the scale; $\varepsilon=\pm1$ the branch label; $\theta_{\mathrm{rap}}$ the rapidity; $\vec u_{\mathrm b}$ the boost axis; $\vec u$ a real unit vector; $\tilde U=\exp(i\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b})$; $\langle A\rangle_{\natural}=-|a_t^{\prime}|^2+|\vec a|^2$ the amplitude invariant; $[kA]=2\pi\nu_t^{\prime}a_t^{\prime}-2\pi\vec\nu_\Phi\cdot\vec a$ the Lorenz form; $\mathrm{ch}=\cosh\frac{\theta_{\mathrm{rap}}}{2}$, $\mathrm{sh}=\sinh\frac{\theta_{\mathrm{rap}}}{2}$; $E$ the energy, a frequency with $h=1$, so the Schrödinger symbol's constant is $2\pi E$ and its parity measure $4\pi E$.

## The Load-Bearing Ideas

### 1. The brackets are the types of the symbol

A general element of $\mathbb{B}$ splits into a real central, an imaginary central, a Hermitian vector and an anti-Hermitian vector part, and the symbol fills the first and one vector slot only: $\sigma=(k^2-4\pi^2\nu_m^2)\delta_{\imath\jmath}-2\pi\nu_{\imath} 2\pi\nu_{\jmath}$, with imaginary central part $=0$ and anti-Hermitian vector part $=0$.

The scalar part multiplies every amplitude direction by the same number — what the parent's scale bracket does when differentiated; the rank-one part carries every amplitude onto a multiple of the wave number — what the frame bracket does. On the material sector the imaginary central slot is empty, which is the parent's point: the potential is $ia_t^{\prime}e_t+\vec A$ with real coefficients and the word's parameters number four — scale, rapidity, axis and branch. The symbol has no imaginary central part because $k^2-\nu_m^2$ and $\nu_{\imath}\nu_{\jmath}$ are both real; a real matrix commutes with complex conjugation and cannot generate a phase. What replaces the phase is the frame, carried in the vector part: the parent's third and fourth rows are the symbol's two vector types.

### 2. A phase needs an odd symbol, and the Proca symbol is even

Measured on the same wave number $2\pi\nu_t^{\prime}=1.2$, with $2\pi\nu_m=0.7$ and $2\pi E=0.5$: for Proca, $|\sigma(-K)-\sigma(K)|=0.00\times10^0$; for Klein–Gordon, $0.00\times10^0$; for Dirac, $|\sigma(-K)+\sigma(K)|=4\pi\nu_m=1.400000$; for the Schrödinger symbol, $|\sigma(-\omega)+\sigma(\omega)|=4\pi E=1.000000$.

So the Proca and Klein–Gordon symbols are even and carry no constant, while the Dirac and Schrödinger symbols are affine — an odd linear part plus an even constant that differs only in its letter. An even symbol is invariant under $k\mapsto-k$, and an odd part is what a phase bracket needs. An even symbol is invariant under $k\mapsto-k$, and a phase bracket is precisely a quantity that changes sign under that reflection, so an even symbol has no room for one. This is why the Dirac chart carries a phase and the Proca chart does not, and the reason is not the spin but the order of the operator: first order admits a central imaginary coefficient, second order does not.

### 3. The branch is not a spectral property

The invariant $\langle A\rangle_{\natural}=-|a_t^{\prime}|^2+|\vec a|^2$ is homogeneous of degree two, so $\langle A+B\rangle_{\natural}=\langle A\rangle_{\natural}+\langle B\rangle_{\natural}+2\mathrm{Re}[A,B]_{\natural}$ with $[A,B]_{\natural}=-a_t^{\prime}(A)a_t^{\prime}(B)+\vec a(A)\cdot\vec a(B)$, and the cross term is not zero in general.

Measured on two timelike amplitude elements $\tilde Q_1,\tilde Q_2$ with coordinate lists $(2,0.1,0,0)$ and $(2,-0.1,0,0)$: $\langle\tilde Q_1\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}=+3.99$ but $\langle\tilde Q_1+\tilde Q_2\rangle_{\natural}=+16.00$ against a sum-of-invariants reading of $7.98$ — so the invariant of a sum is not the sum of the invariants. The boundary of the branch is a cone and not a subspace: for amplitude elements $a,b$ with coordinate lists $(1,1,0,0)$ and $(1,-1,0,0)$ both invariants vanish, while $\langle a+b\rangle_{\natural}=+4.0$ and the difference is spacelike.

So the chart's piecewiseness is not a statement about modes: a field is a superposition of modes, and the branch at an event is the sign of the invariant of the sum, which the summands' branches do not determine. What the transform does carry is the bracket structure — the scale and frame are first-order objects and their gradients are the symbols, while the branch is second-order and its gradient is nothing.

### 4. The failure set is the amplitude cone

The chart fails where the local four-vector is lightlike, $\langle\tilde A_\Phi\rangle_{\natural}=-(a_t^{\prime})^2+\vec A^2=0$, which is one real equation on four real parameters cutting the material sector to a three-dimensional cone; on a mode it reads $-|a_t^{\prime}|^2+|\vec a|^2=0$.

The codimension is one in both readings for the same reason: in the algebra the equation is complex and costs two real conditions, on the material sector the coefficients are real and it costs one, and on the amplitudes the same happens again. The parent's sector label transfers: a lightlike material potential satisfies $\tilde A_\Phi^2=\eta\tilde A_\Phi$ with $\eta=2ia_t^{\prime}$, so it lies in $\Sigma_{01}$ and not $\Sigma_{00}$.

What the transform adds here is only the location: the parent's cone is a set of field values in spacetime, on a mode it is a set of amplitudes at one wave number — the equation unchanged, the variety unchanged. And the failure set is larger than the scalar chart's and the transform does not shrink it: there the chart fails where $\varrho=0$, a codimension-two set, here on the whole light cone of field values.

### 5. Piecewiseness becomes a property of amplitudes, with a bound

A Fourier mode is a constant frame, so every mode sits strictly inside one branch; the parent's plane-wave section makes this explicit, for $\tilde A_\Phi=\tilde A_0\cos\theta_{\mathrm{pwp}}$ with constant timelike $\tilde A_0$. The transform's support sees the scale and not the flip: a plane wave's transform is supported at one wave number with an amplitude, and the amplitude's invariant sign is the branch, while the node where $\varepsilon$ flips is a zero of the scale and a feature of the real wave, not of the mode.

The gain: the branch becomes a property of an amplitude, discussable without reference to a spacetime point, and the amplitude cone is a fixed algebraic object. The bound: the branch of a field is the branch of the sum. What would be needed to recover the piecewiseness is a statement about the phase of the superposition, since two modes of different wave numbers superpose with a relative phase and the invariant of the sum depends on it; the transform keeps both amplitudes and the relative phase, but the invariant of the sum is not a spectral function.

The transform neither creates nor removes the branches, because they exist as soon as the material sector's invariant is indefinite; and no sector is exchanged, since the word decomposes an element of $\mathbb{B}_\Phi$, the amplitudes are its four real components, and the parity is a property of a matrix of complex numbers.

### 6. The Lorenz condition in the chart, on a mode

The parent's divergence display becomes one algebraic equation: $[kA]=2\pi\nu_t^{\prime}a_t^{\prime}-2\pi\vec\nu_\Phi\cdot\vec a=0$, one linear condition on the four amplitudes, and it is the Lorenz plane.

It is the same plane as the symbol's kernel, named in the chart's letters: the form companion computes the kernel on the shell and finds it three-dimensional and annihilated to $3\times10^{-17}$, and here the same plane is written as the vanishing of one linear form. The chart's letters and the amplitude's components are related by a change of basis and not by a transform, since the word's four parameters are a polar decomposition of the same four numbers. What the chart adds is the reading of the condition as a transport equation: the parent identifies $S$ with $\sum_{\imath}\partial_{\imath}(ru_{\imath})$ on the timelike branch, the conservation of the field's own current in the flow's own density.

## Five-Sentence Summary

1. The symbol's scalar and rank-one parts are exactly the parent's scale and frame brackets, and its imaginary central part is zero because the material potential is real.
2. The Proca symbol is even in the wave number while the Dirac symbol is odd — $0.00\times10^0$ against $1.400000$ — so a phase bracket has no slot in the Proca symbol.
3. The branch label is an indefinite quadratic form on amplitudes, so it is not determined by any function of the spectrum: two timelike amplitudes of invariant $+3.99$ sum to $+16.00$.
4. The chart's failure set on a mode is the amplitude cone, one real equation of codimension one, carrying the sector label $\Sigma_{01}$.
5. The Lorenz condition on a mode is the single linear form $[kA]=0$ — the symbol's kernel in the chart's letters — while the transform moves the branch from spacetime to amplitudes without removing it.

## One-Sentence Version

In frequency space the Proca chart's missing phase bracket is the symbol's evenness, its branch becomes an indefinite quadratic form on amplitudes rather than a spectral property, and its failure set becomes the amplitude cone, with the Lorenz condition reduced to one linear equation.

## What This Simplification Omits

- The conventions section with the full bracket table, the slot-by-slot correspondence discussion, the limits section, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the four-part type split and the two filled slots; the empty imaginary central slot with its reality reason; the parity table's four measured values at the stated wave number, mass and $2\pi E$; the even-versus-odd argument; the quadratic form, the cross term and the $+3.99$/$+16.00$/$7.98$ measurement; the lightlike-sum example with $+4.0$; the bracket-order remark; the amplitude cone with its codimension and $\Sigma_{01}$ label; the larger-failure-set comparison; the constant-frame statement with the node remark; the gain and the bound; the phase requirement for recovery; the no-sector-exchange statement; the $[kA]=0$ condition with the $3\times10^{-17}$ kernel; the change-of-basis remark; and the transport reading.
