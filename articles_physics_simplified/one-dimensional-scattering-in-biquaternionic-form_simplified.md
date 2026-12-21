# __One-Dimensional Scattering in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/one-dimensional-scattering-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Because $H=[-\frac{1}{8\pi^{2}m}\partial^{2}/\partial R_x^{2}+V(r_x)]e_t$ is a multiple of the identity, the scattering matrix is $\tilde{\mathcal S}_\Psi=S\otimes I_2$: every amplitude is a scalar function of the wave vector, the module is scattered trivially, and there is no spin-flip channel of any kind.

**Symbols:** $V$ the potential; $V_0$ its height; $E$ the energy; $m$ the mass; $\nu_m=m$ the mass wave number; $\nu_\Phi$ the wave number with $2\pi\nu_\Phi=\sqrt{(2\pi)^{2}2m(E-V)/h^{2}}$; $\nu_{\Phi,\mathrm{ev}}$ the decay constant when $E<V$; $t$, $r$ the transmission and reflection amplitudes; $R=\lvert r\rvert^{2}$, $T=\lvert t\rvert^{2}$; $\digamma_{\mathrm{pot}}$ the delta strength; $\beta=\frac{2\pi m\digamma_{\mathrm{pot}}}{h^{2}\nu_\Phi}$; $n_b$ the bound-state count; $\delta=\arg t$.

## The Load-Bearing Ideas

### 1. Centrality reduces the problem to a scalar envelope

Since $H=h_t(r_x)e_t$ is central, the stationary equation is componentwise the scalar equation $-\frac{1}{8\pi^{2}m}\frac{\mathrm{d}^{2}\xi_{\mathrm{scl}}}{\mathrm{d}x^{2}}+V\xi_{\mathrm{scl}}=E\xi_{\mathrm{scl}}$, and every solution is $\tilde\Xi=\xi_{\mathrm{scl}}\xi$ with $\xi$ a constant module element. The potential does not mix the components; the module factor is a fixed vector carried through. On each interval of constant $V$ the solution is $\xi_{\mathrm{scl},j}=A_j\exp(ik_{\Phi,j}x)+B_j\exp(-ik_{\Phi,j}x)$, so a piecewise-constant potential is a linear algebra problem in the coefficient vectors $(A_j,B_j)$. For $E<V_j$ the wave number is imaginary, an evanescent wave with decay constant $\nu_{\Phi,\mathrm{ev},j}=\sqrt{2m(V_j-E)}$.

### 2. Flux conservation is the $*$-unitarity of $S$

The current is $J=\frac{1}{4\pi i\nu_m}2\mathrm{S}(\tilde\Xi^{\dagger}\frac{\mathrm{d}\tilde\Xi}{\mathrm{d}x}-(\frac{\mathrm{d}\tilde\Xi}{\mathrm{d}x})^{\dagger}\tilde\Xi)$, and equating it on the two sides gives $\lvert A\rvert^{2}+\lvert D\rvert^{2}=\lvert B\rvert^{2}+\lvert C\rvert^{2}$, that is $S^{*}S=I_2$. Expanding: $\lvert t\rvert^{2}+\lvert r_2\rvert^{2}=1$, $\lvert r\rvert^{2}+\lvert t_2\rvert^{2}=1$, and $t^{*}r_2+r^{*}t_2=0$; for incidence from the left this is $\lvert r\rvert^{2}+\lvert t\rvert^{2}=R+T=1$. The $S$-matrix is a $*$-unitary element, not a unit-norm rotor. Where the asymptotic wave vectors differ, the flux factor is the ratio of group velocities, $T=\frac{\nu_{\Phi,2}}{\nu_{\Phi,1}}\lvert t\rvert^{2}$.

### 3. The exactly solvable potentials are one matching problem

| Potential | Transmission $T$ |
| --- | --- |
| step, $E>V_0$ | $\frac{4\nu_{\Phi,1}\nu_{\Phi,2}}{(\nu_{\Phi,1}+\nu_{\Phi,2})^{2}}$, with $R=(\frac{\nu_{\Phi,1}-\nu_{\Phi,2}}{\nu_{\Phi,1}+\nu_{\Phi,2}})^{2}$ |
| barrier, $E<V_0$ | $[1+\frac{V_0^{2}\sinh^{2}(2\pi\nu_{\Phi,\mathrm{ev}}a)}{4E(V_0-E)}]^{-1}$ |
| barrier, $E>V_0$ | $[1+\frac{V_0^{2}\sin^{2}(2\pi\nu_{\Phi,2}a)}{4E(E-V_0)}]^{-1}$ |
| delta, $\beta$ | $\frac{1}{1+\beta^{2}}$, with $t=\frac{1}{1+i\beta}$, $r=\frac{-i\beta}{1+i\beta}$ |
| well, $E>0$ | $[1+\frac{V_0^{2}\sin^{2}(2\pi\nu_{\Phi,2}a)}{4E(E+V_0)}]^{-1}$ |

The step's coefficients are those of a sudden change of impedance, and $T\to0$ as $\nu_{\Phi,2}\to0$ says the wave cannot enter a classically forbidden region at threshold; below it the current vanishes identically and the flux is entirely reflected. Above the barrier the transmission oscillates between one and $[1+V_0^{2}/4E(E-V_0)]^{-1}$, reached at $2\pi\nu_{\Phi,2}a=(n+\frac12)\pi$: the Ramsauer–Townsend resonances, where the barrier spans a half-integer number of wavelengths. For a thick barrier the exact formula reduces to $T\approx\frac{16E(V_0-E)}{V_0^{2}}\exp(-4\pi\nu_{\Phi,\mathrm{ev}}a)$, whose exponent $4\pi\nu_{\Phi,\mathrm{ev}}a=2\int_0^{a}\sqrt{2m(V_0-E)}\,\mathrm{d}x$ is the leading WKB tunnelling factor. The checks: the transfer-matrix matching and the closed form agree to a relative error below $2\times10^{-14}$ at the sampled energies, $R+T=1$ holds to $10^{-12}$, the $E\to V_0$ limit reproduces the removable value $T=[1+\frac{mV_0a^{2}}{2h^{2}/4\pi^{2}}]^{-1}$, and the thick-barrier ratio (exact over asymptotic) at $E=0.4V_0$, $2\pi\nu_{\Phi,\mathrm{ev}}a=6$ is $0.999989$. The well is transparent whenever $2\pi\nu_{\Phi,2}a=n\pi$, and the barrier and well formulas are one expression continued in the sign of $V_0$.

### 4. Composite potentials are matrix products

Across a step the coefficients transform by a $2\times2$ step matrix, and across a region of length $a$ with wave vector $q$ by $P(a)=\mathrm{diag}(\exp(iqa),\exp(-iqa))$; a potential of $n$ piecewise-constant regions therefore has a transfer matrix that is the ordered product of $n$ step inverses and $n-1$ propagation matrices. The single delta is the worked element: $M_\delta(\beta)=\begin{pmatrix}1+i\beta & i\beta\\ -i\beta & 1-i\beta\end{pmatrix}$, with unit determinant, reflecting the flux preservation of the transfer relation.

### 5. Bound states, and Levinson's theorem with its half-unit offset

The attractive delta well has exactly one bound state at $E_b=-\frac{m\digamma_{\mathrm{pot}}^{2}}{2h^{2}/4\pi^{2}}=-\frac{h^{2}4\pi^{2}\nu_{\Phi,\mathrm{ev},b}^{2}}{8\pi^{2}m}$ with $2\pi\nu_{\Phi,\mathrm{ev},b}=\frac{(2\pi)^{2}m\lvert\digamma_{\mathrm{pot}}\rvert}{h^{2}}$, its wave function $\exp(-2\pi\nu_{\Phi,\mathrm{ev},b}\lvert x\rvert)$ decaying in both directions, fixed by the same matching condition continued to purely imaginary $\nu_\Phi$. Bound states are fields $\tilde\Xi=\xi_{\mathrm{scl},b}\xi$ with $\xi_{\mathrm{scl},b}\in L^{2}(\mathbb{R})$, the discrete part of the central Hamiltonian's spectrum; they are not on the zero-divisor cone, which constrains algebra elements and not energy, and they are not scattering states. The one-dimensional count obeys $\delta(0)-\delta(\infty)=\pi(n_b-\frac12)$, with the trivial winding of the resonances removed: the half-unit is the threshold remnant. For the attractive delta, $n_b=1$ and $\arg t=\arctan(\frac{2\pi\nu_{\Phi,\mathrm{ev},b}}{k})$, running from $\pi/2$ at threshold to zero at infinite energy — a change of $\pi/2=\pi(1-\frac12)$ — and each additional bound state shifts the threshold phase by $\pi$. The count is a winding number: $t=1/W(2\pi\nu_\Phi)$ with $W$ analytic in the upper half of the wave-number plane, which is what makes the theorem a theorem rather than a fit.

## Five-Sentence Summary

1. A scalar potential is central, so the biquaternionic scattering problem reduces to a scalar envelope with a frozen module factor.
2. Flux conservation makes the $S$-matrix $*$-unitary, giving $R+T=1$.
3. Step, barrier, delta and well are one matching problem, with the Ramsauer–Townsend and WKB limits as its two faces.
4. Composite potentials compose by transfer matrices, the delta's having unit determinant.
5. Bound states form the discrete spectrum and their count is a winding number obeying Levinson's theorem with a half-unit offset.

## One-Sentence Version

One-dimensional scattering in biquaternionic form is scalar scattering with a central $S$-matrix, so nothing acts on the module and no spin-flip channel exists.

## What This Simplification Omits

- The conventions list; the derivation of the matching conditions at each potential; the transfer-matrix algebra in full; the Wigner time delay; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the central reduction with the evanescent convention; the flux and unitarity statement with the group-velocity factor; the table of transmissions with the Ramsauer–Townsend and WKB limits and all four numerical checks; the delta transfer matrix; and the bound-state and Levinson content.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the incident beam, and the projection read is the transmission weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
