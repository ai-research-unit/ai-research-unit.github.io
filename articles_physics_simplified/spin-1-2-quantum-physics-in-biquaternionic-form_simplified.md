# __Spin-1/2 Quantum Physics in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/spin-1-2-quantum-physics-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Because $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$, the Hermitian subspace $\mathbb B_\Psi$ is exactly the real four-dimensional space of observables of a two-state system, the idempotents $\frac12(e_t\pm\vec u\,i)$ are exactly the spin-$\frac12$ pure-state projectors, and the normalised Hermitian form $2\operatorname{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ is exactly the Born-rule expectation — while the spinor itself lives in the module, not in the algebra.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ the biquaternion algebra with units $e_t=1$, $\vec e_x,\vec e_y,\vec e_z$ satisfying $\vec e_{\imath}^{2}=-e_t$; $i$ the scalar imaginary; $\tilde\Xi\in\mathbb C^{2}$ the spinor; $\rho_{\mathrm{sp}}=\lvert\tilde\Xi\rangle\langle\tilde\Xi\rvert$ the pure-state projector; $A=a_0I_2+a_1\sigma_1+a_2\sigma_2+a_3\sigma_3$ an observable with real $a_k$ and Pauli matrices $\sigma_k$; $S_{\imath}=\frac{1}{4\pi}\sigma_{\imath}$ the spin components; $\tilde\Pi_{\mathrm{id},++}=\frac12(e_t+\vec ui),\quad \tilde\Pi_{\mathrm{id},--}=\frac12(e_t-\vec ui)$ the idempotents with unit vector $\vec u$; $\operatorname{Sc}$ the scalar part; $\mathrm{ad}$ the adjoint; $\nu_m=m$ the mass wave number.

## The Load-Bearing Ideas

### 1. The two-state system, restated

A pure state is a unit spinor $\tilde\Xi$ up to phase, represented by the rank-one projector $\rho_{\mathrm{sp}}=\lvert\tilde\Xi\rangle\langle\tilde\Xi\rvert$ with $\rho_{\mathrm{sp}}^{2}=\rho_{\mathrm{sp}}$, $\rho_{\mathrm{sp}}^{\dagger}=\rho_{\mathrm{sp}}$, $2\operatorname{Sc}\rho_{\mathrm{sp}}=1$; a mixed state is a positive semidefinite Hermitian operator of trace one, and the pure states are the extreme points. An observable is Hermitian, $A=a_0I_2+a_1\sigma_1+a_2\sigma_2+a_3\sigma_3$ with real coefficients — a real four-dimensional space, closed under addition and real scaling but not complex multiplication — and the Born rule is $\langle A\rangle_\rho=\operatorname{Tr}(\rho A)$, reducing to $\langle\tilde\Xi\lvert A\rvert\tilde\Xi\rangle$ for pure states. Spin-$\frac12$ is the realisation with $S_{\imath}=\frac{1}{4\pi}\sigma_{\imath}$, state space $\mathbb C^{2}$, projectors $\tilde\Pi_{\mathrm{id},++,\vec u}=\frac12(I_2+\vec u\cdot\boldsymbol\sigma)$ and $\tilde\Pi_{\mathrm{id},--,\vec u}=\frac12(I_2-\vec u\cdot\boldsymbol\sigma)$, and rotation group $\mathrm{SU}(2)$, the double cover of $SO(3)$.

### 2. The isomorphism and its two subspaces

The map $e_t\mapsto I_2$, $\vec e_x\mapsto-i\sigma_1$, $\vec e_y\mapsto-i\sigma_2$, $\vec e_z\mapsto-i\sigma_3$, $i\mapsto iI_2$ is an algebra isomorphism: $\vec e_{\imath}^{2}\mapsto(-i\sigma_{\imath})^{2}=-\sigma_{\imath}^{2}=-I_2$, $\vec e_x\vec e_y\mapsto(-i\sigma_1)(-i\sigma_2)=-\sigma_1\sigma_2=-i\sigma_3$, and $(iI_2)^{2}=-I_2$ with $iI_2$ commuting with every $-i\sigma_{\imath}$. Under it, $\tilde H_\Psi=h_te_t+ih'_x\vec e_x+ih'_y\vec e_y+ih'_z\vec e_z$ maps to the Hermitian $h_tI_2+h'_x\sigma_1+h'_y\sigma_2+h'_z\sigma_3$, so $\mathbb B_\Psi$ is the space of Hermitian operators on $\mathbb C^{2}$; the anti-Hermitian subspace $\mathbb B_\Phi$ is $i$ times a Hermitian matrix; and the real quaternion subspace is the four-real-dimensional span of $I_2,i\sigma_1,i\sigma_2,i\sigma_3$, the matrices $\begin{pmatrix}x&-\bar y\\y&\bar x\end{pmatrix}$, a subalgebra isomorphic to $\mathbb H$.

### 3. Observables and pure states are exactly the algebra's Hermitian elements and idempotents

$\mathbb B_\Psi$ has real dimension four, matching the Hermitian $2\times2$ matrices; the basis $e_t,i\vec e_x,i\vec e_y,i\vec e_z$ maps to $I_2,\sigma_1,\sigma_2,\sigma_3$; $h_te_t$ is the trivial identity observable and $i(h'_x\vec e_x+h'_y\vec e_y+h'_z\vec e_z)$ the traceless part. The idempotents of $\mathbb B_\Psi$ are exactly $\tilde\Pi_{\mathrm{id},++}=\frac12(e_t+\vec ui),\quad \tilde\Pi_{\mathrm{id},--}=\frac12(e_t-\vec ui)$ with $\vec u$ a unit pure real quaternion, $u_x^{2}+u_y^{2}+u_z^{2}=1$; each is Hermitian, idempotent, normalised ($2\operatorname{Sc}\tilde\Pi_{\mathrm{id},++}=1,\quad 2\operatorname{Sc}\tilde\Pi_{\mathrm{id},--}=1$) and rank one, since every idempotent of $\mathbb B$ is $\frac12(e_t\pm\tilde Z i)$ with $\tilde Z$ a root of $-1$ and the real roots give these. Under the isomorphism $\tilde\Pi_{\mathrm{id},++}\mapsto\frac12(I_2+ u_x\sigma_1+ u_y\sigma_2+ u_z\sigma_3)=\frac12(I_2+\vec u\cdot\boldsymbol\sigma),\quad \tilde\Pi_{\mathrm{id},--}\mapsto\frac12(I_2- u_x\sigma_1- u_y\sigma_2- u_z\sigma_3)=\frac12(I_2-\vec u\cdot\boldsymbol\sigma)$, exactly the spin projector $\lvert\pm\vec u\rangle\langle\pm\vec u\rvert$: every spin-$\frac12$ pure state corresponds to one idempotent and vice versa.

### 4. The Hermitian form is the Born rule

For an idempotent $\tilde Q_{\mathrm{id}}$ and a Hermitian $\tilde H_\Psi$, $\langle\tilde H_\Psi\rangle_{\tilde Q_{\mathrm{id}}}=\langle\tilde Q_{\mathrm{id}},\tilde H_\Psi\rangle_*/\langle\tilde Q_{\mathrm{id}},e_t\rangle_*=2\operatorname{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ is real and equals the Born-rule expectation, because the idempotent maps to $\lvert\tilde\Xi\rangle\langle\tilde\Xi\rvert$ and the form to the trace pairing. The example with $\vec u=\vec e_z$: for $\tilde H_\Psi=i\vec e_x$, $\tilde\Pi_{\mathrm{id},++}\tilde H_\Psi=\frac12(i\vec e_x-\vec e_y)$ and $2\operatorname{Sc}=0$, the correct $\langle\uparrow_z\lvert S_x\rvert\uparrow_z\rangle$; for $\tilde H_\Psi=i\vec e_z$, $\tilde\Pi_{\mathrm{id},++}\tilde H_\Psi=\frac12(i\vec e_z+e_t)$ and $2\operatorname{Sc}=1$, the correct $\langle\uparrow_z\lvert S_z\rvert\uparrow_z\rangle$ up to the factor $\frac{1}{4\pi}$ absorbed in the normalisation.

### 5. The spinor lives in the module, and rotations versus boosts

The state space is $\mathbb C^{2}$, a real four-dimensional space; $\mathbb B\cong M_2(\mathbb C)$ acts on it by matrix multiplication as the unique irreducible module, every finite-dimensional module being a direct sum of copies. Hermitian elements act as Hermitian operators (observables with real eigenvalues); anti-Hermitian elements act as anti-Hermitian operators, the generators whose exponentials give the $*$-unitary group $\mathrm U(2)$. Strictly the spinor is not an element of $\mathbb B$: as a left module $\mathbb B\cong\mathbb C^{2}\oplus\mathbb C^{2}$, and the spinor space is a summand, not a naive subspace. The $*$-unitary biquaternions with $\tilde Q\tilde Q^{*}=e_t$ form $\mathrm U(2)$, whose determinant-one subgroup $\mathrm{SU}(2)$ is the spin rotation group; the unit-norm Hermitian elements $\cosh(\theta_{\mathrm{rap}}/2)+i\sinh(\theta_{\mathrm{rap}}/2)\vec u_{\mathrm b}$ are the boosts, with $\theta_{\mathrm{rap}}$ the rapidity, non-$*$-unitary but invertible; together they give $SL(2,\mathbb C)$, the double cover of $SO_{+}(1,3)$, with the quantum sector $\mathrm{SU}(2)$ and the relativistic extension $SL(2,\mathbb C)$.

### 6. The Dirac equation and its limits

The biquaternionic Dirac equation is the value-mixing pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^\natural\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, with $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ a biquaternion-valued field and mass $m$; at $m=0$ it reduces to $\tilde\nabla_\Phi\tilde\Xi=0$. It contains the mass-shell condition $\tilde P_\Phi\tilde P_\Phi^\natural=-m^{2}$ for plane waves, the two-component spin structure of the polarization biquaternion, and the linear mass term coupling the chiralities. Not claimed: it contains no quantisation to a Fock-space field, no full four-component Dirac spinor (the formulation gives a pair of Weyl spinors, with antiparticles requiring the direct sum with the complex conjugate), no many-body structure, and no interactions beyond electromagnetism.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the coordinates in which the article's objects are printed.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. $\mathbb B\cong M_2(\mathbb C)$ by an explicit map, and its Hermitian subspace is the real four-dimensional observable space of a two-state system.
2. Its idempotents $\frac12(e_t\pm\vec ui)$ are exactly the spin-$\frac12$ pure-state projectors, in one-to-one correspondence with pure states.
3. The normalised Hermitian form $2\operatorname{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ reproduces the Born-rule expectations, verified at $0$ and $1$ for the $z$-axis state.
4. The spinor is an element of the module $\mathbb C^{2}$, a summand of $\mathbb B$ as a left module, not an element of the algebra.
5. $\mathrm{SU}(2)$ supplies spin rotations and the unit-norm Hermitian elements the boosts, giving $SL(2,\mathbb C)$, while the biquaternionic Dirac equation supplies the relativistic kinetics but no quantisation.

## One-Sentence Version

The biquaternion algebra contains the complete algebraic structure of a spin-$\frac12$ quantum system — observables, pure states and Born rule — with the spinor residing in its two-dimensional module and $\mathrm{SU}(2)$ supplying the rotations.

## What This Simplification Omits

- The introduction's organisation; the contains/does-not-contain inventory; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the two-state recap; the isomorphism with its subspace images; the observable and idempotent identifications; the Born-rule form with its two numerical examples; the module statement and rotation/boost groups; and the Dirac equation with its explicit limits.
