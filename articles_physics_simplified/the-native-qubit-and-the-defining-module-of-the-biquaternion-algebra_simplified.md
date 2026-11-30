# __The Native Qubit and the Defining Module of the Biquaternion Algebra (simplified)__

----> <a href="../articles_physics/the-native-qubit-and-the-defining-module-of-the-biquaternion-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The framework's qubit is the defining module $S=\mathbb{C}^{2}$ of $\mathbb{B}\cong M_2(\mathbb{C})$ — the unique simple left module on which the algebra acts faithfully — so the two-dimensional carrier is forced by the algebra, not chosen; and the article does not claim that the algebra predicts a two-state system, nor that it excludes systems of other dimension.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with units $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_\imath^{2}=-e_t$ and central $i$; $^{*}$ the Hermitian involution; $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with $M(\tilde Q)$ its matrix image; $\mathbb{B}_\Psi$, $\mathbb{B}_\Phi$ the Hermitian and anti-Hermitian subspaces; $S$ the module with $|u\rangle=(u_x,u_y)^{\mathsf T}$; $\tilde\Pi_{\mathrm{id},1,2}(\vec u)=\frac12(e_t\pm i\vec u)$ the idempotents; $\tilde Ϛ_\Psi=\frac12(e_t+i\vec s_\Psi)$ a state with Bloch vector $\vec s_\Psi$; $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$ the biquaternion norm; $\mathrm{Det}(\mathbf c)=c_{00}c_{11}-c_{01}c_{10}$ the hyperdeterminant.

## The Load-Bearing Ideas

### 1. The matrix representative is fixed

$\mathbb{B}\cong M_2(\mathbb{C})$ with $e_t\mapsto I_2$, $\vec e_x\mapsto-i\sigma_1$, $\vec e_y\mapsto-i\sigma_2$, $\vec e_z\mapsto-i\sigma_3$ and $i\mapsto iI_2$; the Hermitian basis $\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$ maps to $\{I_2,\sigma_1,\sigma_2,\sigma_3\}$, and $^{*}$ maps to the Hermitian conjugate. In components, $M(\tilde Q)$ has entries $Q_t-iQ_3$ and $-iQ_1-Q_y$ in the first row and $-iQ_1+Q_y$ and $Q_t+iQ_3$ in the second, so a Hermitian $\tilde H_\Psi=h_te_t+i(h'_x\vec e_x+h'_y\vec e_y+h'_z\vec e_z)$ maps to $h_tI_2+h'_x\sigma_1+h'_y\sigma_2+h'_z\sigma_3$ — the ordinary Hermitian operator of a two-level system. That a finite-dimensional simple complex algebra is a full matrix algebra over its unique simple module is Wedderburn's theorem for $\mathbb{C}$.

### 2. Simplicity and uniqueness are the content of "native"

$S=\mathbb{C}^{2}$ with $\rho_S(\tilde Q)\lvert u\rangle=M(\tilde Q)\lvert u\rangle$ is a left $\mathbb{B}$-module whose elements are the state vectors. It is simple: if $\lvert u\rangle\ne0$, the operators $\lvert w\rangle\langle u\rvert$ realized in $\mathbb{B}$ carry $\lvert u\rangle$ to any prescribed $\lvert w\rangle$, so every nonzero vector generates $S$. And it is unique: every simple left $\mathbb{B}$-module is isomorphic to $S$, since for $M_n(\mathbb{C})$ the simple left module is the column space. The algebra does not select a two-dimensional Hilbert space from candidates; it has exactly one irreducible representation. The left regular module adds a second fact: $\mathbb{B}\cong S\oplus S$ as left modules, the two minimal left ideals spanned by the two columns — the algebraic origin of the framework's two-component structure.

### 3. Pure states are rays, and the Born rule is a pairing

For a unit $\lvert u\rangle$, $\lvert u\rangle\langle u\rvert$ is an idempotent of $\mathbb{B}_\Psi$ with trace one, and every positive normalised idempotent is a rank-one projector onto a ray; since two unit vectors give the same projector exactly when they differ by a phase, $\{\text{rays of }S\}\leftrightarrow\{\text{rank-one idempotents of }\mathbb{B}_\Psi\}$ is a bijection. In algebra terms the pure states are $\tilde\Pi_{\mathrm{id},1,2}(\vec u)=\frac12(e_t\pm i\vec u)$ with $\vec u$ a unit real vector, the two antipodal idempotents of the direction. A general state is $\tilde Ϛ_\Psi=\frac12(e_t+i\vec s_\Psi)$, positive exactly when $\lvert\vec s_\Psi\rvert\le1$, with matrix $\frac12(I_2+\vec s_\Psi\cdot\boldsymbol\sigma)$. The Hermitian form is $\langle\tilde Ϛ_\Psi,\tilde H_\Psi\rangle_{*}=\mathrm{Sc}(\tilde Ϛ_\Psi\tilde H_\Psi^{*})$, and on a pure state $\langle\tilde\Pi_{\mathrm{id}},\tilde H_\Psi\rangle_{*}/\langle\tilde\Pi_{\mathrm{id}},e_t\rangle_{*}=\langle u\lvert H\rvert u\rangle$, the module inner product — the Born rule is a module pairing. Mixed states are convex combinations $\tilde Ϛ_\Psi=\eta_+\tilde\Pi_{\mathrm{id},1}(\vec u_s)+\eta_-\tilde\Pi_{\mathrm{id},2}(\vec u_s)$ with $\eta_\pm=\frac12(1\pm\lvert\vec s_\Psi\rvert)$ when $\vec s_\Psi\ne0$, and $\frac12e_t$ when $\vec s_\Psi=0$.

### 4. The geometry is a cone slice

On $\mathbb{B}_\Psi$, $\langle\tilde H_\Psi\rangle_{\natural}=(h_t^{2}-\lvert\vec h_\Psi\rvert^{2})e_t$, a real scalar equal to $\det M(\tilde H_\Psi)$; positivity is non-negative norm together with $h_t\ge0$. For a state $\langle\tilde Ϛ_\Psi\rangle_{\natural}=\frac14(1-\lvert\vec s_\Psi\rvert^{2})e_t$, so the norm measures departure from the boundary of the Bloch ball and vanishes precisely on the rays. Tomography follows: $r_\imath=\langle\tilde Ϛ_\Psi,i\vec e_\imath\rangle_{*}/\langle\tilde Ϛ_\Psi,e_t\rangle_{*}=\langle\sigma_\imath\rangle_{*}$, so three real expectations reconstruct the state, equivalently three pairs of outcome probabilities.

### 5. What the module supplies and does not supply

It supplies the forced carrier, the rays as pure states, the Born rule as a pairing, and the state geometry as a cone slice; it does not supply the dimension of composite systems — the two-qubit arena is $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$, whose module $\mathbb{C}^{4}$ is not the defining module — nor systems of other dimension, since a qutrit would need $M_3(\mathbb{C})$, nor a dynamics, nor an interpretation, that being the interpretive hypothesis of the introduction.

### 6. Composition: separability is a rank-one condition on a different quadratic form

For $|\tilde\Xi\rangle=\sum c_{A_1A_2}\lvert A_1A_2\rangle$ the array $\mathbf c$ has hyperdeterminant $\mathrm{Det}(\mathbf c)=c_{00}c_{11}-c_{01}c_{10}$; the state is a product $\lvert u\rangle\otimes\lvert v\rangle$ if and only if $\operatorname{rank}\mathbf c=1$, if and only if $\mathrm{Det}(\mathbf c)=0$. So product states form a quadric surface in $\mathbb{P}^{3}$, the Segre variety $\mathbb{P}^{1}\times\mathbb{P}^{1}$. Concurrence is the modulus of the determinant, $\frac{2\lvert\mathrm{Det}(\mathbf c)\rvert}{\sum\lvert c_{A_1A_2}\rvert^{2}}=\frac{2\sigma_1\sigma_2}{\sigma_1^{2}+\sigma_2^{2}}$ with $\sigma_1,\sigma_2$ the singular values, equal to $2\sqrt{\det\rho_1}$; it reaches $1$ exactly when the singular values are equal, that is, when the array is a nonzero scalar multiple of a unitary matrix. Under $\lvert00\rangle\mapsto e_t$, $\lvert01\rangle\mapsto\vec e_x$, $\lvert10\rangle\mapsto\vec e_y$, $\lvert11\rangle\mapsto\vec e_z$ one has $\mathrm{Det}(\mathbf c)=Q_tQ_z-Q_xQ_y$, while the algebra's own form is $\det\mathsf M_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, verified to $3.6\times10^{-15}$ on a hundred random elements. The two forms answer different questions: $\lvert00\rangle$ is a product state whose element $e_t$ has invertible matrix image and determinant one, while $(\lvert00\rangle+i\lvert01\rangle)/\sqrt2$ is a product state whose element $(e_t+i\vec e_x)/\sqrt2$ has vanishing biquaternion norm and singular image — so the norm does not track separability, and no algebraic change of description repairs this, since every automorphism of $\mathbb{B}$ is inner by Skolem–Noether and preserves $\det\mathsf M_2$. The honest caveat: both forms are nondegenerate quadrics on $\mathbb{C}^{4}$ of rank four, so some complex linear change of coordinates relates them; that is not an algebraic equivalence.

## Five-Sentence Summary

1. The algebra is $M_2(\mathbb{C})$, its Hermitian basis mapping to the identity and the Pauli matrices.
2. Its unique simple left module $S=\mathbb{C}^{2}$ is therefore the forced carrier of the qubit.
3. Rays of $S$ are the rank-one idempotents, and the Born rule is the module pairing.
4. The state geometry is the Bloch ball as a normalised cone slice, with the norm vanishing on rays.
5. Composition is not supplied: separability is the hyperdeterminant's vanishing, a different quadratic form from the biquaternion norm.

## One-Sentence Version

The qubit is the algebra's unique simple module, forced by $M_2(\mathbb{C})$, with rays as pure states and the Born rule as a pairing, while the composition rule remains outside what the algebra supplies.

## What This Simplification Omits

- The derivation of the matrix entries in full; the tomography outcome-probability formulas; the Bell-basis identification details; the open questions; the notation table and further reading.

Kept: the claim with its two disclaimers; the symbol list; the matrix representative; simplicity and uniqueness with the regular module; rays, states and the Born pairing; the norm geometry and tomography; the supplied/not-supplied ledger; and the composition analysis with the hyperdeterminant, concurrence, the $3.6\times10^{-15}$ check and the caveat.
