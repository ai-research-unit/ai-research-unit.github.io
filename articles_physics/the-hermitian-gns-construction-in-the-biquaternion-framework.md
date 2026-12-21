# __The Hermitian GNS Construction in the Biquaternion Framework__

----> <a href="../articles_physics_simplified/the-hermitian-gns-construction-in-the-biquaternion-framework_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A **state** on an algebra of observables is a linear functional that assigns to each observable its expectation value. The Gelfand–Naimark–Segal (GNS) construction turns that functional back into a Hilbert space and a representation: from a state $\omega$ on a $C^*$-algebra $\mathcal{A}$ it builds a Hilbert space $\mathcal{H}_\omega$, a $*$-representation $\pi_\omega$ of $\mathcal{A}$ on it, and a cyclic vector $\Omega_\omega$ such that
$$
\omega(\tilde Q_3) \;=\; \big\langle \Omega_\omega,\,\pi_\omega(\tilde Q_3)\Omega_\omega\big\rangle .
$$
The reconstruction is the precise sense in which a state and a representation are two views of one object.

This article carries the construction out for the biquaternion algebra $\mathbb{B}$ in the **Hermitian form** used throughout the corpus. The state is the Hermitian pairing with a density matrix, $\omega(\tilde Q_3)=2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\tilde Q_3)$ with $\tilde{Ϛ}_{\Psi}$ Hermitian; the modular Hamiltonian $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ is a Hermitian element; and every parameter of the modular flow is $*$-unitary, so its inverse *is* its Hermitian adjoint. The modular operator is built from the Hermitian exponentials $e^{-H_{\mathrm{modular}}}$ and $e^{H_{\mathrm{modular}}}$. No inverse of a general element is written anywhere in the construction.

The finite dimensionality of $\mathbb{B}$ removes every technical obstruction and makes the construction explicit. States are density matrices, the Hilbert space is the algebra itself with the Hermitian inner product, the representation is left multiplication, and the cyclic vector is the class of the identity. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

- **Established, and recomputed below.** For a state given by a density matrix $\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$, $2\,\mathrm{S}(\tilde{Ϛ}_{\Psi})=1$, the Hermitian GNS Hilbert space is
$$
\mathcal{H}_{\tilde{Ϛ}_{\Psi}} \;=\; \mathbb{B}\big/\mathcal{N}_{\tilde{Ϛ}_{\Psi}},
\qquad
\mathcal{N}_{\tilde{Ϛ}_{\Psi}} = \big\{\tilde Q_3 : 2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\,\tilde Q_3^{*} \tilde Q_3)=0\big\},
\qquad
\langle \tilde Q_3,\tilde Q_1\rangle_{\tilde{Ϛ}_{\Psi}} = 2\,\mathrm{S}\big(\tilde{Ϛ}_{\Psi}\,\tilde Q_3^{*}\tilde Q_1\big),
$$
with $\pi_{\tilde{Ϛ}_{\Psi}}(\tilde Q_3)[\tilde Q_1] = [\tilde Q_3\tilde Q_1]$ and cyclic vector $\Omega_{\tilde{Ϛ}_{\Psi}}=[e_t]$. Its dimension depends on the state:
$$
\dim_{\mathbb{C}}\mathcal{H}_{\tilde{Ϛ}_{\Psi}} = 2\,\mathrm{rank}\,\tilde{Ϛ}_{\Psi}
= \begin{cases} 2 & \tilde{Ϛ}_{\Psi} \text{ a minimal idempotent (pure)}, \\[2pt] 4 & \tilde{Ϛ}_{\Psi} \text{ of full rank (all mixed states, including the trace state)}.\end{cases}
$$
For the **vacuum** state $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t+i\vec u_{\mathrm r})$ — the minimal idempotent at the state's own axis $\vec u_{\mathrm r}$, its Bloch vector — the GNS space is the carrier $\mathbb{B}\cdot\tfrac12(e_t+i\vec u_{\mathrm r})$, of complex dimension two — the one-particle spinor module — and the representation is irreducible. The axis is carried by the state and not selected by the algebra: every $\tfrac12(e_t+i\vec u)$ is a pure state with the same GNS dimension, and a rotation of $\vec u$ is an automorphism of the whole construction. For the **trace** state it is the whole four-complex-dimensional algebra and the representation is reducible.
- **Established, and the finite-dimensional Hermitian Tomita–Takesaki structure.** The modular Hamiltonian of a full-rank state is $H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}=-\log\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$, the modular flow is the Hermitian pair $\sigma_t(\tilde Q_3)=U_t\tilde Q_3U_t^{*}$ with $U_t=e^{-itH_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}}$, and the modular operator is $\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}=L_{e^{-H_{\mathrm{modular}}}}R_{e^{H_{\mathrm{modular}}}}$, positive and self-adjoint for the GNS inner product. The modular conjugation $J_{\tilde{Ϛ}_{\Psi}}$, defined by $S_{\tilde{Ϛ}_{\Psi}}=J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}^{1/2}$ with $S_{\tilde{Ϛ}_{\Psi}}(\tilde Q_3)=\tilde Q_3^{*}$, is anti-unitary with $J_{\tilde{Ϛ}_{\Psi}}^2=1$ and $J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}=1$.
- **Established, and classical.** A state of a translation-invariant theory can be given by a measure rather than by an element of an algebra: a continuous normalised positive-definite function on an abelian group is the Fourier transform of a unique probability measure, the same function is the state functional on the convolution algebra, and its GNS reconstruction is $L^2$ of the measure with Fourier inversion as the reconstruction. The framework's own harmonic analysis reaches this route only after the algebra's indefinite norm has been replaced by the Hermitian pairing used below, because the norm of the central imaginary unit is $\langle i\rangle_{\natural}=-1$.
- **Gap, left visible.** The GNS construction is a theorem about a state on an algebra; it does not by itself produce the algebra, the state, or the dynamics. For a field, the state lives on the infinite-dimensional CAR or CCR algebra generated by the modes, and the algebra $\mathbb{B}$ enters only through the one-mode truncation. The GNS space of the field vacuum is therefore a module built *from* the algebra, not the algebra itself.

The article proceeds as follows. The next section recalls the GNS theorem. The section after that fixes the states of $\mathbb{B}$ as density matrices. Two sections then construct the GNS data explicitly and compute the dimension in the pure, mixed, and trace cases. A section states the modular structure in Hermitian form. A section examines the trace state and the algebra's canonical state. A section records the second description of a state, as the Fourier transform of a measure. A section separates what is established from what is interpretation, and the article closes with open questions.

## The GNS Theorem

Let $\mathcal{A}$ be a unital $*$-algebra over $\mathbb{C}$ with a norm making it a $C^*$-algebra, and let $\omega:\mathcal{A}\to\mathbb{C}$ be a **state**: linear, positive in the sense $\omega(\tilde Q_3^{*} \tilde Q_3)\ge 0$ for all $\tilde Q_3$, and normalized, $\omega(e)=1$. Define the sesquilinear form
$$
\langle \tilde Q_3,\tilde Q_1\rangle_\omega \;=\; \omega\big(\tilde Q_3^{*} \tilde Q_1\big).
$$
Positivity and the Cauchy–Schwarz inequality make this a positive semidefinite Hermitian form. Its **radical** is
$$
\mathcal{N}_\omega \;=\; \big\{\tilde Q_3\in\mathcal{A} : \langle \tilde Q_3,\tilde Q_3\rangle_\omega = 0\big\} \;=\; \big\{\tilde Q_3 : \omega(\tilde Q_3^{*} \tilde Q_3)=0\big\},
$$
a left ideal because $\langle \tilde Q_1\tilde Q_3,\tilde Q_1\tilde Q_3\rangle_\omega = \omega(\tilde Q_3^{*}\tilde Q_1^{*}\tilde Q_1\tilde Q_3)\le \|\tilde Q_1^{*}\tilde Q_1\|\,\omega(\tilde Q_3^{*}\tilde Q_3)$. The quotient $\mathcal{H}_\omega = \mathcal{A}/\mathcal{N}_\omega$, completed in the induced norm, is a Hilbert space. Write $[\tilde Q_3]$ for the class of $\tilde Q_3$.

> **GNS theorem.** With $\mathcal{H}_\omega$ as above, the assignment
> $$
> \pi_\omega(\tilde Q_3)[\tilde Q_1] \;=\; [\tilde Q_3\tilde Q_1]
> $$
> is a well-defined $*$-representation of $\mathcal{A}$ on $\mathcal{H}_\omega$, the vector $\Omega_\omega=[e]$ is **cyclic** (the set $\pi_\omega(\mathcal{A})\Omega_\omega$ is dense), and $\omega(\tilde Q_3)=\langle\Omega_\omega,\pi_\omega(\tilde Q_3)\Omega_\omega\rangle$. The triple $(\mathcal{H}_\omega,\pi_\omega,\Omega_\omega)$ is unique up to $*$-unitary equivalence.

Two corollaries will be used constantly. First, $\omega$ is **pure** — not a nontrivial convex combination of other states — if and only if $\pi_\omega$ is **irreducible**. Second, the **cyclic vector is annihilated by the radical**:
$$
\omega(\tilde Q_3^{*}\tilde Q_3) = 0 \;\Longrightarrow\; \pi_\omega(\tilde Q_3)\,\Omega_\omega = [\tilde Q_3] = 0 ,
$$
so an operator that has zero expectation of its square acts as zero on the reconstructed vacuum. This is the algebraic form of "the annihilation operators annihilate the vacuum", and it is the point at which the GNS construction meets the mode algebra.

## The States of the Biquaternion Algebra

Because $\mathbb{B}$ is finite-dimensional, every positive normalized functional is given by a density matrix. Writing $\mathsf{M}_2$ for the isomorphism,

> **Proposition.** $\omega$ is a state on $\mathbb{B}$ if and only if there is $\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ with $\tilde{Ϛ}_{\Psi}\ge 0$ and $2\,\mathrm{S}(\tilde{Ϛ}_{\Psi})=1$ such that
> $$
> \omega(\tilde Q_3) \;=\; 2\,\mathrm{S}\big(\tilde{Ϛ}_{\Psi}\,\tilde Q_3\big) \qquad \text{for all } \tilde Q_3\in\mathbb{B},
> $$
> the value being real whenever $\tilde Q_3$ is Hermitian.

The state is a **Hermitian pairing**: the density matrix is Hermitian, the observable is Hermitian, and the scalar part of their product is real. This is the pairing the whole construction uses; the indefinite algebra norm plays no part in it.

The positivity of $\tilde{Ϛ}_{\Psi}$ as an element of the $C^*$-algebra means positivity of the matrix $\mathsf{M}_2(\tilde{Ϛ}_{\Psi})$. A state is thus an element of the algebra — a fact that has no analogue for the field algebras, whose states are functionals on an infinite-dimensional algebra and not elements of it.

The state space of $\mathbb{B}$ is parametrized by the Bloch ball. Writing
$$
\tilde{Ϛ}_{\Psi} = \tfrac12\big(e_t + i\vec s_{\Psi}\big),
\qquad \vec s_{\Psi}\in\mathbb{R}^3,
$$
the positivity conditions are $2\,\mathrm{S}(\tilde{Ϛ}_{\Psi})=1$ and the eigenvalues $\tfrac12(1\pm|\vec s_{\Psi}|)\ge 0$, so
$$
\tilde{Ϛ}_{\Psi} \text{ a state} \iff |\vec s_{\Psi}|\le 1 .
$$
Three cases are the ones that matter below.

1. **Pure states: $|\vec s_{\Psi}|=1$.** Then $\tilde{Ϛ}_{\Psi} = \tilde Q_{\mathrm{id}}(\vec u_s)$ is a minimal idempotent, with $\vec u_s=\vec s_{\Psi}/|\vec s_{\Psi}|$, and $\tilde{Ϛ}_{\Psi}^2=\tilde{Ϛ}_{\Psi}$. These are the vacua of the previous article, and there are as many as there are unit vectors: the Bloch sphere.
2. **The trace state: $\vec s_{\Psi}=0$.** Then $\tilde{Ϛ}_{\Psi} = \tfrac12 e_t$, the maximally mixed state, and $\omega_{\mathrm{tr}}(\tilde Q_3) = \mathrm{S}(\tilde Q_3)$ is the scalar part. It is the unique tracial state of $\mathbb{B}$.
3. **Mixed states: $0<|\vec s_{\Psi}|<1$.** Then $\tilde{Ϛ}_{\Psi}^2\ne\tilde{Ϛ}_{\Psi}$, the state is a nontrivial convex combination of two pure states, and its spectral projectors are distinct.

## The GNS Data of a State of $\mathbb{B}$

Specialize the general construction. With $\omega(\tilde Q_3)=2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\tilde Q_3)$ the inner product is
$$
\langle \tilde Q_3,\tilde Q_1\rangle_{\tilde{Ϛ}_{\Psi}} \;=\; \omega\big(\tilde Q_3^{*}\tilde Q_1\big) \;=\; 2\,\mathrm{S}\big(\tilde{Ϛ}_{\Psi}\,\tilde Q_3^{*} \tilde Q_1\big),
$$
and the radical, the Hilbert space, the representation, and the cyclic vector are
$$
\boxed{\;\mathcal{N}_{\tilde{Ϛ}_{\Psi}} = \big\{\tilde Q_3 : 2\,\mathrm{S}(\tilde{Ϛ}_{\Psi} \tilde Q_3^{*}\tilde Q_3)=0\big\},
\qquad
\mathcal{H}_{\tilde{Ϛ}_{\Psi}} = \mathbb{B}/\mathcal{N}_{\tilde{Ϛ}_{\Psi}},
\qquad
\pi_{\tilde{Ϛ}_{\Psi}}(\tilde Q_3)[\tilde Q_1]=[\tilde Q_3\tilde Q_1],
\qquad
\Omega_{\tilde{Ϛ}_{\Psi}} = [e_t]\;}.
$$
It is convenient to compute the Gram matrix of the basis $\{e_t,\vec e_x,\vec e_y,\vec e_z\}$,
$$
G_{j\imath} = 2\,\mathrm{S}\big(\tilde{Ϛ}_{\Psi}\, e_j^{*} \vec e_{\imath}\big),
$$
with $e_j,\vec e_{\imath}$ ranging over the basis; its rank is $\dim_{\mathbb{C}}\mathcal{H}_{\tilde{Ϛ}_{\Psi}}$.

**The vacuum state.** Take $\tilde{Ϛ}_{\Psi} = \tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec u_{\mathrm r})$, the state of the previous article, written at the mode's declared axis. Here $i\vec u_{\mathrm r}$ is a root of $+1$, $(i\vec u_{\mathrm r})^2=e_t$, and $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are its two associated idempotents. At $\vec u_{\mathrm r}=\vec e_z$ this is the form in which the computation is usually displayed; nothing in the computation below uses the third coordinate vector rather than another. Then for any $\tilde Q_3$, using $\tilde{Ϛ}_{\Psi} = \tilde{Ϛ}_{\Psi}^2$,
$$
\langle \tilde Q_3,\tilde Q_3\rangle_{\tilde{Ϛ}_{\Psi}} = 2\,\mathrm{S}\big(\tilde\Pi_{\mathrm{id},++}\tilde Q_3^{*}\tilde Q_3\big) = 2\,\mathrm{S}\big(\tilde Q_3 \tilde\Pi_{\mathrm{id},++}\tilde Q_3^{*}\big) \ge 0,
$$
and it vanishes exactly when $\tilde Q_3 \tilde\Pi_{\mathrm{id},++}=0$, i.e. when the image of $\tilde Q_3$ is annihilated by the projector. That is precisely the condition that the class $[\tilde Q_3]$ corresponds to $\tilde Q_3\tilde\Pi_{\mathrm{id},++}$, so the quotient is the image:
$$
\boxed{\;\mathcal{H}_{\tilde\Pi_{\mathrm{id},++}} \;\cong\; \mathbb{B}\tilde\Pi_{\mathrm{id},++} \;\cong\; \mathbb{C}^2\;}.
$$
Evaluating the Gram matrix of the four basis elements in this state gives rank two: two of the four directions of the algebra are distinguished as pure gradient, and the physical Hilbert space is the minimal left ideal — the one-particle module of *The Biquaternion Vacuum as a Minimal Idempotent*. The same conclusion follows from $\mathsf{M}_2(\tilde\Pi_{\mathrm{id},++})=\mathrm{diag}(1,0)$: the inner product $2\,\mathrm{S}(\tilde\Pi_{\mathrm{id},++}\tilde Q_3^{*}\tilde Q_1)$ sees only the first column of the matrices.

**The trace state.** Take $\tilde{Ϛ}_{\Psi} = \tfrac12 e_t$. Then
$$
\langle \tilde Q_3,\tilde Q_1\rangle_{\mathrm{tr}} = \mathrm{S}\big(\tilde Q_3^{*}\tilde Q_1\big),
$$
the Hilbert–Schmidt inner product, whose radical is trivial: $2\,\mathrm{S}(\tilde Q_3^{*}\tilde Q_3)=\langle \mathsf{M}_2(\tilde Q_3)\rangle_* = 0$ only for $\tilde Q_3=0$. Hence
$$
\mathcal{H}_{\mathrm{tr}} \;\cong\; \mathbb{B} \;\cong\; \mathbb{C}^4,
\qquad
\pi_{\mathrm{tr}}(\tilde Q_3)[\tilde Q_1] = [\tilde Q_3\tilde Q_1],
$$
the **regular representation**, of complex dimension four. The Gram matrix of the four basis elements has rank four.

**The general state.** For $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ with $0<|\vec s_{\Psi}|<1$ the state has full rank, $\mathrm{rank}\,\tilde{Ϛ}_{\Psi}=2$, so the radical is trivial and the GNS space has dimension four, exactly as for the trace state. There is no intermediate value: writing $\mathcal{H}_{\tilde{Ϛ}_{\Psi}}\cong\mathbb{B}/\mathcal{N}_{\tilde{Ϛ}_{\Psi}}$ and using the eigenvectors of $\tilde{Ϛ}_{\Psi}$,
$$
2\,\mathrm{S}\big(\tilde{Ϛ}_{\Psi}\,\tilde Q_3^{*}\tilde Q_3\big) = \sum_i \eta_i\,\big\|\tilde Q_3 e_i\big\|^2 ,
$$
which vanishes if and only if $\tilde Q_3$ annihilates the range of $\tilde{Ϛ}_{\Psi}$. The radical therefore has dimension $2(2-\mathrm{rank}\,\tilde{Ϛ}_{\Psi})$ and
$$
\boxed{\;\dim_{\mathbb{C}}\mathcal{H}_{\tilde{Ϛ}_{\Psi}} = 4 - 2(2-\mathrm{rank}\,\tilde{Ϛ}_{\Psi}) = 2\,\mathrm{rank}\,\tilde{Ϛ}_{\Psi}\;}
$$
so the dimension is $2$ for the pure boundary ($\mathrm{rank}\,\tilde{Ϛ}_{\Psi}=1$) and $4$ throughout the interior of the Bloch ball ($\mathrm{rank}\,\tilde{Ϛ}_{\Psi}=2$). The GNS space jumps in dimension exactly on crossing from the interior to the pure boundary.

**Numerical check.** Working with explicit $2\times2$ complex matrices and computing the rank of the Gram matrix $G_{j\imath}=2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\,e_j^{*}\vec e_{\imath})$ by row reduction: the vacuum state $\tilde{Ϛ}_{\Psi}=\tilde\Pi_{\mathrm{id},++}$ gives rank $2$; the trace state $\tilde{Ϛ}_{\Psi}=\tfrac12 e_t$ gives rank $4$; and mixed states with eigenvalue pairs $(0.9,0.1)$ and $(0.6,0.4)$ give rank $4$ in both cases, confirming that the dimension is governed by the rank of $\tilde{Ϛ}_{\Psi}$ and not by how mixed the state is.

Three structural consequences follow, and they are the content of the construction for this framework.

**The vacuum's GNS space is the one-particle space.** For the vacuum state the GNS Hilbert space is the carrier $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$, of dimension two. This is the same module that *The Biquaternion Vacuum as a Minimal Idempotent* identified as the one-particle spinor space, now recovered from the state alone. The GNS theorem is thus the precise sense in which **the vacuum state determines the one-particle module**.

**Purity is irreducibility.** The vacuum state is pure, so its GNS representation is irreducible: the only subspaces of $\mathbb{C}^2$ invariant under left multiplication by all of $\mathbb{B}$ are $0$ and $\mathbb{C}^2$. The trace state is mixed, and its representation is reducible — indeed $\pi_{\mathrm{tr}}$ is a direct sum of two equivalent two-dimensional representations. This is the operator-algebraic interpretation of the Bloch-sphere/Bloch-ball distinction: the boundary of the ball gives irreducible representations, the interior gives reducible ones.

**The annihilation operator is in the radical.** For the vacuum state,
$$
\omega_0\big(\vec\Pi_{\mathrm{nil},-+} \vec\Pi_{\mathrm{nil},+-}\big) = 2\,\mathrm{S}\big(\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}\big) = 0
\quad\Longrightarrow\quad
\pi_{\tilde\Pi_{\mathrm{id},++}}(\vec\Pi_{\mathrm{nil},+-})\,\Omega_{\tilde\Pi_{\mathrm{id},++}} = [\vec\Pi_{\mathrm{nil},+-}] = 0 ,
$$
so the reconstructed vacuum vector is annihilated by the ladder operator, as it must be. The element $\vec\Pi_{\mathrm{nil},+-}$ is *not zero in $\mathbb{B}$*; it is a nonzero element whose class is the zero vector of $\mathcal{H}_{\tilde{Ϛ}_{\Psi}}$. The distinction is exactly the quotient by the radical, and it is why the GNS construction, not the algebra alone, is the right language for "the vacuum is annihilated".

The check that $\omega(\tilde Q_3)=\langle\Omega,\pi(\tilde Q_3)\Omega\rangle$ is the cyclic-vector property, $2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\tilde Q_3)=2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\, e_t^{*} \tilde Q_3 e_t)$; it holds identically because $e_t$ is the unit and the inner product places $\tilde{Ϛ}_{\Psi}$ at the left. Numerically, the two sides agree to machine precision on each of the nine elements $e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z$ and $\vec\Pi_{\mathrm{nil},+-}$ of the chosen spanning set. The values themselves separate cleanly by Hermiticity: on the observables the state returns real numbers, $\omega_{\tilde\Pi_{\mathrm{id},++}}(e_t)=1$ and $\omega_{\tilde\Pi_{\mathrm{id},++}}(i\vec e_{\imath})=r_{\imath}$ with $\vec s_{\Psi}=(0,0,1)$, so the vacuum is unpolarized in the $\vec e_x$ and $\vec e_y$ directions and fully polarized along $\vec e_z$; on the anti-Hermitian directions it returns the purely imaginary numbers $\omega_{\tilde\Pi_{\mathrm{id},++}}(\vec e_z)=-i$ and $\omega_{\tilde\Pi_{\mathrm{id},++}}(ie_t)=i$, together with $\omega_{\tilde\Pi_{\mathrm{id},++}}(\vec e_x)=\omega_{\tilde\Pi_{\mathrm{id},++}}(\vec e_y)=\omega_{\tilde\Pi_{\mathrm{id},++}}(\vec\Pi_{\mathrm{nil},+-})=0$. The polarization $\omega_{\tilde\Pi_{\mathrm{id},++}}(i\vec e_{\imath})=r_{\imath}$ is the Bloch vector of the state, $\vec s_{\Psi}=\vec u$, and it is the same information the deterministic statement $\tilde{Ϛ}_{\Psi}\tilde{Ϛ}_{\Psi}=\tilde{Ϛ}_{\Psi}$ carries.

## The Modular Structure in Hermitian Form

The GNS construction carries a second structure that the thermal articles use: the **modular structure**. In this corpus it is written entirely with Hermitian data. For a state $\tilde{Ϛ}_{\Psi}$ invertible as a matrix (equivalently $\det\mathsf{M}_2(\tilde{Ϛ}_{\Psi})\ne0$, a full-rank state), define the **modular Hamiltonian**
$$
H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}} \;=\; -\log\tilde{Ϛ}_{\Psi} .
$$
Since $\tilde{Ϛ}_{\Psi}$ is a positive Hermitian element of the algebra, $H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}$ is Hermitian — it is a real function of a Hermitian element — and therefore
$$
\boxed{\;H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}\in\mathbb{B}_{\Psi}\;}
$$
The **modular flow** is the inner automorphism
$$
\sigma_t(\tilde Q_3) \;=\; U_t\,\tilde Q_3\,U_t^{*},
\qquad
U_t \;=\; e^{-itH_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}},
$$
a Hermitian pair whose parameter $U_t$ is $*$-unitary: $U_tU_t^{*}=e_t$ and $U_t^{*}=U_{-t}$. Its generator is
$$
\frac{d}{dt}\sigma_t(\tilde Q_3)\Big|_{t=0} \;=\; -i\,[H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}},\tilde Q_3].
$$

The **modular operator** is the positive self-adjoint operator on $\mathcal{H}_{\tilde{Ϛ}_{\Psi}}$
$$
\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}} \;=\; L_{e^{-H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}}}\,R_{e^{H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}}},
$$
left multiplication by $e^{-H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}}$ and right multiplication by $e^{H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}}$, with powers
$$
\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}^{it}[\tilde Q_3] \;=\; [\sigma_t(\tilde Q_3)],
\qquad
\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}^{1/2} \;=\; L_{e^{-H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}/2}}\,R_{e^{H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}/2}} .
$$
Every factor in these displays is a Hermitian function of $H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}$; the two exponentials are mutually inverse, and both are Hermitian.

The **Tomita operator**
$$
S_{\tilde{Ϛ}_{\Psi}}(\tilde Q_3) \;=\; \tilde Q_3^{*}
$$
is anti-linear with $S_{\tilde{Ϛ}_{\Psi}}^2=1$. Its polar decomposition
$$
S_{\tilde{Ϛ}_{\Psi}} \;=\; J_{\tilde{Ϛ}_{\Psi}}\,\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}^{1/2}
$$
defines the **modular conjugation** $J_{\tilde{Ϛ}_{\Psi}}$, anti-unitary with $J_{\tilde{Ϛ}_{\Psi}}^2=1$. On the algebra it reads
$$
J_{\tilde{Ϛ}_{\Psi}}(\tilde Q_3) \;=\; e^{-H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}/2}\,\tilde Q_3^{*}\,e^{H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}/2},
$$
again built from Hermitian factors. The conjugation reverses the modular operator,
$$
J_{\tilde{Ϛ}_{\Psi}}\,\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}\,J_{\tilde{Ϛ}_{\Psi}}\,\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}} \;=\; 1,
$$
and conjugates the scalar imaginary, $J_{\tilde{Ϛ}_{\Psi}}\,i\,J_{\tilde{Ϛ}_{\Psi}}=-i$.

Two facts are standard and were verified explicitly:

1. **Positivity and spectrum.** $\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}>0$, and its spectrum in the operator basis $\{e_t,\vec e_x,\vec e_y,\vec e_z\}$ is the set of ratios $\eta_i/\eta_j$ of the eigenvalues of $\tilde{Ϛ}_{\Psi}$, so $\det\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}=1$.
2. **The modular conjugation.** $J_{\tilde{Ϛ}_{\Psi}}^2=1$, $J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}=1$, $J_{\tilde{Ϛ}_{\Psi}}iJ_{\tilde{Ϛ}_{\Psi}}=-i$, and $J_{\tilde{Ϛ}_{\Psi}}$ is anti-unitary for the GNS inner product.

Numerically, for a full-rank Hermitian $\tilde{Ϛ}_{\Psi}$ with eigenvalues $(0.17984,0.82016)$ the operator $\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}=L_{e^{-H_{\mathrm{modular}}}}R_{e^{H_{\mathrm{modular}}}}$ was verified self-adjoint and positive on the four basis elements and on a generic element, and $J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}-1=0$ to machine precision.

This is the Hermitian form of the finite-dimensional Tomita–Takesaki structure. The ordinary statements are recovered without change of value: the flow $\sigma_t$ is the modular automorphism group, $\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}$ is its positive generator, and $J_{\tilde{Ϛ}_{\Psi}}$ is the modular conjugation. What changes is the writing: the state enters only through the Hermitian modular Hamiltonian $H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}$, and the two factors $e^{-H_{\mathrm{modular}}}$ and $e^{H_{\mathrm{modular}}}$ are Hermitian functions of $H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}$, so no non-Hermitian element is used at any point.

The **modular Hamiltonian** carries the thermal interpretation. For the Gibbs state of a Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}\in\mathbb{B}_{\Psi}$ one has $\tilde{Ϛ}_{\Psi} = \exp(-\beta H)/Z$ with $Z=2\,\mathrm{S}\exp(-\beta H)$ and therefore
$$
H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}} = \beta\tilde H_{\Psi,\mathrm{ham}} + (\log Z)\,e_t,
$$
a Hermitian element whose scalar part carries the free energy, exactly as *The Partition Function in Biquaternionic Form* records. The GNS construction is silent about $\beta$ and $\tilde H_{\Psi,\mathrm{ham}}$; it supplies the modular operator and the modular Hamiltonian for whatever state it is handed, and the thermal articles supply the state.

Two limits deserve a line. For the **pure vacuum** state $\tilde{Ϛ}_{\Psi}=\tilde\Pi_{\mathrm{id},++}$ the state is not invertible — it is a zero divisor — so $H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}=-\log\tilde{Ϛ}_{\Psi}$ has no finite value: it diverges on the kernel of $\tilde{Ϛ}_{\Psi}$. The GNS vector is cyclic but not separating, because the radical is nontrivial, so the Tomita–Takesaki theorem does not apply and there is no modular flow to speak of. The finite-dimensional statement is that the modular structure belongs to the *interior* of the Bloch ball, where $\tilde{Ϛ}_{\Psi}$ has full rank and the GNS vector is separating, and it degenerates on the boundary.

## The Trace State and the Canonical State of the Algebra

One state of $\mathbb{B}$ is distinguished by the algebra rather than by a dynamics: the **trace state**
$$
\tau(\tilde Q_3) \;=\; \mathrm{S}(\tilde Q_3).
$$
The name is the one a matrix algebra gives its tracial state, and here the trace of the $2\times2$ image over $2$ is the scalar part, $\operatorname{tr}(\mathsf M_2\tilde Q_3)/2=\mathrm{S}(\tilde Q_3)$. It is the unique tracial state — the unique state with $\tau(\tilde Q_3\tilde Q_1)=\tau(\tilde Q_1\tilde Q_3)$ for all $\tilde Q_3,\tilde Q_1$ — and it is invariant under every inner automorphism; for a $*$-unitary $\tilde Q$ the invariance reads
$$
\tau(\tilde U\tilde Q_3\tilde U^{*})=\tau(\tilde Q_3).
$$
Its GNS space is the whole algebra with the Hilbert–Schmidt inner product, and its representation is the regular representation,
$$
\pi_\tau(\tilde Q_3)\tilde Q_1 = \tilde Q_3\tilde Q_1 ,
$$
so every element of the algebra appears as a "state" in the reconstruction. The trace state is maximally mixed, and its modular Hamiltonian is the central element $H_{\mathrm{modular},\tau}=(\ln 2)e_t$: the implementing $*$-unitary is a central phase, so the flow is trivial, $\sigma_t=\mathrm{id}$, with $\mathcal{M}_\tau=1$, and $J_\tau$ is the involution $[\tilde Q_3]\mapsto[\tilde Q_3^{*}]$.

The trace state plays for $\mathbb{B}$ the role that the vacuum plays for a field algebra: it is the reference state relative to which the algebra's own structure is displayed. Its two differences from the vacuum are worth naming. It is **mixed**, so its representation is reducible, and it is **not null**, so its modular structure exists. The two reference states are thus at opposite ends of the state space:
$$
\tilde{Ϛ}_{\Psi,\text{vac}} = \tilde Q_{\mathrm{id}}(\vec u) \ \ (\text{pure, null, irreducible GNS}),
\qquad
\tilde{Ϛ}_{\Psi,\text{tr}} = \tfrac12 e_t \ \ (\text{mixed, invertible, regular GNS}).
$$
Every other state lies between them in the Bloch ball; the GNS dimension is two on the pure boundary and four in the interior, so it jumps at the boundary and is constant inside.

## A State from a Measure, and the Fourier Route

Every state of this article has been written down as a density matrix. For a translation-invariant theory a state has a second description, arriving from harmonic analysis rather than from the algebra, and it is the description the field states of the framework actually use.

**The classical statement.** Let $G$ be a locally compact abelian group with dual group $G^{\vee}$ and characters $\xi$. A continuous function $\xi_{\mathrm{scl}} : G \to \mathbb{C}$ is **positive definite** when

$$
\sum_{\imath,l} \bar c_{\imath} c_l \, \xi_{\mathrm{scl}}(g_{\imath} - g_l) \ge 0
$$

for every finite set of points and coefficients, and **normalised** when $\xi_{\mathrm{scl}}(0)=1$. The theorem of Bochner states that a continuous, normalised, positive-definite $\xi_{\mathrm{scl}}$ is the Fourier transform of a unique probability measure on the dual group:

$$
\xi_{\mathrm{scl}}(g) = \int_{G^{\vee}} \xi(g) \, d\mu(\xi).
$$

The same data is a **state**: the functional

$$
\omega_{\mathrm{scl},\xi}(f) = \int_G f(g) \, \xi_{\mathrm{scl}}(g) \, dg
$$

is linear, positive, and normalised on the convolution algebra of $G$, and the GNS construction applied to it returns $L^2(G^{\vee},\mu)$, with the convolution algebra acting by multiplication by the Fourier transform and the constant function as cyclic vector. Fourier inversion *is* the reconstruction, so "a normalised positive functional is a state" and "a normalised positive-definite function is the Fourier transform of a measure" are two interpretations of one theorem. The positivity that this article assumes of a state and the positive definiteness that the classical theorem assumes of a characteristic function are therefore one condition, and a state of a translation-invariant theory need not be exhibited as an element of an algebra at all: the measure is the state, and the density matrix is its transform.

**Where the framework departs from it.** A state is $\mathbb{C}$-valued, and the framework's own harmonic analysis does not deliver one directly. The transform of a measure in the biquaternion algebra is $\mathbb{B}$-valued, and the algebra's norm is not positive definite — the norm of the central imaginary unit is $\langle i\rangle_{\natural}=-1$ — so a biquaternion-valued transform of a measure is not a positive-definite function and the classical theorem has no source there. That object *is* positive definite under a definite Hermitian pairing, and the pairing is the one this article already uses, $\langle \tilde Q_3,\tilde Q_1\rangle_\omega = 2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\,\tilde Q_3^{*}\tilde Q_1)$. The measure route and the GNS route therefore meet on the Hermitian pairing, and the biquaternion norm is used by neither. The computation is in *Biquaternion Continuous Harmonic Analysis*, in the section on the transform of a measure; the quaternion statement, where the norm is definite and the classical positivity does hold, is in *Quaternion Harmonic Analysis*.

## What Is Established and What Is Interpretation

**Established (theorem).**
- The GNS theorem: a state determines a Hilbert space, an irreducible-or-reducible representation, and a cyclic vector, uniquely up to $*$-unitary equivalence; purity is irreducibility.
- For an abelian group, Bochner's theorem: a continuous normalised positive-definite function is the Fourier transform of a unique probability measure, and it is a state on the convolution algebra whose GNS reconstruction is $L^2$ of that measure.
- The finite-dimensional Hermitian Tomita–Takesaki structure: $H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}=-\log\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$, $\sigma_t(\tilde Q_3)=U_t\tilde Q_3U_t^{*}$ with $U_t=e^{-itK}$, $\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}=L_{e^{-H_{\mathrm{modular}}}}R_{e^{H_{\mathrm{modular}}}}$, $S_{\tilde{Ϛ}_{\Psi}}(\tilde Q_3)=\tilde Q_3^{*}$, $S_{\tilde{Ϛ}_{\Psi}}=J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}^{1/2}$, and $J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}=1$.

**Established (algebra).**
- The states of $\mathbb{B}$ are the density matrices; the state space is the Bloch ball, with the pure states on the Bloch sphere and the trace state at the centre.
- The GNS space of a state $\tilde{Ϛ}_{\Psi}$ is $\mathbb{B}/\mathcal{N}_{\tilde{Ϛ}_{\Psi}}$ with dimension $2\,\mathrm{rank}\,\tilde{Ϛ}_{\Psi}$; it is two-dimensional for a pure state and four-dimensional for every full-rank (mixed) state. The vacuum state gives the minimal left ideal $\mathbb{B}\tilde\Pi_{\mathrm{id},++}\cong\mathbb{C}^2$; the trace state gives $\mathbb{B}\cong\mathbb{C}^4$.
- The vacuum's GNS representation is irreducible, the trace state's is the regular representation and is reducible.
- The ladder operator lies in the radical of the vacuum state, so the GNS vacuum is annihilated by it.
- The modular Hamiltonian $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ lies in $\mathbb{B}_{\Psi}$.

**Interpretation.**
- That the GNS reconstruction gives the one-particle module its operational meaning — the module is what a vacuum state reconstructs — is an interpretation of the theorem in this framework; the theorem itself is standard.
- That the modular Hamiltonian's location in $\mathbb{B}_{\Psi}$ provides a structural interpretation of the thermal state is the interpretive step taken by the KMS and modular articles; this article only supplies the algebraic fact.

**Open.**
- Whether the GNS construction of a *field* state, on the infinite-dimensional mode algebra, can be organized by the biquaternion algebra's fiber structure is open; the algebra hosts one mode, and the field algebra is a module over it.
- Whether the jump in GNS dimension at the pure boundary — two on the Bloch sphere, four in its interior — has a **physical interpretation** beyond the irreducibility/reducibility split is not settled here.
- Whether a Fourier route to the framework's states can be stated in the algebra's own terms is open. The transform of a measure in $\mathbb{B}$ is not positive definite, since the norm is indefinite ($\langle i\rangle_{\natural}=-1$, as *Biquaternion Continuous Harmonic Analysis* records), so the classical theorem has no source there; the states of this article use the Hermitian pairing instead, and whether that pairing admits a theorem of the same shape is not known.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the state's GNS vector, and the projection read is the value the state fixes.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

For the biquaternion algebra $\mathbb{B}\cong M_2(\mathbb{C})$ the Hermitian GNS construction is fully explicit. A state is a density matrix $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ with $|\vec s_{\Psi}|\le1$; its GNS Hilbert space is
$$
\mathcal{H}_{\tilde{Ϛ}_{\Psi}} = \mathbb{B}\big/\mathcal{N}_{\tilde{Ϛ}_{\Psi}},
\qquad
\langle \tilde Q_3,\tilde Q_1\rangle_{\tilde{Ϛ}_{\Psi}}=2\,\mathrm{S}\big(\tilde{Ϛ}_{\Psi}\,\tilde Q_3^{*}\tilde Q_1\big),
\qquad
\pi_{\tilde{Ϛ}_{\Psi}}(\tilde Q_3)[\tilde Q_1]=[\tilde Q_3\tilde Q_1],
\qquad
\Omega_{\tilde{Ϛ}_{\Psi}}=[e_t],
$$
of complex dimension $2\,\mathrm{rank}\,\tilde{Ϛ}_{\Psi}$.
For the **vacuum** $\tilde{Ϛ}_{\Psi}=\tilde\Pi_{\mathrm{id},++}$ the dimension is two, the space is the carrier $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ — the one-particle spinor module — and the representation is irreducible; the annihilation operator lies in the radical, so the reconstructed vacuum vector is annihilated by the ladder, which is the GNS form of the mode condition. For the **trace state** $\tilde{Ϛ}_{\Psi}=\tfrac12e_t$ the dimension is four, the space is the whole algebra with the Hilbert–Schmidt inner product, and the representation is the regular one. Pure states are the Bloch sphere, mixed states the interior, and the trace state the unique tracial state at the centre.

The construction carries the finite-dimensional Hermitian Tomita–Takesaki structure: the modular Hamiltonian is $H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}=-\log\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$, the modular flow is $\sigma_t(\tilde Q_3)=U_t\tilde Q_3U_t^{*}$ with $U_t=e^{-itH_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}}$, the modular operator is $\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}=L_{e^{-H_{\mathrm{modular}}}}R_{e^{H_{\mathrm{modular}}}}$, and the modular conjugation satisfies $J_{\tilde{Ϛ}_{\Psi}}^2=1$ and $J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}J_{\tilde{Ϛ}_{\Psi}}\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}=1$. The parameters are Hermitian ($H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}$) or $*$-unitary ($U_t=e^{-itH_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}}$ and $\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}^{it}$), so their inverses are their adjoints; the two exponentials $e^{-H_{\mathrm{modular}}}$ and $e^{H_{\mathrm{modular}}}$ are both Hermitian functions of $H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}$. For a Gibbs state $H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}=\beta\tilde H_{\Psi,\mathrm{ham}}+(\log Z)e_t$. The modular structure exists on the interior of the Bloch ball where the state is invertible and degenerates on the pure boundary, where the state is a zero divisor.

A state has a second description, from harmonic analysis. For an abelian group a continuous normalised positive-definite function is the Fourier transform of a unique probability measure, the same function is the state functional on the convolution algebra, and its GNS reconstruction is $L^2(G^{\vee},\mu)$, with Fourier inversion as the reconstruction. The biquaternion-valued transform of a measure is not such a function, because the algebra's norm is indefinite — the norm of the central imaginary unit is $\langle i\rangle_{\natural}=-1$ — and the definite object is the Hermitian pairing $2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\tilde Q_3^{*}\tilde Q_1)$, which is the inner product this article uses.

The Hermitian GNS construction supplies the bridge from the vacuum state of *The Biquaternion Vacuum as a Minimal Idempotent* to the operator-algebraic tools of the articles that follow: the reconstructed module carries the mode algebra, the cyclic vector carries the contraction, and the modular Hamiltonian carries the thermal structure.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, central |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material and informational sectors |
| $\omega(\tilde Q_3)=2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\tilde Q_3)$ | State: Hermitian pairing with a density matrix |
| $\xi_{\mathrm{scl}}$, $\mu$ | Continuous normalised positive-definite function on an abelian group, and the probability measure of Bochner's theorem with $\xi_{\mathrm{scl}}=\int\xi\,d\mu$; the state $\omega_{\mathrm{scl},\xi}(f)=\int f\xi_{\mathrm{scl}}$ on the convolution algebra has GNS space $L^2(G^{\vee},\mu)$ |
| $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ | Density matrix of a state; $\lvert\vec s_{\Psi}\rvert\le1$ |
| $\tilde Q_{\mathrm{id}}(\vec u)=\tfrac12(e_t+i\vec u)$ | Pure state (minimal idempotent, Bloch sphere) |
| $\tau(\tilde Q_3)=\mathrm{S}(\tilde Q_3)$ | Trace state; unique tracial state; Bloch centre |
| $\langle\tilde Q_3,\tilde Q_1\rangle_\omega=\omega(\tilde Q_3^{*}\tilde Q_1)$ | GNS inner product |
| $\mathcal{N}_\omega=\{\tilde Q_3:\omega(\tilde Q_3^{*}\tilde Q_3)=0\}$ | Radical of the state |
| $\mathcal{H}_\omega=\mathbb{B}/\mathcal{N}_\omega$ | GNS Hilbert space |
| $\pi_\omega(\tilde Q_3)[\tilde Q_1]=[\tilde Q_3\tilde Q_1]$ | GNS (left-regular) representation |
| $\Omega_\omega=[e_t]$ | Cyclic (vacuum) vector |
| $\dim_\mathbb{C}\mathcal{H}_{\tilde{Ϛ}_{\Psi}}=2\,\mathrm{rank}\,\tilde{Ϛ}_{\Psi}$ | GNS dimension ($2$ pure, $4$ full-rank/mixed) |
| $H_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}=-\log\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ | Modular Hamiltonian (Hermitian) |
| $U_t=e^{-itH_{\mathrm{modular},\tilde{Ϛ}_{\Psi}}}$ | $*$-Unitary parameter of the modular flow, $U_t^{*}=U_{-t}$ |
| $\sigma_t(\tilde Q_3)=U_t\tilde Q_3U_t^{*}$ | Modular flow (Hermitian pair) |
| $\mathcal{M}_{\tilde{\mathrm{Ϛ}}_{\Psi}}=L_{e^{-H_{\mathrm{modular}}}}R_{e^{H_{\mathrm{modular}}}}$ | Modular operator (positive, self-adjoint) |
| $S_{\tilde{Ϛ}_{\Psi}}(\tilde Q_3)=\tilde Q_3^{*}$ | Tomita operator |
| $J_{\tilde{Ϛ}_{\Psi}}(\tilde Q_3)=e^{-H_{\mathrm{modular}}/2}\tilde Q_3^{*}e^{K/2}$ | Modular conjugation, $J^2=1$, $J\mathcal{M}_{\mathrm{mod}} J\mathcal{M}_{\mathrm{mod}}=1$ |
| $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y)$ | Single-mode annihilation operator (in the radical of the vacuum state) |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{S}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{S}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{S}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- I. M. Gelfand and M. A. Naimark, "On the imbedding of normed rings into the ring of operators in Hilbert space," *Matematicheskii Sbornik* **12** (1943) 197–217, for the original reconstruction theorem.
- I. E. Segal, "Irreducible representations of operator algebras," *Bulletin of the American Mathematical Society* **53** (1947) 73–88, for the cyclic-vector form of the construction.
- S. Bochner, "Monotone Funktionen, Stieltjessche Integrale und harmonische Analyse," *Mathematische Annalen* **108** (1933) 378–410, for the theorem that a continuous normalised positive-definite function on an abelian group is the Fourier transform of a measure, which is the second description of a state recorded above.
- R. Haag, *Local Quantum Physics: Fields, Particles, Algebras* (Springer, 1996), for the GNS construction in quantum field theory and the role of the vacuum state.
- O. Bratteli and D. W. Robinson, *Operator Algebras and Quantum Statistical Mechanics*, Vol. 1 (Springer, 1987), for states, purity, irreducibility, and the GNS theorem.
- M. Takesaki, *Tomita's Theory of Modular Hilbert Algebras and Its Applications* (Springer, 1970), for the modular operator and modular conjugation.
- R. Haag, N. M. Hugenholtz, and M. Winnink, "On the equilibrium states in quantum statistical mechanics," *Communications in Mathematical Physics* **5** (1967) 215–236, for the KMS property of the modular flow of a thermal state.
- G. G. Emch, *Algebraic Methods in Statistical Mechanics and Quantum Field Theory* (Wiley, 1972), for the finite-dimensional and quasilocal forms of the construction.
- S. Georgiev, J. Morais, H_{\mathrm{modular}}. I. Kou, and W. Sprößig, "Bochner–Minlos theorem and quaternion Fourier transform," in *Quaternion and Clifford–Fourier Transforms and Wavelets*, Trends in Mathematics (Springer, 2013), 105–120, for the quaternion form of the Fourier route to a state, and for the transform of a measure that *Biquaternion Continuous Harmonic Analysis* shows is not positive definite in the biquaternion algebra — the reason the states here are built on the Hermitian pairing.
- R. V. Kadison and J. R. Ringrose, *Fundamentals of the Theory of Operator Algebras*, Vol. I (Academic Press, 1983), for positivity, radicals, and the classification of states by their support projectors.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the matrix structure of $\mathbb{B}$ underlying the explicit computations.
- Companion articles: [The Biquaternion Vacuum as a Minimal Idempotent](the-biquaternion-vacuum-as-a-minimal-idempotent.html), for the pure state whose GNS reconstruction is irreducible; [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html), for the mode algebra and the one-mode truncation; [The KMS Condition and the Biquaternion Framework](the-kms-condition-and-the-biquaternion-framework.html), for the modular Hamiltonian in $\mathbb{B}_{\Psi}$ and the thermal interpretation; [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), for the density-matrix calculus and the Bloch ball; [The Partition Function in Biquaternionic Form](the-partition-function-in-biquaternionic-form.html), for the explicit Gibbs-state form of the modular Hamiltonian; [The Hermitian Tomita–Takesaki Theory under the Biquaternion Framework](the-hermitian-tomita-takesaki-theory-under-the-biquaternion-framework.html), for the operator theory behind the modular flow; [Biquaternion Continuous Harmonic Analysis](../articles_maths/biquaternion-continuous-harmonic-analysis.html), for the transform of a measure and the failure of the norm positivity that makes the Hermitian pairing the state pairing here; [Quaternion Harmonic Analysis](../articles_maths/quaternion-harmonic-analysis.html), for the quaternion transform whose norm is definite and whose transform of a measure is positive definite.
