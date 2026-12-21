# __Von Neumann Entropy and the Biquaternion Norm (simplified)__

----> <a href="../articles_physics/von-neumann-entropy-and-the-biquaternion-norm.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On the framework's state space the von Neumann entropy is a function of the biquaternion norm alone, $S(\tilde Ϛ_\Psi)=H(\langle\tilde Ϛ_\Psi\rangle_{\natural})$ with $H(N)=h(\frac{1+\sqrt{1-4N}}{2})$ and $h(p)=-p\log p-(1-p)\log(1-p)$; equivalently it is a function of the single scalar by which the state fails to be idempotent.

**Symbols:** $\tilde Ϛ_\Psi=\frac12(e_t+i\vec s_\Psi)$ the state with Bloch vector $\vec s_\Psi=r_1\vec e_x+r_2\vec e_y+r_3\vec e_z$, real $r_{\imath}$; $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_{\imath} Q_{\imath}^{2}$ the biquaternion norm; $N=\langle\tilde Ϛ_\Psi\rangle_{\natural}$; $P$ the purity; $\eta_\pm=\frac12(1\pm\lvert\vec s_\Psi\rvert)$ the spectrum; $\tilde\Pi_{\mathrm{id},++}(\vec u)=\frac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\frac12(e_t- i\vec u)$ the idempotents; $M(\cdot)$ the matrix image; $\rho_{\mathrm{B}}$ the Bloch radius; $\tilde U$ a $*$-unitary rotor.

## The Load-Bearing Ideas

### 1. Mixedness is the biquaternion norm, and purity is affine in it

Squaring the state, $\tilde Ϛ_\Psi^{2}=\frac14((1+\lvert\vec s_\Psi\rvert^{2})e_t+2i\vec s_\Psi)$, so the purity is $P=2\langle\tilde Ϛ_\Psi,\tilde Ϛ_\Psi\rangle_{*}=2\mathrm{Sc}(\tilde Ϛ_\Psi^{2})=\frac12(1+\lvert\vec s_\Psi\rvert^{2})$, and $\tilde Ϛ_\Psi^{2}-\tilde Ϛ_\Psi=\frac14(\lvert\vec s_\Psi\rvert^{2}-1)e_t$: the state is idempotent exactly when $\lvert\vec s_\Psi\rvert=1$. On $\mathbb{B}_\Psi$ the norm is $\langle\tilde H_\Psi\rangle_{\natural}=h_t^{2}-\lvert\vec h_\Psi\rvert^{2}$ with inertia $(1,3)$, equal to $\det M(\tilde H_\Psi)$, so a Hermitian element is positive semidefinite precisely when its scalar part and its norm are both non-negative. For a state $\langle\tilde Ϛ_\Psi\rangle_{\natural}=\frac14(1-\lvert\vec s_\Psi\rvert^{2})e_t$, a central scalar, giving the three readings: $N\ge0$ is positivity with equality on the pure states; $\tilde Ϛ_\Psi^{2}-\tilde Ϛ_\Psi=-Ne_t$, so the deviation from idempotency is minus the biquaternion norm; and $P=1-2N$. On the normalised hyperplane $N$ runs from $0$ on the pure states to $\frac14$ at the maximally mixed state.

### 2. The spectrum depends on the state only through $\lvert\vec s_\Psi\rvert$

The spectral decomposition is $\tilde Ϛ_\Psi=\eta_+\tilde\Pi_{\mathrm{id},++}(\vec u_s)+\eta_-\tilde\Pi_{\mathrm{id},--}(\vec u_s)$ with $\vec u_s=\vec s_\Psi/\lvert\vec s_\Psi\rvert$ and $\eta_\pm=\frac12(1\pm\lvert\vec s_\Psi\rvert)$; the two idempotents are Hermitian, orthogonal and sum to $e_t$. Hence $S=-\eta_+\log\eta_+-\eta_-\log\eta_-=h(\eta_+)$, and since $\lvert\vec s_\Psi\rvert=\sqrt{1-4N}$ on the normalised hyperplane, $S=H(N)$ depends on the state only through $N$. At the ends: $H(0)=h(1)=0$ and $H(\frac14)=h(\frac12)=\log2$. The derivative $\frac{dS}{dN}=-\frac{1}{\sqrt{1-4N}}\log\frac{1-\sqrt{1-4N}}{1+\sqrt{1-4N}}$ is positive; it diverges to $+\infty$ as $N\to0$, so the entropy leaves the zero-divisor cone with infinite slope, and it tends to the finite value $2$ as $N\to\frac14$.

### 3. The standard formula transcribes with twice the scalar part

On the interior of the Bloch ball the state has full rank and $\log\tilde Ϛ_\Psi=\log\eta_+\tilde\Pi_{\mathrm{id},++}(\vec u_s)+\log\eta_-\tilde\Pi_{\mathrm{id},--}(\vec u_s)$ lies in $\mathbb{B}_\Psi$; multiplying by $\tilde Ϛ_\Psi$ and taking the scalar part gives $-2\mathrm{Sc}(\tilde Ϛ_\Psi\log\tilde Ϛ_\Psi)=S$, because the idempotents are orthogonal and each has scalar part $\frac12$. This is the ordinary matrix formula with the trace replaced by twice the scalar part, using only the normalisation and the spectral decomposition; the convention $0\log0=0$ assigns the pure states entropy zero as a limit.

### 4. The bounds, monotonicity, concavity and invariance

$0\le S\le\log2$, with $S=0$ exactly on the pure states — the zero divisors of the norm — and $S=\log2$ exactly at the maximally mixed state, the unique maximizer; the upper bound is $\log\dim_{\mathbb{C}}S=\log2$. Radial contraction toward the centre, $\vec s_\Psi\mapsto(1-p)\vec s_\Psi$ with $0\le p\le1$, which is depolarization, strictly increases the entropy. The entropy is concave, $S(t\tilde Ϛ_{\Psi,1}+(1-t)\tilde Ϛ_{\Psi,2})\ge tS(\tilde Ϛ_{\Psi,1})+(1-t)S(\tilde Ϛ_{\Psi,2})$, which in the norm description is the concavity of $H\circ N$ along convex combinations — and because $\langle\cdot\rangle_{\natural}$ is quadratic and not affine, the concavity is not automatic. Rotor conjugation $\tilde Ϛ_\Psi\mapsto\tilde U\tilde Ϛ_\Psi\tilde U^{*}$ with $\tilde U\tilde U^{*}=e_t$ rotates the Bloch vector without changing its length, hence preserves $N$ and $S$.

## What the Article Does Not Claim

It does not derive the Shannon function $h$: the functional form is a theorem of information theory, imported as standard. It does not extend "entropy is a function of the biquaternion norm" beyond the qubit — for larger systems the norm is not a single real number and the argument fails. It does not give the entropy of a reduced state of a composite system except through reduction over one factor, which is additional structure on $\mathbb{B}\otimes\mathbb{B}$. It does not supply data-processing inequalities, monotonicity under channels, or strong subadditivity. And it predicts nothing new: the entropy is the standard entropy transcribed, its value structural.

## Five-Sentence Summary

1. The deviation of a state from idempotency equals minus the biquaternion norm, and purity is affine in it.
2. The spectrum depends on the state only through $\lvert\vec s_\Psi\rvert=\sqrt{1-4N}$.
3. The entropy is therefore $H(N)=h(\frac{1+\sqrt{1-4N}}{2})$, with the standard matrix formula transcribed using twice the scalar part.
4. It is bounded by $0$ and $\log2$, increases under depolarization, is concave, and is invariant under rotor conjugation.
5. None of this extends beyond the qubit, and none of it is derived from the algebra alone.

## One-Sentence Version

The qubit's von Neumann entropy is a monotone function of the biquaternion norm alone, equal to $H(N)=h(\frac{1+\sqrt{1-4N}}{2})$, and that is a transcription of standard information theory rather than a derivation from the algebra.

## What This Simplification Omits

- The comparison paragraph with the standard trace formula in full; the open questions on relative entropy and the many-qubit case; the notation table and further reading.

Kept: the claim; the symbol list; the squaring identities and the three readings of the norm; the spectrum and the entropy with both end values and the derivative's limits; the transcribe-with-twice-the-scalar-part derivation and the $0\log0$ convention; the bounds, depolarization, concavity and invariance; and every "does not claim".

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
