# __The Zeeman and Stark Effects in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-zeeman-and-stark-effects-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Both effects are one algebraic object — a scalar-free Hermitian element $i\vec h_\Psi$ of $\mathbb B_\Psi$ — and they differ only in where that element sits in the energy eigenbasis: the magnetic coupling $\tilde H_{\Psi,\mathrm{ham},Z}=-\frac{f_{\mathrm{frq},L}}{2}i\vec u$ is diagonal there because a spin-$\frac12$ carries a permanent magnetic dipole, giving a linear, isotropic splitting $\frac{1}{2\pi}\lvert\gamma\rvert B$, while the electric coupling $\tilde H_{\Psi,\mathrm{ham},S}=-Ed\,i\vec e_x$ is off-diagonal because definite parity forbids a diagonal dipole, giving linear splitting $\pm dE$ only at degeneracy and a quadratic shift $-\frac12\alpha E^{2}$ with $\alpha=\frac{2d^{2}}{f_{\mathrm{frq},0}}$ otherwise.

**Symbols:** $\vec\mu=\gamma\vec S$ the magnetic moment; $\gamma$ the gyromagnetic ratio; $\vec B=B\vec u$ the field with $\vec u=\vec B/B$; $\omega_L=\gamma B$ the Larmor frequency; $\tilde S_\Psi(\vec u)=\frac{1}{4\pi}i\vec u$; $\tilde\Pi_{\mathrm{id},++}(\vec u)=\frac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\frac12(e_t- i\vec u)$; $\vec d$ the electric dipole, $d$ its off-diagonal matrix element; $\vec E$ the electric field; $f_{\mathrm{frq},0}$ the unperturbed splitting; $\alpha$ the static polarizability; $g_{ij}$ the g-tensor.

## The Load-Bearing Ideas

### 1. The Zeeman coupling and its isotropic linear splitting

$\tilde H_{\Psi,\mathrm{ham},Z}=-\gamma\vec B\cdot\tilde S_\Psi=-\frac{f_{\mathrm{frq},L}}{2}i\vec u$, which under the isomorphism goes to $-\frac{f_{\mathrm{frq},L}}{2}\vec u\cdot\boldsymbol\sigma$, and decomposes as $-\frac{f_{\mathrm{frq},L}}{2}\tilde\Pi_{\mathrm{id},++}(\vec u)+\frac{f_{\mathrm{frq},L}}{2}\tilde\Pi_{\mathrm{id},--}(\vec u)$ since $\vec u\cdot\tilde S_\Psi\tilde\Pi_{\mathrm{id},++}=+\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},++},\quad \vec u\cdot\tilde S_\Psi\tilde\Pi_{\mathrm{id},--}=-\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},--}$. The eigenvalues are $E_\pm=\pm\frac{f_{\mathrm{frq},L}}{2}$, so the Zeeman splitting is $\frac{1}{2\pi}\lvert\omega_L\rvert=\frac{1}{2\pi}\lvert\gamma\rvert B$ — linear in the field and independent of its direction. The direction enters only through the eigenstates: rotating the field rotates the eigenbasis on the Bloch sphere and leaves the two levels fixed. For an electron $\gamma=-2\pi g_e\mu_B$ with $g_e\approx2.0023$, so the splitting is $g_e\mu_BB$; the magnitude and $\gamma$ itself are external data the algebra does not determine.

### 2. Anisotropy, crossings, and the selection rule

The most general linear magnetic coupling is $\tilde H_{\Psi,\mathrm{ham},Z}=2\pi\mu_B\,B_i\,g_{ij}\tilde S_{\Psi,j}$ with real $3\times3$ tensor $g_{ij}$, still Hermitian of the form $ih_j\vec e_j$ with $h_j=\frac{\mu_B}{2}g_{ij}B_i$, so the spectrum is $\pm\frac12\mu_B\lvert g\vec B\rvert$ and the splitting $\mu_B\lvert g\vec B\rvert$ depends on the angle between field and principal axes. Because the splitting is proportional to $B$ for $B>0$, a spin-$\frac12$ has a single crossing at $B=0$, where the idempotents become degenerate and any axis is an eigenbasis; there is no accidental degeneracy. The selection rule is a commutator: $[\tilde H_{\Psi,\mathrm{ham},Z},dE\,i\vec e_x]=-2(-\frac{f_{\mathrm{frq},L}}{2}\vec u)\times(dE\,\vec u_x)=f_{\mathrm{frq},L}\,dE\,\vec u\times\vec u_x$, non-zero precisely when the transverse coupling is not parallel to the field — so $\delta m=\pm1$ for a transverse drive and $\delta m=0$ for a longitudinal one is the vanishing or non-vanishing of this cross product.

### 3. Linear Stark at degeneracy

The electric coupling is $\tilde H_{\Psi,\mathrm{ham},S}=-\vec d\cdot\vec E=-Ed\,i\vec e_x$ in the two-level truncation, with the dipole along the field and only the off-diagonal element retained: a physical dipole is odd under inversion, so its diagonal elements between states of definite parity vanish and only the off-diagonal one survives. For a pair of opposite parity and equal unperturbed energy, $\tilde H_{\Psi,\mathrm{ham}}=-Ed\,i\vec e_x$ has $\vec h_\Psi=(-dE,0,0)$ and eigenvalues $E_\pm=\pm dE$ — a linear Stark splitting, with eigenstates $\tilde\Pi_{\mathrm{id},++}(\vec u_x),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_x)$ carrying opposite permanent dipole moments $\pm d$ along $\vec u_x$. In the algebra this is only the spectral decomposition of a scalar-free Hermitian element with vector part along the field axis: $-dE\,i\vec e_x=-dE(\tilde\Pi_{\mathrm{id},++}(\vec u_x)-\tilde\Pi_{\mathrm{id},--}(\vec u_x))$.

### 4. Quadratic Stark and the polarizability

For a non-degenerate pair with splitting $f_{\mathrm{frq},0}$ and the same coupling, $\tilde H_{\Psi,\mathrm{ham}}=-\frac{f_{\mathrm{frq},0}}{2}i\vec e_z-Ed\,i\vec e_x$, the endpoints are $E_\pm(E)=\pm\sqrt{(\frac{f_{\mathrm{frq},0}}{2})^{2}+(Ed)^{2}}$; for $\lvert Ed\rvert\ll f_{\mathrm{frq},0}$ expansion gives $E_\pm=\pm\frac{f_{\mathrm{frq},0}}{2}\pm\frac{E^{2}d^{2}}{f_{\mathrm{frq},0}}+O(E^{4})$. The ground state therefore shifts by $\delta E_0=-\frac{E^{2}d^{2}}{f_{\mathrm{frq},0}}=-\frac12\alpha E^{2}$ with $\alpha=\frac{2d^{2}}{f_{\mathrm{frq},0}}$: second order, because the first-order shift vanishes for states of definite parity and no permanent moment. The same result reads as level repulsion: the separation $\sqrt{(f_{\mathrm{frq},0})^{2}+(2Ed)^{2}}$ grows from $f_{\mathrm{frq},0}$ toward $2\lvert Ed\rvert$, and at $\lvert Ed\rvert=\frac{f_{\mathrm{frq},0}}{2}$ the exact lower shift is $-0.20711\,f_{\mathrm{frq},0}$ against the quadratic prediction $-0.25\,f_{\mathrm{frq},0}$. The two-level $\alpha$ is the truncation of the standard second-order tensor $\alpha_{ij}=2\sum_{n\neq0}\frac{\langle0\lvert d_i\rvert n\rangle\langle n\lvert d_j\rvert0\rangle}{E_n-E_0}$; for hydrogen the sum gives $\alpha_{\mathrm H}=\frac92a_0^{3}$ in atomic units, i.e. $4\pi\epsilon_0\cdot\frac92a_0^{3}$ in SI, dominated by the $2p$ states.

### 5. The two couplings compared, and the avoided crossing

Both couplings are of the form $i\vec h_\Psi$ with real $\vec h_\Psi$, both traceless when permanent moments vanish, and the difference is the placement in the $\vec u_z$ eigenbasis:

| Feature | Zeeman | Stark |
| --- | --- | --- |
| Coupling | $-\frac{f_{\mathrm{frq},L}}{2}i\vec e_z$ | $-E(d_1i\vec e_x+d_2i\vec e_y)$ |
| Position in $\vec u_z$ eigenbasis | diagonal | off-diagonal |
| Permanent moment | yes (magnetic) | no (parity) |
| First-order shift | linear, $\pm\frac{f_{\mathrm{frq},L}}{2}$ | zero unless degenerate |
| Degenerate case | crossing at $B=0$ | linear, $\pm dE$ |
| Non-degenerate case | — | quadratic, $-\frac12\alpha E^{2}$ |
| Mixes eigenstates | no | yes |

The magnetic coupling is diagonal because the two spin states carry definite opposite magnetic moments; the electric coupling is off-diagonal because they carry no definite electric dipole moment. The Stark Hamiltonian is also the standard avoided-crossing problem: without coupling the levels would cross at zero detuning, and the coupling $Ed$ opens a gap $2\lvert Ed\rvert$ there. Not claimed: the effects are standard and reproduced exactly, and $\gamma$, $\mu_B$, $d$ and the level spacing are external data.

## Five-Sentence Summary

1. The Zeeman and Stark couplings are both scalar-free Hermitian elements of $\mathbb B_\Psi$, differing by position in the energy eigenbasis.
2. The magnetic coupling is diagonal, giving the isotropic linear splitting $\frac{1}{2\pi}\lvert\gamma\rvert B$, or $\mu_B\lvert g\vec B\rvert$ with a g-tensor.
3. The electric coupling is off-diagonal, so first-order shifts vanish except at degeneracy, where the linear Stark splitting is $\pm dE$.
4. Away from degeneracy the shift is quadratic, $-\frac12\alpha E^{2}$ with $\alpha=\frac{2d^{2}}{f_{\mathrm{frq},0}}$, the truncation of the standard polarizability tensor.
5. The selection rule and the avoided crossing follow from the same commutator and level-repulsion algebra.

## One-Sentence Version

Zeeman and Stark are one algebraic coupling seen diagonally and off-diagonally, which is why one splits linearly and isotropically and the other only at degeneracy or else quadratically.

## What This Simplification Omits

- The introduction's advance list; the sign conventions discussion; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the Zeeman coupling with splitting and g-tensor; the commutator selection rule; linear and quadratic Stark; the polarizability with the hydrogen value and the $-0.20711$ check; and the comparison table with the avoided crossing.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
