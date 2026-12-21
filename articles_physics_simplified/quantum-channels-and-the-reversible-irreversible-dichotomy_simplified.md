# __Quantum Channels and the Reversible/Irreversible Dichotomy (simplified)__

----> <a href="../articles_physics/quantum-channels-and-the-reversible-irreversible-dichotomy.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A completely positive, trace-preserving map on $\mathbb{B}\cong M_2(\mathbb{C})$ is reversible if and only if its Kraus rank is one, and then it is conjugation by a $*$-unitary biquaternion, $\tilde Ϛ_\Psi\mapsto\tilde Q\tilde Ϛ_\Psi\tilde Q^{*}$ with $\tilde Q\tilde Q^{*}=e_t$; every other channel — Kraus rank at least two — is irreversible.

**Symbols:** $\tilde Ϛ_\Psi=\frac12(e_t+i\vec s_\Psi)$ a state with $\vec s_\Psi\in\mathbb{R}^{3}$, positive if and only if $\lvert\vec s_\Psi\rvert\le1$; $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ an observable; $\langle\tilde Ϛ_\Psi,\tilde H_\Psi\rangle_{*}=\mathrm{Sc}(\tilde Ϛ_\Psi\tilde H_\Psi^{*})=\frac12(h_t+\vec s_\Psi\cdot\vec h_\Psi)$ the Hermitian (Born) pairing; $\Xi$ a state map; $\tilde M_{\mathrm{kraus},l}$ its Kraus operators; $\tilde Q$ a $*$-unitary; $\theta_{\mathrm{evo}}$ the evolution angle; $r'_t$ the time parameter; $h$ and $c$ the constants in the Schrödinger equation; $\tilde u_\Psi=\vec h_\Psi/\lvert\vec h_\Psi\rvert$; $M,\vec t$ the affine Bloch map; $p,\gamma$ channel parameters; $\Gamma$ a rate.

## The Load-Bearing Ideas

### 1. Maps, positivity, the Kraus form and the Cartan factor

A state map must be positive and, to remain physical when the system is entangled with an unobserved environment, completely positive; the Choi–Kraus theorem says $\Xi$ is completely positive if and only if the boxed form $\Xi(\tilde Q)=\sum_l\tilde M_{\mathrm{kraus},l}\tilde Q\tilde M_{\mathrm{kraus},l}^{*}$ holds, and trace preserving if and only if $\sum_l\tilde M_{\mathrm{kraus},l}^{*}\tilde M_{\mathrm{kraus},l}=e_t$ — a completely positive trace-preserving map is a quantum channel. Each Kraus operator has its own generalized polar decomposition $\tilde M_{\mathrm{kraus},l}=\tilde H_{\Psi,\mathrm{pos},l}\tilde U_{\mathrm{p},l}$ with $\tilde H_{\Psi,\mathrm{pos},l}=\sqrt{\tilde M_{\mathrm{kraus},l}\tilde M_{\mathrm{kraus},l}^{*}}$ positive semidefinite and $\tilde U_{\mathrm{p},l}$ a partial isometry; for a single Kraus operator trace preservation forces $\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}=e_t$, hence invertibility, while a single term of a multi-term channel need not be trace preserving and may carry a proper partial isometry.

### 2. The reversible case: conjugation by a $*$-unitary

The simplest channel is $\Xi_{\tilde Q}(\tilde Ϛ_\Psi)=\tilde Q\tilde Ϛ_\Psi\tilde Q^{*}$ with $\tilde Q\tilde Q^{*}=e_t$, a one-term channel that maps states to states; such $\tilde Q$ form the group $\mathrm{U}(2)$, and the condition is to be distinguished from the biquaternion-norm condition of unitarity. Continuous evolution is the one-parameter subgroup $\tilde Q(r'_t)=\exp(-2\pi i\tilde H_{\Psi,\mathrm{ham}} r'_t/(1))=\exp(-i\theta_{\mathrm{evo}})(\cos(2\pi\lvert\vec h_\Psi\rvert r'_t/(1))e_t+\sin(2\pi\lvert\vec h_\Psi\rvert r'_t/(1))\vec u_\Psi)$, the trigonometric form following from $\vec u_\Psi^{2}=-e_t$, with $\tilde Q(r'_t+s)=\tilde Q(r'_t)\tilde Q(s)$. The generator $(-i\tilde H_{\Psi,\mathrm{ham}})$ lies in the complementary subspace $\mathbb{B}_\Phi$; the scalar part $h_te_t$ generates the central phase, while the vector part lies in $\mathbb{B}_H$ and conjugates as an ordinary spatial rotation of the Bloch sphere, the $SU(2)$ subgroup of $\mathrm{U}(2)$. Every $*$-unitary channel is invertible, with $\Xi_{\tilde Q}^{-1}=\Xi_{\tilde Q^{*}}=\Xi_{\tilde Q(-r'_t)}$; and conversely a channel has a completely positive trace-preserving inverse if and only if it is of this form, so boxed: reversible $\Leftrightarrow$ Kraus rank one $\Leftrightarrow$ $\Xi=\Xi_{\tilde Q}$ for a $*$-unitary $\tilde Q$. The kernel of $\tilde Q\mapsto\Xi_{\tilde Q}$ is the central $*$-unitary circle $\mathrm{U}(1)$, so unitaries differing by a global phase give the same channel; the exponential is moreover onto the whole group of invertibles, $\exp:\mathbb{B}\to\mathbb{B}^{\times}$, with logarithms differing by the parity-matched lattice $\pi i m\,e_t+\pi n\vec U$ with $m\equiv n\pmod 2$.

### 3. The irreversible case: sums, dilation, contraction, Lindblad

A general channel is a sum of conjugations with $\sum_l\tilde M_{\mathrm{kraus},l}^{*}\tilde M_{\mathrm{kraus},l}=e_t$, the Kraus operators describing interaction with an unobserved environment, made precise by the boxed Stinespring dilation $\Xi(\tilde Ϛ_\Psi)=2\mathrm{Sc}_E(\tilde V_\Phi\tilde Ϛ_\Psi\tilde V_\Phi^{*})$ for an isometry $\tilde V_\Phi$ into system tensor environment. Geometrically a qubit channel is affine, $\vec s_\Psi\mapsto M\vec s_\Psi+\vec t$: the $*$-unitary ones are rotations $M\in SO(3)$ with $\vec t=0$; unital channels have $\vec t=0$ and contract toward the centre, the depolarizing channel $\mathcal E_p(\tilde Ϛ_\Psi)=(1-p)\tilde Ϛ_\Psi+pe_t/2$ acting as $\vec s_\Psi\mapsto(1-p)\vec s_\Psi$ with Kraus operators $\{\sqrt{1-\frac{3p}{4}}e_t,\sqrt{\frac p4}i\vec e_x,\sqrt{\frac p4}i\vec e_y,\sqrt{\frac p4}i\vec e_z\}$ for $0\le p\le1$; non-unital ones have $\vec t\ne0$, the amplitude-damping channel acting as $(s_x,s_y,s_z)\mapsto(\sqrt{1-\gamma}s_x,\sqrt{1-\gamma}s_y,\gamma+(1-\gamma)s_z)$ with $0\le\gamma\le1$, contractive for $\gamma>0$ and the identity only at $\gamma=0$. Infinitesimally, the boxed Lindblad equation $\frac{d\tilde Ϛ_\Psi}{dr'_t}=-2\pi i[H,\tilde Ϛ_\Psi]+\sum_k(\tilde M_{\mathrm{kraus},k}\tilde Ϛ_\Psi\tilde M_{\mathrm{kraus},k}^{*}-\frac12\{\tilde M_{\mathrm{kraus},k}^{*}\tilde M_{\mathrm{kraus},k},\tilde Ϛ_\Psi\})$ separates the two terms along the reversible/irreversible split, the Hamiltonian commutator against the jump operators.

### 4. The dichotomy is within the maps, not between the subspaces

| Feature | Reversible | Irreversible |
| --- | --- | --- |
| Kraus rank | one | at least two |
| Form | $\tilde Q\tilde Ϛ_\Psi\tilde Q^{*}$, $\tilde Q\tilde Q^{*}=e_t$ | $\sum_l\tilde M_{\mathrm{kraus},l}\tilde Ϛ_\Psi\tilde M_{\mathrm{kraus},l}^{*}$ |
| Purity | preserved | generally lost |
| Bloch map | rotation $M\in SO(3)$, $\vec t=0$ | $M\vec s_\Psi+\vec t$ inside the ball |
| Generator | derivation $-2\pi i[\tilde H_{\Psi,\mathrm{ham}},\cdot]$ | plus jump terms |

States and observables live in $\mathbb{B}_\Psi$; reversible processes are the inner automorphisms by $\mathrm{U}(2)$ elements, exactly the Kraus-rank-one channels, preserving purity; irreversible ones are the remaining channels, whose Kraus operators are arbitrary elements of $\mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$. So the dichotomy is a dichotomy within the set of maps on $\mathbb{B}$, and the two subspaces appear asymmetrically: $\mathbb{B}_\Psi$ is the arena holding states and observables, while reversibility is generated from $\mathbb{B}_\Phi$.

### 5. What the reformulation does and does not do

The framework provides an algebraic home for the standard theory of quantum operations: complete positivity is a property of maps on $\mathbb{B}\cong M_2(\mathbb{C})$, preservation of the scalar part is the statement that the dual fixes $e_t$, and the Kraus operators are elements of the matrix algebra. It does not explain why a given physical process is irreversible, does not derive the environment a channel reduces over, and does not resolve the measurement problem: the reformulation changes the vocabulary of the dichotomy, not its physics. The mathematics is standard quantum information theory transcribed into biquaternion notation, and no result depends on the physical hypothesis that $\mathbb{B}_\Psi$ is a distinct sector. The dichotomy must also be kept apart from other two-class splits of the framework.

## What the Article Does Not Claim

The framework does not claim to explain irreversibility, to derive the environment, or to solve the selection problem — why one outcome rather than another. The reader should not confuse the Kraus-rank cut with splits between subspaces; the article states explicitly that the dichotomy is not a dichotomy between the two subspaces. And the Stinespring environment is formal, with no dynamics supplied for it.

## Five-Sentence Summary

1. Every channel is a sum of Kraus conjugations, completely positive and trace preserving by the stated normalisation.
2. Conjugation by a $*$-unitary is invertible and is exactly the Kraus-rank-one case.
3. Generators of reversible evolution lie in $\mathbb{B}_\Phi$ and act as rotations of the Bloch sphere.
4. General channels contract the Bloch ball and satisfy the Lindblad equation with jump terms.
5. The dichotomy is a Kraus-rank split within the maps, not a split between the two subspaces.

## One-Sentence Version

Reversibility is exactly Kraus rank one, i.e. conjugation by a $*$-unitary biquaternion, and everything of higher rank is irreversible.

## What This Simplification Omits

- The detailed discussion of linearity and complete positivity as such; the dephasing section (treated in its own article); the comparison with other two-class splits; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the Kraus theorem and Cartan factor; the reversible case with the group, the trigonometric evolution, the generator's subspace and the U(1) kernel; the irreversible case with Stinespring dilation, both canonical channel types with their formulas, and Lindblad; the five-row dichotomy table and the asymmetry; all disclaimers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
