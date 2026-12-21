# __The Hermitian GNS Construction in the Biquaternion Framework (simplified)__

----> <a href="../articles_physics/the-hermitian-gns-construction-in-the-biquaternion-framework.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For the biquaternion algebra the Gelfand–Naimark–Segal construction is fully explicit — a state is a density matrix $\tilde\varsigma_{\Psi}$ with $2\,\mathrm{Sc}(\tilde\varsigma_{\Psi})=1$, the GNS Hilbert space is $\mathbb{B}/\mathcal{N}_{\tilde\varsigma_{\Psi}}$, the representation is left multiplication, the cyclic vector is $[e_{t}]$, and the dimension is $2\,\mathrm{rank}\,\tilde\varsigma_{\Psi}$ — so the vacuum's GNS space is the two-dimensional one-particle module and every mixed state's is the whole four-dimensional algebra, with no intermediate value.

## The Load-Bearing Ideas

### 1. The GNS theorem, stated once

A state on a $C^{*}$-algebra $\mathcal{A}$ is linear, positive ($\omega(\tilde Q_{3}^{*}\tilde Q_{3})\ge0$) and normalised ($\omega(e)=1$); the sesquilinear form $\langle\tilde Q_{3},\tilde Q_{1}\rangle_{\omega}=\omega(\tilde Q_{3}^{*}\tilde Q_{1})$ is positive semidefinite, its radical

$$
\mathcal{N}_{\omega}=\{\tilde Q_{3}:\omega(\tilde Q_{3}^{*}\tilde Q_{3})=0\}
$$

is a left ideal, and the quotient $\mathcal{H}_{\omega}=\mathcal{A}/\mathcal{N}_{\omega}$ completed in the induced norm is a Hilbert space. The theorem: $\pi_{\omega}(\tilde Q_{3})[\tilde Q_{1}]=[\tilde Q_{3}\tilde Q_{1}]$ is a well-defined $*$-representation on it, $\Omega_{\omega}=[e]$ is cyclic, $\omega(\tilde Q_{3})=\langle\Omega_{\omega}\lvert\pi_{\omega}(\tilde Q_{3})\rvert\Omega_{\omega}\rangle$, and the triple is unique up to $*$-unitary equivalence. Two corollaries are used constantly: $\omega$ is *pure* if and only if $\pi_{\omega}$ is *irreducible*; and the cyclic vector is annihilated by the radical, $\omega(\tilde Q_{3}^{*}\tilde Q_{3})=0\Rightarrow\pi_{\omega}(\tilde Q_{3})\Omega_{\omega}=[\tilde Q_{3}]=0$ — the algebraic form of "the annihilation operators annihilate the vacuum", and the point where GNS meets the mode algebra.

### 2. States of $\mathbb{B}$ are density matrices, and the state space is the Bloch ball

Because $\mathbb{B}$ is finite-dimensional every positive normalised functional is a density matrix: $\omega(\tilde Q_{3})=2\,\mathrm{Sc}(\tilde\varsigma_{\Psi}\tilde Q_{3})$ with $\tilde\varsigma_{\Psi}\in\mathbb{B}_{\Psi}$, $\tilde\varsigma_{\Psi}\ge0$ and $2\,\mathrm{Sc}(\tilde\varsigma_{\Psi})=1$ — a Hermitian pairing whose value is real on Hermitian observables, in which the algebra's indefinite norm plays no part. Writing $\tilde\varsigma_{\Psi}=\tfrac12(e_{t}+i\vec s_{\Psi})$ with $\vec s_{\Psi}\in\mathbb{R}^{3}$, positivity means eigenvalues $\tfrac12(1\pm\lvert\vec s_{\Psi}\rvert)\ge0$, so the state condition is exactly

$$
\lvert\vec s_{\Psi}\rvert\le1,
$$

the Bloch ball. Three cases matter: pure states, $\lvert\vec s_{\Psi}\rvert=1$, where $\tilde\varsigma_{\Psi}$ is a minimal idempotent $\tilde Q_{\mathrm{id}}(\vec u_{s})$ with $\vec u_{s}=\vec s_{\Psi}/\lvert\vec s_{\Psi}\rvert$ and $\tilde\varsigma_{\Psi}^{2}=\tilde\varsigma_{\Psi}$ — the vacua, one per unit vector, the Bloch sphere; the trace state, $\vec s_{\Psi}=0$, $\tilde\varsigma_{\Psi}=\tfrac12e_{t}$, with $\omega_{\mathrm{tr}}(\tilde Q_{3})=\mathrm{Sc}(\tilde Q_{3})$, the unique tracial state; and mixed states, $0<\lvert\vec s_{\Psi}\rvert<1$, where $\tilde\varsigma_{\Psi}^{2}\neq\tilde\varsigma_{\Psi}$ and the spectral projectors are distinct. That a state is an *element of the algebra* has no analogue for field algebras, whose states are functionals on an infinite-dimensional algebra.

### 3. The GNS data, and the dimension count

With $\omega(\tilde Q_{3})=2\,\mathrm{Sc}(\tilde\varsigma_{\Psi}\tilde Q_{3})$ the inner product is $\langle\tilde Q_{3},\tilde Q_{1}\rangle_{\tilde\varsigma_{\Psi}}=2\,\mathrm{Sc}(\tilde\varsigma_{\Psi}\tilde Q_{3}^{*}\tilde Q_{1})$, and

$$
\mathcal{N}_{\tilde\varsigma_{\Psi}}=\{\tilde Q_{3}:2\,\mathrm{Sc}(\tilde\varsigma_{\Psi}\tilde Q_{3}^{*}\tilde Q_{3})=0\},\quad
\mathcal{H}_{\tilde\varsigma_{\Psi}}=\mathbb{B}/\mathcal{N}_{\tilde\varsigma_{\Psi}},\quad
\pi_{\tilde\varsigma_{\Psi}}(\tilde Q_{3})[\tilde Q_{1}]=[\tilde Q_{3}\tilde Q_{1}],\quad
\Omega_{\tilde\varsigma_{\Psi}}=[e_{t}].
$$

The dimension is the rank of the Gram matrix $G_{j\imath}=2\,\mathrm{Sc}(\tilde\varsigma_{\Psi}e_{j}^{*}\vec e_{\imath})$ over the basis $\{e_{t},\vec e_{x},\vec e_{y},\vec e_{z}\}$. For the vacuum, $\tilde\varsigma_{\Psi}=\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_{t}+i\vec u_{\mathrm r})$ — the minimal idempotent at the state's own axis, its Bloch vector, so that the axis is carried by the state rather than selected by the algebra, and at $\vec u_{\mathrm r}=\vec e_{z}$ it reads $\tfrac12(e_{t}+i\vec e_{z})$ — the norm $\langle\tilde Q_{3},\tilde Q_{3}\rangle=2\,\mathrm{Sc}(\tilde Q_{3}\tilde\Pi_{\mathrm{id},++}\tilde Q_{3}^{*})\ge0$ vanishes exactly when $\tilde Q_{3}\tilde\Pi_{\mathrm{id},++}=0$, so the quotient is the image of the projector:

$$
\mathcal{H}_{\tilde\Pi_{\mathrm{id},++}}\cong\mathbb{B}\tilde\Pi_{\mathrm{id},++}\cong\mathbb{C}^{2},
$$

the minimal left ideal, the one-particle spinor module — and the Gram matrix of the four basis elements has rank two, since $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde Q_{3}^{*}\tilde Q_{1})$ sees only the first column of $\mathsf{M}_{2}(\tilde\Pi_{\mathrm{id},++})=\mathrm{diag}(1,0)$ and two of the four algebra directions are pure gradient. For the trace state the inner product is the Hilbert–Schmidt one, $\mathrm{Sc}(\tilde Q_{3}^{*}\tilde Q_{1})$, whose radical is trivial, so $\mathcal{H}_{\mathrm{tr}}\cong\mathbb{B}\cong\mathbb{C}^{4}$ with the regular representation and a rank-four Gram matrix. For a general state the radical has dimension $2(2-\mathrm{rank}\,\tilde\varsigma_{\Psi})$ — since $2\,\mathrm{Sc}(\tilde\varsigma_{\Psi}\tilde Q_{3}^{*}\tilde Q_{3})=\sum_{i}\eta_{i}\lVert\tilde Q_{3}e_{i}\rVert^{2}$ vanishes iff $\tilde Q_{3}$ annihilates the range — so

$$
\dim_{\mathbb{C}}\mathcal{H}_{\tilde\varsigma_{\Psi}}=4-2(2-\mathrm{rank}\,\tilde\varsigma_{\Psi})=2\,\mathrm{rank}\,\tilde\varsigma_{\Psi},
$$

which is $2$ for the pure boundary and $4$ throughout the interior: the GNS space jumps in dimension exactly on crossing from the interior to the pure boundary, with no intermediate value. A numerical check with explicit $2\times2$ matrices, ranks by row reduction, gives rank $2$ for the vacuum, rank $4$ for $\tfrac12e_{t}$, and rank $4$ for the mixed eigenvalue pairs $(0.9,0.1)$ and $(0.6,0.4)$ — the dimension is governed by the rank, not by how mixed the state is.

### 4. Three structural consequences

The vacuum's GNS space is the one-particle space: $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ of dimension two, the same module the vacuum article identified as the spinor module, now recovered from the state alone — which is the precise sense in which the vacuum state determines the one-particle module. Purity is irreducibility: the vacuum's representation is irreducible (the only left-invariant subspaces of $\mathbb{C}^{2}$ are $0$ and $\mathbb{C}^{2}$), while the trace state's is reducible, $\pi_{\mathrm{tr}}$ being a direct sum of two equivalent two-dimensional representations — the operator-algebraic content of the Bloch-sphere/Bloch-ball distinction, boundary giving irreducible and interior reducible. And the annihilation operator is in the radical:

$$
\omega_{0}\bigl(\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\bigr)=2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}\bigr)=0
\ \Longrightarrow\ \pi_{\tilde\Pi_{\mathrm{id},++}}(\vec\Pi_{\mathrm{nil},+-})\Omega_{\tilde\Pi_{\mathrm{id},++}}=[\vec\Pi_{\mathrm{nil},+-}]=0,
$$

so the reconstructed vacuum is annihilated by the ladder operator — and $\vec\Pi_{\mathrm{nil},+-}$ is *not zero in $\mathbb{B}$*, only a nonzero element whose class is the zero vector: that distinction is exactly the quotient by the radical, and it is why GNS rather than the algebra alone is the right language for "the vacuum is annihilated". The identity $\omega(\tilde Q_{3})=\langle\Omega\lvert\pi(\tilde Q_{3})\rvert\Omega\rangle$ holds automatically, $2\,\mathrm{Sc}(\tilde\varsigma_{\Psi}\tilde Q_{3})=2\,\mathrm{Sc}(\tilde\varsigma_{\Psi}e_{t}^{*}\tilde Q_{3}e_{t})$, matching to machine precision on the nine elements $e_{t},\vec e_{x},\vec e_{y},\vec e_{z},ie_{t},i\vec e_{x},i\vec e_{y},i\vec e_{z},\vec\Pi_{\mathrm{nil},+-}$; and the values separate by Hermiticity — $\omega_{\tilde\Pi_{\mathrm{id},++}}(e_{t})=1$ and $\omega_{\tilde\Pi_{\mathrm{id},++}}(i\vec e_{\imath})=r_{\imath}$ with $\vec s_{\Psi}=(0,0,1)$ on the observables, the purely imaginary $-i$ and $i$ on the anti-Hermitian directions, and zero on $\vec e_{x},\vec e_{y},\vec\Pi_{\mathrm{nil},+-}$ — the polarization being the Bloch vector $\vec s_{\Psi}=\vec u$.

### 5. The modular structure, written in Hermitian data

For a state invertible as a matrix (a full-rank state) the modular Hamiltonian is

$$
H_{\mathrm{modular},\tilde\varsigma_{\Psi}}=-\log\tilde\varsigma_{\Psi}\in\mathbb{B}_{\Psi},
$$

Hermitian because $\tilde\varsigma_{\Psi}$ is a positive Hermitian element and the logarithm is a real function of one; the modular flow is the inner automorphism $\sigma_{t}(\tilde Q_{3})=U_{t}\tilde Q_{3}U_{t}^{*}$ with $U_{t}=e^{-itH_{\mathrm{modular},\tilde\varsigma_{\Psi}}}$, a Hermitian pair whose parameter is $*$-unitary ($U_{t}U_{t}^{*}=e_{t}$, $U_{t}^{*}=U_{-t}$), with generator

$$
\frac{d}{dt}\sigma_{t}(\tilde Q_{3})\Big|_{t=0}=-i\,[H_{\mathrm{modular},\tilde\varsigma_{\Psi}},\tilde Q_{3}].
$$

The modular operator is $\mathcal{M}_{\tilde\varsigma_{\Psi}}=L_{e^{-H_{\mathrm{modular}}}}R_{e^{H_{\mathrm{modular}}}}$, positive and self-adjoint for the GNS inner product, built from Hermitian exponentials only — no inverse of a general element is ever written. The modular conjugation, defined by $S_{\tilde\varsigma_{\Psi}}=J_{\tilde\varsigma_{\Psi}}\mathcal{M}_{\tilde\varsigma_{\Psi}}^{1/2}$ with $S_{\tilde\varsigma_{\Psi}}(\tilde Q_{3})=\tilde Q_{3}^{*}$, is anti-unitary with $J_{\tilde\varsigma_{\Psi}}^{2}=1$ and

$$
J_{\tilde\varsigma_{\Psi}}\mathcal{M}_{\tilde\varsigma_{\Psi}}J_{\tilde\varsigma_{\Psi}}\mathcal{M}_{\tilde\varsigma_{\Psi}}=1.
$$

### 6. The measure route, and the gap

A state of a translation-invariant theory may be given by a measure rather than an algebra element: a continuous normalised positive-definite function on an abelian group is the Fourier transform of a unique probability measure, the same function is the state functional on the convolution algebra, and its GNS reconstruction is $L^{2}$ of the measure with Fourier inversion as the reconstruction. The framework's own harmonic analysis reaches this route only after the algebra's indefinite norm has been replaced by the Hermitian pairing — because the norm of the central imaginary unit is $\langle i\rangle_{\natural}=-1$. The gap: GNS is a theorem about a state on an algebra and does not by itself produce the algebra, the state or the dynamics; for a field the state lives on the infinite-dimensional CAR or CCR algebra generated by the modes, and $\mathbb{B}$ enters only through the one-mode truncation, so the field vacuum's GNS space is a module built *from* the algebra and not the algebra itself.

## What the Article Does Not Claim

- It does not claim GNS produces the algebra, the state or the dynamics; and for a field the reconstructed space is a module built from the algebra, not the algebra.
- It does not claim the algebra's indefinite norm is used: the construction runs entirely on the Hermitian pairing, since $\langle i\rangle_{\natural}=-1$.
- It does not claim an intermediate dimension: the GNS space jumps from $2$ on the pure boundary to $4$ in the interior, so mixed states are not distinguished by dimension.
- It does not claim a general element has an inverse anywhere in the construction; the modular data are built from Hermitian exponentials, and only full-rank states have a modular Hamiltonian.

## Five-Sentence Summary

1. A state on the biquaternion algebra is a density matrix, and GNS reconstructs from it a Hilbert space, a left-multiplication representation and the cyclic vector $[e_{t}]$.
2. The reconstructed dimension is twice the rank of the density matrix — two on the pure boundary, four in the interior — so the vacuum gives the one-particle module and every mixed state gives the whole algebra.
3. Purity becomes irreducibility of the representation, and the annihilation operator becomes an element of the radical, nonzero in the algebra but zero on the reconstructed vacuum.
4. The modular structure is written with Hermitian data only: a Hermitian modular Hamiltonian, a $*$-unitary flow, and an anti-unitary conjugation with $J^{2}=1$.
5. A state may instead be given by a measure through Fourier analysis, and for a field the GNS space is a module built from the algebra rather than the algebra itself.

## One-Sentence Version

The GNS construction on the biquaternion algebra turns each density matrix into a Hilbert space of twice its rank — the vacuum's being the two-dimensional one-particle module — with purity becoming irreducibility and the annihilated vacuum becoming a class in the quotient by the radical.

## What This Simplification Omits

- The introduction's pre-list of established items, the full statement of the GNS theorem with the left-ideal estimate, the trace-state and canonical-state section, the discussion of the state from a measure in detail, the section separating established results from interpretation, the open questions, the summary, the summary of notation, and the further reading.

Kept: the theorem with its radical, representation, cyclicity and uniqueness, the two corollaries, and the annihilation reading; the density-matrix proposition with the Bloch-ball condition and the three cases; the explicit GNS data, the vacuum's $\mathbb{C}^{2}$ quotient and rank-two Gram matrix, the trace state's $\mathbb{C}^{4}$ regular representation, the general radical dimension and $2\,\mathrm{rank}\,\tilde\varsigma_{\Psi}$ with the jump, and the numerical ranks including $(0.9,0.1)$ and $(0.6,0.4)$; the three structural consequences with the machine-precision and value checks; the modular Hamiltonian, flow, generator, modular operator and conjugation; and the measure route with $\langle i\rangle_{\natural}=-1$ and the field gap.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the state's GNS vector, and the projection read is the value the state fixes.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
