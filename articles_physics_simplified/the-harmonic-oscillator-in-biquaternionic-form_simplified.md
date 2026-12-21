# __The Harmonic Oscillator in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-harmonic-oscillator-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The claim that the complexification defining $\mathbb{B}$ makes the material sector $\mathbb{B}_{\Phi}$ and the informational sector $\mathbb{B}_{\Psi}$ behave as two oscillators is not realised: both of a mode's quadratures are observables in $\mathbb{B}_{\Psi}$, and the canonical relation $[\tilde H_{\Psi,1},\tilde H_{\Psi,2}]=i\frac{1}{2\pi}e_t$ has no solution in $\mathbb{B}_{\Psi}$ — what the algebra does carry is the two-level truncation, together with a structural account of where the sectors genuinely enter.

**Symbols:** $a_{\mathrm{fop}}$, $a_{\mathrm{fop}}^{\dagger}$ the ladder operators; $\tilde Q_1=\frac{a+a^{\dagger}}{\sqrt2}$, $\tilde Q_2=\frac{a-a^{\dagger}}{i\sqrt2}$ the Hermitian quadratures; $\tilde H_{\Psi,\mathrm{ham}}$ the energy; $\tilde Q_{\mathrm{osc},1}$, $\tilde Q_{\mathrm{osc},2}$ the squeeze generators; $\tilde Q_{\mathrm{osc},3}=a^{\dagger}a+\frac12$ the number; $h_{t}$, $\vec h_\Psi$ the scalar and vector parts; $\theta_{\mathrm{rap}}$ the rapidity; $i$ the central scalar imaginary.

## The Load-Bearing Ideas

### 1. The two sectors are not the two quadratures

Every $\tilde Q\in\mathbb{B}$ decomposes uniquely as $\tilde Q=\tilde Q_H+\tilde Q_X$ with $\tilde Q_H=\frac12(\tilde Q+\tilde Q^{*})\in\mathbb{B}_{\Psi}$ and $\tilde Q_X=\frac12(\tilde Q-\tilde Q^{*})\in\mathbb{B}_{\Phi}$: the Hermitian/anti-Hermitian split, which is also what multiplication by $i$ performs, since $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$. A mode's two real degrees of freedom are its two quadratures, and both are observables, hence both in $\mathbb{B}_{\Psi}$; the $\mathbb{B}_{\Phi}$ partner of a quadrature is $i$ times it, a generator rather than a second observable. So the sectors are not two oscillators but the Hermitian and anti-Hermitian parts of one complex operator.

### 2. The canonical relation cannot live in $\mathbb{B}_{\Psi}$

Writing $\tilde H_{\Psi,1}=h_{t,1}e_t+i\vec h_{\Psi,1}$ and $\tilde H_{\Psi,2}=h_{t,2}e_t+i\vec h_{\Psi,2}$, the cross products cancel in the scalar part and the commutator is $[\tilde H_{\Psi,1},\tilde H_{\Psi,2}]=-2\vec h_{\Psi,1}\times\vec h_{\Psi,2}$: a real pure quaternion, so $\mathrm{Sc}[\tilde H_{\Psi,1},\tilde H_{\Psi,2}]=0$ identically. The commutator of two observables lies in $\mathrm{span}(\vec e_x,\vec e_y,\vec e_z)$, the spacelike part of the material sector, and never reaches the scalar direction. The canonical relation demands exactly that direction, $[\tilde H_{\Psi,1},\tilde H_{\Psi,2}]=i\frac{1}{2\pi}e_t$ with $\mathrm{Sc}(i\frac{1}{2\pi}e_t)=i\frac{1}{2\pi}\ne0$, so it can hold only if $h=0$: there is no Heisenberg pair in $\mathbb{B}_{\Psi}$. The obstruction is structural: the bracket of two observables is spacelike, and observables generate the space-like directions of $\mathbb{B}_{\Phi}$, never its time-like one. Checked on independent cases: for $\tilde H_{\Psi,1}=i\vec e_x$, $\tilde H_{\Psi,2}=i\vec e_y$ the commutator is $-2\vec e_z$.

### 3. What fits is the two-level truncation, and its failures are diagnostic

$\mathbb{B}\cong M_2(\mathbb{C})$ is finite-dimensional while a mode is not, so no full oscillator is represented; the part that is, is the truncation to the two lowest levels, written at the mode's own axis $\vec u_{\mathrm r}$ with an ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ ($\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$, supplied by the state and not by the algebra): with $\vec\Pi_{\mathrm{nil},+-}=\lvert0\rangle\langle1\rvert=\frac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2})$, $\vec\Pi_{\mathrm{nil},-+}=\lvert1\rangle\langle0\rvert=\frac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ and $\tilde\Pi_{\mathrm{id},--}=\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\lvert1\rangle_{*}\langle1\rvert=\frac12(e_t-i\vec u_{\mathrm r})$ (the worked example $\vec u_{\mathrm r}=\vec e_z$ gives $\frac12(e_t-i\vec e_z)$) — exactly the two-state system. The truncation is not faithful, and the failures say why: $[\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}]=\sigma_3=i\vec e_z\ne e_t$, so the canonical relation fails by boundary terms; the number operator is an idempotent, not an operator with integer spectrum; and the squeeze generator $\vec\Pi_{\mathrm{nil},+-}^{\dagger2}-\vec\Pi_{\mathrm{nil},+-}^{2}=0$ vanishes identically, because a two-level truncation cannot represent a two-photon process. Squeezing, the operation that most clearly distinguishes an oscillator from a two-state system, is therefore invisible in the truncation.

### 4. Raising and lowering straddle the sectors

The truncation ladders split as $\vec\Pi_{\mathrm{nil},+-}=\frac12i\vec u_{\mathrm r1}-\frac12\vec u_{\mathrm r2}$ and $\vec\Pi_{\mathrm{nil},-+}=\frac12i\vec u_{\mathrm r1}+\frac12\vec u_{\mathrm r2}$: each is one $\mathbb{B}_{\Psi}$ element plus one $\mathbb{B}_{\Phi}$ element of equal magnitude, and conjugation flips the sign of the $\mathbb{B}_{\Phi}$ part while leaving the $\mathbb{B}_{\Psi}$ part fixed. That is the correct survival of raising and lowering: the operators that climb the spectrum are exactly the elements that straddle the two sectors. They are also nilpotent and null, $\vec\Pi_{\mathrm{nil},+-}^{2}=0$ and $\langle\vec\Pi_{\mathrm{nil},+-}\rangle_\natural=0$.

### 5. The phase is the sector exchange and squeezing is a boost

In the truncation $[\tilde\Pi_{\mathrm{id},--},\vec\Pi_{\mathrm{nil},+-}]=-\vec\Pi_{\mathrm{nil},+-}$, so the number operator generates the phase: $\exp(-i\theta_{\mathrm{cen}})$ rotates the $\mathbb{B}_{\Psi}$ quadrature $\tilde Q_1$ into the $\mathbb{B}_{\Phi}$ content of the amplitude and back — the oscillator's phase is literally the rotation that mixes the two sectors. Squeezing is the other structural entry: with quadratures $\tilde Q_1\mapsto\tilde Q_1\cosh r-\tilde Q_2\sinh r$ and $\tilde Q_2\mapsto\tilde Q_2\cosh r-\tilde Q_1\sinh r$, the boost of $\mathbb{B}_{\Phi}$ acts as $r'_{t,2}=\cosh\theta_{\mathrm{rap}}r'_t-\sinh\theta_{\mathrm{rap}}x$, $x_2=\cosh\theta_{\mathrm{rap}}x-\sinh\theta_{\mathrm{rap}}r'_t$, so the null combinations scale as $r'_t\pm x\mapsto\exp(\mp\theta_{\mathrm{rap}})(r'_t\pm x)$. Identifying the oscillator's phase plane with the $(r'_t,x)$ plane by $\tilde Q_1\pm\tilde Q_2\leftrightarrow r'_t\pm x$ makes each squeeze a boost, and at the group level $Sp(2,\mathbb{R})\cong SU(1,1)$, the subgroup of $SL(2,\mathbb{C})$ fixing a space-like direction. Two cautions: the boost acts on $\mathbb{B}_{\Phi}$ while the quadratures are observables in $\mathbb{B}_{\Psi}$, and the osculating identification is by the phase plane and not by the sectors. The $su(1,1)$ itself closes as $[\tilde Q_{\mathrm{osc},1},\tilde Q_{\mathrm{osc},2}]=2i\tilde Q_{\mathrm{osc},3}$, its generators in $\mathbb{B}_{\Psi}$ and its brackets in $\mathbb{B}_{\Phi}$.

## Five-Sentence Summary

1. The two sectors are the Hermitian and anti-Hermitian parts of one operator, not two oscillators.
2. The commutator of two observables is a real spacelike vector with no scalar part, so the canonical relation has no solution in $\mathbb{B}_{\Psi}$.
3. The algebra carries only the two-level truncation, whose commutator is $i\vec u_{\mathrm r}$, at the mode's declared axis, and whose squeeze generator vanishes.
4. Ladder operators straddle the sectors with equal magnitudes and are nilpotent.
5. The phase is the sector exchange generated by $ie_t$, and squeezing is a boost of the spacelike stabilizer.

## One-Sentence Version

The biquaternionic oscillator is a two-level truncation plus a structural account of the sectors, not two oscillators in two sectors.

## What This Simplification Omits

- The oscillator algebra's setup with the $su(1,1)$ generators in full; the check cases of the commutator formula; the dynamical reading of the phase; the group-theoretic asides; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the sector claim and its refutation; the commutator obstruction with the boxed scalar-part identity; the truncation with its three diagnostic failures; the straddling ladders; and the phase and squeeze readings.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
