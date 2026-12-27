# __Helicity in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/helicity-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Helicity is met on two levels and they are one object seen from two sides: on a carrier it is the operator $\digamma_{\mathrm{hlc}}=\vec u_p\cdot\vec S$ — the spin projected on a declared momentum axis, with spectrum $\frac{1}{2\pi}h$, $h\in\{-s,\dots,s\}$ — and on a null momentum it is the weight of the little group's scaling, because a rank-one momentum factors as $\varpi_{\mathrm{twz}}\bar\varpi_{\mathrm{twz}}^T$ and an object of helicity $h$ scales as $r_t^{\prime-2h}$.

**Symbols:** $\vec p$ the momentum; $\vec u_p=\vec p/|\vec p|$ the declared axis; $\vec S$ the rotation generator on the carrier; $\digamma_{\mathrm{hlc}}$ the helicity operator; $h$ the helicity eigenvalue (and, separately, Planck's constant in $\frac{1}{2\pi}$); $s$ the spin; $\tilde P_\Phi=iEe_t+\vec p$ the momentum element; $\langle\tilde Q\rangle_{\natural}$ the biquaternion norm; $\mathsf{M}_2$ the $2\times2$ matrix representation; $\varpi_{\mathrm{twz}},\bar\varpi_{\mathrm{twz}}$ the two spinor factors; $r_t^{\prime}$ the scaling; $d_{\imath},d_{\bar k}$ the spinor degrees; $\epsilon$ the symplectic form.

## The Load-Bearing Ideas

### 1. The operator, the axis, and the spectrum

The axis $\vec u_p=\vec p/|\vec p|$ is declared — a datum of the state and not a property of the algebra — and with it the helicity operator is $\digamma_{\mathrm{hlc}}=\vec u_p\cdot\vec S$, Hermitian, belonging to $\mathbb{B}_\Psi$, with the helicity the eigenvalue $\frac{1}{2\pi}h$ in units of $\frac{1}{2\pi}$.

On a carrier of spin $s$ the spectrum is $\frac{1}{2\pi}h$ with $h\in\{-s,-s+1,\dots,s\}$, the largest $h$ being the spin, because the spectrum of $\vec u\cdot\vec S$ is independent of the unit vector and its maximum is the carrier's spin. So spin is a property of the carrier and helicity a property of the state: the carrier fixes the list, the axis orders it, the state selects a member — and the list is the same at every axis, so a rotation cannot change the values available, only which of them a given state holds.

### 2. The orbital part contributes nothing

$\vec L\cdot\vec p=(\vec r\times\vec p)\cdot\vec p=0$, and in the algebra this is one line: the orbital operator is $\vec L=\mathrm{Vect}(\vec r\tilde p)$ with $\tilde p=-i\frac{1}{2\pi}\vec\nabla_\Phi$, so its projection on the momentum vanishes identically.

The orbital part occupies the central scalar slot $e_t$ and the spin part the vector slots $i\vec e_{\imath}$; the vanishing is what makes that asymmetry harmless for this one projection.

### 3. A null momentum is a zero divisor, and rank one is factorisability

A nonzero biquaternion is a zero divisor exactly when its biquaternion norm vanishes; for $\tilde P_\Phi=iEe_t+\vec p$ the norm is $-E^2+\vec p^2=-m^2$, so at $m=0$ the element is a zero divisor — the light cone of $\mathbb{B}_\Phi$ *is* the zero-divisor cone — while at $m\neq0$ it is invertible and the matrix has rank two.

At $m=0$, $\det\mathsf{M}_2(\tilde P_\Phi)=0$ with $\mathsf{M}_2\neq0$, so $\mathsf{M}_2(\tilde P_\Phi)=i(EI_2-\vec p\cdot\boldsymbol\sigma)$ has rank exactly one, and the parenthesised matrix $p_{\alpha\bar\beta}=E\delta_{\alpha\bar\beta}-(\vec p\cdot\boldsymbol\sigma)_{\alpha\bar\beta}$ is the standard Hermitian spinor-helicity matrix.

Rank one is factorisability: a nonzero $2\times2$ matrix has rank one if and only if $M=\varpi_{\mathrm{twz}}\bar\varpi_{\mathrm{twz}}^T$ for nonzero columns, unique up to scaling — so $\mathsf{M}_2(\tilde P_\Phi)=\varpi_{\mathrm{twz}}\bar\varpi_{\mathrm{twz}}^T$ with the factors in $S$ and $\bar S$, which is the spinor-helicity factorisation $p_{\alpha\bar\beta}=\varpi_{\mathrm{twz},\alpha}\bar\varpi_{\mathrm{twz},\bar\beta}$, not an analogy. For a real momentum the matrix is anti-Hermitian of the form $iuu^{\dagger}$, so the factors are conjugate up to a phase, $\bar\varpi_{\mathrm{twz}}\sim\varpi_{\mathrm{twz}}^*$; for a complexified momentum they become independent, flagged as an extension off $\mathbb{B}_\Phi$.

The two brackets $\langle ij\rangle=\varpi_{\mathrm{twz},i}^T\epsilon\varpi_{\mathrm{twz},j}=-\langle ji\rangle$ and $[ij]=\bar\varpi_{\mathrm{twz},i}^T\epsilon\bar\varpi_{\mathrm{twz},j}=-[ji]$ are the symplectic form's antisymmetry and nothing else, each the $2\times2$ determinant of two spinors in the convention $\epsilon_{12}=+1$.

### 4. Helicity is the weight of the scaling

Sending $\varpi_{\mathrm{twz}}\mapsto r_t^{\prime}\varpi_{\mathrm{twz}}$ and $\bar\varpi_{\mathrm{twz}}\mapsto r_t^{\prime-1}\bar\varpi_{\mathrm{twz}}$ leaves the momentum invariant; for a real momentum the reality condition fixes the modulus and leaves the phase, so the freedom is a $U(1)$, realised inside the algebra as the rotation about $\vec p$.

An object of helicity $h$ scales as $r_t^{\prime-2h}$, so a monomial of $\varpi$-degree $d_{\imath}$ and $\bar\varpi$-degree $d_{\bar k}$ in a particle of definite helicity has $h=\frac12(d_{\bar k}-d_{\imath})$. The spinor has $d_{\imath}=+1$ and hence $h=-\frac12$, its conjugate $h=+\frac12$: the fundamental carrier is the object of weight $\pm\frac12$, which is the operator's own statement at the momentum axis.

Two qualifications stay explicit: the full little group of a massless particle is $ISO(2)$ and not $U(1)$, and only the compact part acts nontrivially on finite-helicity states — that is the part the factorisation exhibits.

### 5. The massless limit is singular, though the operator is not

For $m\neq0$ the matrix is invertible and of rank two, so there is no one-term factorisation: the massive field needs two terms, $p_{\alpha\bar\beta}=\varpi_{\mathrm{twz},\alpha}\bar\varpi_{\mathrm{twz},\bar\beta}+\mu_\alpha\bar\mu_{\bar\beta}$, one per physical polarization, and the little group is $SU(2)$ rather than $U(1)$. The defect measures the discontinuity: $\tilde P_\Phi^2=2iE\tilde P_\Phi+m^2e_t$, so the zero-divisor relation $\tilde P_\Phi^2=2P_t\tilde P_\Phi$ holds only at $m=0$ and the departure is additive of order $m^2$.

Three things fail to be continuous — the rank drops from two to one, the factorisation from two terms to one, and the little group from $SU(2)$ to $U(1)$ — while the operator is continuous through the limit: it never divides by the mass, and $\digamma_{\mathrm{hlc}}=\vec u_p\cdot\vec S$ is defined at every $m$. What fails is not the operator but the identification of its values with a little-group weight.

### 6. Chirality is not helicity

The value is the eigenvalue of $\xi=-iR_{\mathrm{axf},\vec e_z}$, a pure right multiplier carrying one eigenspace to minus itself and the other to plus itself — a slot, not a central sign. Helicity is the eigenvalue of $\digamma_{\mathrm{hlc}}$, a projection on the momentum, fixed by the little group and dependent on it.

So they differ in kind: chirality is a fixed side, the same in every frame and for every momentum; helicity needs a momentum to exist. At $m=0$ the two labels agree on a positive-energy state, because the little group is then the $U(1)$ that the chiral basis operator also defines; at $m\neq0$ they part, the mass being the pair that exchanges the two chiral parts, central in coefficient and odd under the basis operator. Helicity is conserved because $\vec J\cdot\vec u_p$ has both factors conserved by free motion, and chirality is not, because the mass term flips it.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the declared axis is the momentum's own direction in the massless case, and the displayed projection is the helicity weight. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the momentum is the ray $\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ up to the energy, so the projector's index is the sign of the direction; the two helicities are the two values printed on that one ray. The identity is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the equation is printed; the mass is the off-diagonal entry.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. Helicity is the projection $\digamma_{\mathrm{hlc}}=\vec u_p\cdot\vec S$ on a declared momentum axis, with spectrum $\frac{1}{2\pi}h$ for $h$ from $-s$ to $s$, so the carrier fixes the list and the state selects a member.
2. The orbital part contributes nothing, $\vec L\cdot\vec p=0$, because the orbital operator's projection on the momentum vanishes identically in the algebra.
3. At $m=0$ the momentum is a zero divisor of rank one and therefore factorises as $\varpi\bar\varpi^T$, which is the spinor-helicity construction rather than an analogy, with the brackets being the symplectic form's antisymmetry.
4. The little group's scaling $r_t^{\prime}$ gives helicity as a weight, $h=\frac12(d_{\bar k}-d_{\imath})$, so the fundamental spinor has $h=-\frac12$ and its conjugate $+\frac12$.
5. The limit $m\to0$ is singular in rank, factorisation and little group — the defect being the additive $m^2e_t$ in $\tilde P_\Phi^2=2iE\tilde P_\Phi+m^2e_t$ — while the operator itself is continuous, and chirality differs from helicity in being a fixed slot rather than a projection.

## One-Sentence Version

Helicity is one object on two levels — the spin projected on a declared momentum axis, and the weight of the $U(1)$ scaling of a factorised null momentum — and the algebra supplies the factorisation, the pairing and the weight while the singular massless limit is where the two readings coincide.

## What This Simplification Omits

- The introduction's three-way division into standard, algebraic and transcribed statements, the discussion of the two letter collisions, the treatment of the higher carriers (adjoint and symmetric square), the reversal-rotation-boost section, the little-group invariance section in full, the spinor-calculus remarks, the "what the algebra supplies" ledger, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the declared axis and the operator with its spectrum and the carrier/state distinction; the orbital vanishing with the slot asymmetry; the zero-divisor criterion and the rank-one matrix; the factorisation lemma with uniqueness up to scaling and the reality condition; both brackets and the $+1$ convention; the scaling invariance, the $U(1)$ and the rotor remark; the weight formula with both spinor degrees; the $ISO(2)$ qualification; the two-term massive factorisation and $SU(2)$; the defect identity with its $m^2$ order; the three discontinuities and the operator's continuity; and the chirality-versus-helicity contrast with the $m=0$ coincidence and the conservation argument.

