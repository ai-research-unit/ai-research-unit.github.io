# __Spin-1/2 Quantum Physics in Biquaternionic Form__

----> <a href="../articles_physics_simplified/spin-1-2-quantum-physics-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ is isomorphic, as an algebra, to the algebra $M_2(\mathbb{C})$ of $2 \times 2$ complex matrices ([Matrix Representations Conventions](matrix-representations-conventions.html)). This is a structural fact: two algebras that are isomorphic have the same abstract structure, and any statement about one translates into a statement about the other.

$M_2(\mathbb{C})$ is also, mathematically, the algebra of observables of a two-state quantum system. Its Hermitian elements are the observables of a spin-1/2 particle, and the state space on which it acts is the two-dimensional complex vector space $\mathbb{C}^2$.

The consequence is a structural identification:

> The biquaternion algebra $\mathbb{B}$ contains the complete algebraic structure of a spin-1/2 quantum-mechanical system.


This article develops the identification in detail. It is not an article about new physics: the physics it describes (spin-1/2 quantum physics) is standard and well established. The article is about where this standard physics lives within the biquaternion algebra, and what structural features of the biquaternion framework it reveals.

The article is organized as follows. First the two-state system of quantum physics is recalled. Then the isomorphism $\mathbb{B} \cong M_2(\mathbb{C})$ is stated explicitly. Then the identification of $\mathbb{B}_{\Psi}$ with the observables is given, and the idempotents with the states. Then the plain form is stated as the Born rule, with the pairing formula as its $2\times2$ reading. Then the relation to the four-vector space $\mathbb{B}_{\Phi}$ is discussed. The article closes with a summary of what the biquaternion framework does and does not contain.

The conventions are those of the companion articles: the quaternion basis is $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_{\imath}^2 = -e_t$, the scalar imaginary is $i$, and the four fixed-point subspaces are $\mathbb{C}_\mathbb{B}, \mathbb{H}_\mathbb{B}, \mathbb{B}_{\Psi}, \mathbb{B}_{\Phi}$.

## The Two-State System in Quantum Physics

A **two-state quantum system** is a quantum system whose state space is a two-dimensional complex Hilbert space $\mathcal{H} \cong \mathbb{C}^2$. Equivalently, the pure states are rays in $\mathbb{C}^2$, and the observables are Hermitian operators on $\mathbb{C}^2$.

### States

A pure state is a ray of the module $\mathbb{C}^2$, represented by a unit module vector $v_\Xi \in \mathbb{C}^2$ up to a global phase. In the density matrix formalism, the pure state is represented by the rank-1 idempotent

$$
\rho_{\mathrm{sp}} = \widetilde Q_{\mathrm{id}}(\tilde\Xi) = v_\Xi v_\Xi^{*},
$$

which satisfies $\rho_{\mathrm{sp}}^2 = \rho_{\mathrm{sp}}$ (idempotent), $\rho_{\mathrm{sp}}^\dagger = \rho_{\mathrm{sp}}$ (Hermitian), and $2\,\mathrm{Sc}(\rho_{\mathrm{sp}}) = 1$.

A general (mixed) state is a positive semidefinite Hermitian operator with trace 1. The pure states are the extreme points of the convex set of states.

### Observables

An observable is a Hermitian operator $A$ on $\mathbb{C}^2$. In the Pauli basis, every Hermitian operator has the form

$$
A = a_0 I_2 + a_1 \sigma_1 + a_2 \sigma_2 + a_3 \sigma_3,
$$

with $a_0, a_1, a_2, a_3 \in \mathbb{R}$, where $\sigma_1, \sigma_2, \sigma_3$ are the Pauli matrices:

$$
\sigma_1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \qquad \sigma_2 = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}, \qquad \sigma_3 = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}.
$$

The observables form a real 4-dimensional vector space, closed under addition and multiplication by real scalars, but not under complex multiplication.

### The Born Rule

For a state $\rho$ and an observable $A$, the expectation value is

$$
\langle A \rangle_\rho = \mathrm{tr}(\rho A).
$$

For a pure state $\rho_{\mathrm{sp}} = \widetilde Q_{\mathrm{id}}(\tilde\Xi)$ and an observable $A$, this reduces to $2\,\mathrm{Sc}(\rho_{\mathrm{sp}}A)$.

### Spin-1/2

The spin-1/2 system is the specific physical realization of a two-state system in which the observables are the spin components

$$
S_{\imath} =\frac{1}{4\pi}\sigma_{\imath}, \qquad k=1,2,3.
$$

The state space is the spinor space $\mathbb{C}^2$, and the spin states are the eigenstates of $\vec S\cdot\vec u$ for a unit vector $\vec u$. The spin-up and spin-down projectors along the direction $\vec u$ are

$$
\tilde\Pi_{\mathrm{id},++,\vec u} = \frac{1}{2}\left(I_2 + \vec u\cdot\boldsymbol{\sigma}\right),\qquad
\tilde\Pi_{\mathrm{id},--,\vec u} = \frac{1}{2}\left(I_2 - \vec u\cdot\boldsymbol{\sigma}\right).
$$

These are Hermitian, idempotent, and of trace 1. They are the pure-state projectors of the spin system.

The group of spin rotations is $SU(2)$, which acts on the spinor space $\mathbb{C}^2$ and is the double cover of the rotation group $SO(3)$.

## The Biquaternion Algebra as $M_2(\mathbb{C})$

### The Isomorphism

The biquaternion algebra is isomorphic to $M_2(\mathbb{C})$, as [Matrix Representations Conventions](matrix-representations-conventions.html) sets out:

$$
\boxed{\;\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H} \cong M_2(\mathbb{C})\;}.
$$

An explicit isomorphism, consistent with the quaternion multiplication rules of the algebra, is given by

$$
e_t \mapsto I_2, \qquad \vec e_x \mapsto -i\sigma_1, \qquad \vec e_y \mapsto -i\sigma_2, \qquad \vec e_z \mapsto -i\sigma_3, \qquad i \mapsto iI_2,
$$

where $i$ on the left is the scalar imaginary of $\mathbb{B}$ and $i$ on the right is the complex unit in $M_2(\mathbb{C})$.

It is useful to verify that this is indeed an isomorphism of algebras. The quaternion units satisfy $\vec e_{\imath}^2 = -e_t$ and $\vec e_{\imath} \vec e_{\jmath} = \epsilon_{\imath\jmath k} \vec e_{\imath}$ for ${\imath} \neq \jmath$. Under the map:

$$
\vec e_{\imath}^2 \mapsto (-i\sigma_{\imath})^2 = -\sigma_{\imath}^2 = -I_2 = -e_t,
$$

$$
\vec e_x \vec e_y \mapsto (-i\sigma_1)(-i\sigma_2) = (-i)^2 \sigma_1 \sigma_2 = -\sigma_1 \sigma_2 = -i\sigma_3 = \vec e_z.
$$

So the map preserves the multiplication rules. The scalar imaginary $i$ maps to $iI_2$, which satisfies $(iI_2)^2 = -I_2$ and commutes with all $(-i\sigma_{\imath})$. Both properties are required.

### The Two Subspaces Under the Isomorphism

Under this isomorphism, the fixed-point subspaces of the algebra acquire concrete matrix forms.

**Hermitian subspace $\mathbb{B}_{\Psi}$.** A general element is $\tilde H_\Psi= h_t e_t + i h'_x \vec e_x + i h'_y \vec e_y + i h'_z \vec e_z$ with $h_{\imath} \in \mathbb{R}$. Under the isomorphism:

$$
\tilde H_\Psi \mapsto h_t I_2 + h'_x \sigma_1 + h'_y \sigma_2 + h'_z \sigma_3.
$$

This is a Hermitian $2 \times 2$ matrix. So $\mathbb{B}_{\Psi}$ is isomorphic to the space of Hermitian operators on $\mathbb{C}^2$.

Anti-Hermitian subspace $\mathbb{B}_{\Phi}$. A general element is $\tilde{Q} = i x_0 e_t + x_1 \vec e_x + x_2 \vec e_y + x_3 \vec e_z$ with $x_{\imath} \in \mathbb{R}$. Under the isomorphism:

$$
\tilde{Q} \mapsto i x_0 I_2 - i x_1 \sigma_1 - i x_2 \sigma_2 - i x_3 \sigma_3 = i\left(x_0 I_2 - x_1\sigma_1 - x_2\sigma_2 - x_3\sigma_3\right).
$$

This is $i$ times a Hermitian matrix, i.e., an anti-Hermitian matrix. So $\mathbb{B}_{\Phi}$ is isomorphic to the space of anti-Hermitian operators on $\mathbb{C}^2$.

Real quaternion subspace $\mathbb{H}_\mathbb{B}$. A general element is $\tilde{Q} = q_t e_t + q_x \vec e_x + q_y \vec e_y + q_z \vec e_z$ with $q_{\imath} \in \mathbb{R}$. Under the isomorphism:

$$
\tilde{Q} \mapsto q_t I_2 - i q_x\sigma_1 - i q_y\sigma_2 - i q_z\sigma_3 = \begin{pmatrix} q_t - i q_z & -i(q_x - i q_y) \\ -i(q_x + i q_y) & q_t + i q_z \end{pmatrix}.
$$

This is a four-real-dimensional subspace of $M_2(\mathbb{C})$: the span of $I_2, i\sigma_1, i\sigma_2, i\sigma_3$, equivalently the matrices of the form $\begin{pmatrix} x & -\bar{y} \\ y & \bar{x} \end{pmatrix}$ with $x, y \in \mathbb{C}$. It is a subalgebra isomorphic to $\mathbb{H}$. It is not the full algebra $M_2(\mathbb{C})$: the full algebra is the image of the whole of $\mathbb{B}$ (eight real dimensions), obtained by letting all four coefficients be complex.

## The Observables

The identification of $\mathbb{B}_{\Psi}$ with the observables is direct.

**Statement.** The Hermitian subspace $\mathbb{B}_{\Psi}$ is isomorphic, as a real vector space, to the space of observables of a spin-1/2 quantum system.

Proof. Under the isomorphism of the previous section, an element $\tilde H_\Psi \in \mathbb{B}_{\Psi}$ with components $(h_t, h'_x, h'_y, h'_z)$ maps to the Hermitian matrix $h_t I_2 + h'_x\sigma_1 + h'_y\sigma_2 + h'_z\sigma_3$. This is exactly the general Hermitian operator on $\mathbb{C}^2$, which is the general observable of a two-state quantum system.

### Corollaries

Real dimension. $\mathbb{B}_{\Psi}$ has real dimension 4, matching the dimension of the space of Hermitian $2\times 2$ matrices. This is the same as the dimension of the space of observables of a two-state system.

Basis. The four elements $e_t, i\vec e_x, i\vec e_y, i\vec e_z$ of $\mathbb{B}_{\Psi}$ map to $I_2, \sigma_1, \sigma_2, \sigma_3$ respectively. These are the standard generators of the observable algebra.

The identity and the traceless part. The scalar part $h_t e_t$ maps to the identity component $h_t I_2$, which is the "trivial" observable. The vector part $i(h'_x \vec e_x + h'_y \vec e_y + h'_z \vec e_z)$ maps to the scalar-free part $h'_x\sigma_1 + h'_y\sigma_2 + h'_z\sigma_3$. The trace of an element of $\mathbb{B}_{\Psi}$ is $2 h_t$ (twice the scalar part), which corresponds to the trace of the matrix.

## The Idempotents as Pure States

The idempotents of $\mathbb{B}_{\Psi}$ are the pure-state idempotents of the spin-1/2 system.

**Statement.** The idempotents of $\mathbb{B}_{\Psi}$ are exactly the elements

$$
\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}\left(e_t + \vec u i\right),
,\qquad 
\tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}\left(e_t - \vec u i\right),
$$

where $\vec u = u_x \vec e_x + u_y \vec e_y + u_z \vec e_z$ is a unit pure real quaternion, $u_x^2 + u_y^2 + u_z^2 = 1$.

Properties. Each such $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ satisfies:

1. Hermitian: $\tilde\Pi_{\mathrm{id},++}^{*} = \tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{*} = \tilde\Pi_{\mathrm{id},--}$, since $\tilde\Pi_{\mathrm{id},++} \in \mathbb{B}_{\Psi},\quad \tilde\Pi_{\mathrm{id},--} \in \mathbb{B}_{\Psi}$.
2. Idempotent: $\tilde\Pi_{\mathrm{id},++}^2 = \tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^2 = \tilde\Pi_{\mathrm{id},--}$.
3. Normalised: $\langle\tilde\Pi_{\mathrm{id},++},e_t\rangle_{*} = \tfrac12\langle e_t\rangle,\quad \langle\tilde\Pi_{\mathrm{id},--},e_t\rangle_{*} = \tfrac12\langle e_t\rangle$ (the reduction reads this as $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}) = 2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}) = 1,\quad 2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}) = 2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}) = 1$).
4. Rank one: in the matrix representation, $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ maps to a rank-1 projection matrix.

Proof. The idempotent form follows from the standard classification of the algebra's idempotents: every idempotent of $\mathbb{B}$ is $\tfrac{1}{2}(e_t \pm \tilde{Ζ} i)$ with $\tilde{Ζ}$ a root of $-1$. The idempotents in $\mathbb{B}_{\Psi}$ correspond to the "real roots" $\tilde{Ζ} = \pm \vec u$ with $\vec u$ a unit pure real quaternion. The Hermitian, idempotent and normalisation properties are direct computations.

Identification with spin projectors. Under the isomorphism, $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ maps to

$$
\tilde\Pi_{\mathrm{id},++} \mapsto \frac{1}{2}\left(I_2 + u_x\sigma_1 + u_y\sigma_2 + u_z\sigma_3\right) = \frac{1}{2}\left(I_2 + \vec u\cdot\boldsymbol{\sigma}\right).
,\qquad 
\tilde\Pi_{\mathrm{id},--} \mapsto \frac{1}{2}\left(I_2 - u_x\sigma_1 - u_y\sigma_2 - u_z\sigma_3\right) = \frac{1}{2}\left(I_2 - \vec u\cdot\boldsymbol{\sigma}\right).
$$

This is exactly the spin projectors $\tilde\Pi_{\mathrm{id},++,\vec u}$ and $\tilde\Pi_{\mathrm{id},--,\vec u}$ onto the spin-up or spin-down state along the direction $\vec u$.

So every spin-1/2 pure state corresponds to exactly one idempotent of $\mathbb{B}_{\Psi}$, and vice versa.

## The Hermitian Form as the Born Rule

The expectation value of an observable in a state is given by the normalised Hermitian form.

**Statement.*** For an idempotent $\tilde Q_{\mathrm{id}} \in \mathbb{B}_{\Psi}$ (a pure state) and a Hermitian element $\tilde H_\Psi\in \mathbb{B}_{\Psi}$ (an observable), the quantity
$$
\boxed{\;\langle \tilde H_\Psi \rangle_{\tilde Q_{\mathrm{id}}} = \frac{\langle\tilde Q_{\mathrm{id}},\tilde H_\Psi\rangle_{*}}{\langle\tilde Q_{\mathrm{id}},e_t\rangle_{*}} = 2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})\;}
$$

isis real and is the Born-rule expectation value of $\tilde H_\Psi$ in the state $\tilde Q_{\mathrm{id}}$; in the $2\times2$ image it reads $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*}) = 2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$.Proof. Under the isomorphism, $\tilde Q_{\mathrm{id}}$ maps to the projector $v_\Xi v_\Xi^{*}$ and $\tilde H_\Psi$ maps to the Hermitian matrix $H$. The Hermitian form $\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ maps to $\mathrm{Sc}(v_\Xi v_\Xi^{*} H) = \tfrac12 v_\Xi^{*}Hv_\Xi$; dividing by $\langle\tilde Q_{\mathrm{id}},e_t\rangle_{*}=\tfrac12$ gives $v_\Xi^{*}Hv_\Xi$, which is the standard Born-rule expectation. The biquaternion expression $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ is the same quantity, and the reduction formula is its $2\times2$ reading.

### Example

Take $\vec u = \vec e_z$, so that $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(e_t + \vec e_z i)$ corresponds to the spin-up state along the $z$ axis; the element $i\vec e_z$ is a root of $+1$, $(i\vec e_z)^2 = e_t$, and $\tilde\Pi_{\mathrm{id},++}$ with its complement $\tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(e_t - \vec e_z i)$ are its two associated idempotents. L Let $\tilde H_\Psi= i \vec e_x$ (the spin observable along the $x$ axis).hen

$$
\tilde\Pi_{\mathrm{id},++} \tilde H_\Psi = \tfrac{1}{2}(e_t + \vec e_z i)(i\vec e_x) = \tfrac{1}{2}(i\vec e_x + \vec e_z i \cdot i \vec e_x) = \tfrac{1}{2}(i\vec e_x - \vec e_z \vec e_x) = \tfrac{1}{2}(i\vec e_x - \vec e_y).
$$

Dividing by $\langle\tilde\Pi_{\mathrm{id},++},e_t\rangle_{*}=\tfrac12$, i.e. taking twice the scalar part:

$$
2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++} \tilde H_\Psi^{*}) = 2 \cdot 0 = 0,
$$

which is the correct expectation $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}(\vec e_z)\tilde S_{\Psi,x}) = 0$.

Take instead $\tilde H_\Psi= i\vec e_z$ (the spin observable along the $z$ axis):

$$
\tilde\Pi_{\mathrm{id},++} \tilde H_\Psi = \tfrac{1}{2}(e_t + \vec e_z i)(i\vec e_z) = \tfrac{1}{2}(i\vec e_z + \vec e_z i \cdot i\vec e_z) = \tfrac{1}{2}(i\vec e_z - \vec e_z \vec e_z) = \tfrac{1}{2}(i\vec e_z + e_t).
$$

Dividing by $\langle\tilde\Pi_{\mathrm{id},++},e_t\rangle_{*}=\tfrac12$, i.e. taking twice the scalar part:

$$
2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++} \tilde H_\Psi^{*}) = 2 \cdot \tfrac{1}{2} = 1,
$$

which is the correct expectation $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}(\vec e_z)\tilde S_{\Psi,z}) = 1$ (up to the factor $\frac{1}{4\pi}$, which is absorbed in the normalization).

So the normalised Hermitian form reproduces the standard spin-1/2 expectation values; its $2\times2$ reading is the reduction formula.

## The State Space and the Spinor

### The Spinor Space

The state space of a spin-1/2 particle is the spinor space $\mathbb{C}^2$. It is a complex two-dimensional vector space, i.e., a real four-dimensional vector space.

### The Action of the Algebra

The biquaternion algebra $\mathbb{B} \cong M_2(\mathbb{C})$ acts on the spinor space $\mathbb{C}^2$ by matrix multiplication. The action is complex-linear in the spinor.

The action of $\mathbb{B}$ on $\mathbb{C}^2$ is the fundamental representation of $\mathbb{B}$. In the language of modules, $\mathbb{C}^2$ is the unique irreducible module of $\mathbb{B}$, and every finite-dimensional module is a direct sum of copies of it.

### The Relation to $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$

The subspaces $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ act on the spinor space in specific ways:

- Hermitian elements (in $\mathbb{B}_{\Psi}$) act as Hermitian operators on $\mathbb{C}^2$. These are the observables, whose eigenvalues are real.
- Anti-Hermitian elements (in $\mathbb{B}_{\Phi}$) act as anti-Hermitian operators on $\mathbb{C}^2$. These are the generators of $*$-unitary transformations, whose exponentials give the $*$-unitary group $\mathrm{U}(2)$.

The action of the algebra on the spinor space is the fundamental operation of quantum physics: the observables act on the states, and the generators act on the states to produce the dynamics.

### The Spinor as an Element of a Biquaternion Module

Strictly speaking, the spinor is **not** an element of $\mathbb{B}$ itself; it is an element of the two-dimensional complex module on which $\mathbb{B}$ acts. This module is the fundamental representation of the algebra, and it is one of the two summands in the decomposition of $\mathbb{B}$ as a left module over itself.

The precise identification is:

- $\mathbb{B}$ as a left module over itself decomposes as $\mathbb{B} \cong \mathbb{C}^2 \oplus \mathbb{C}^2$.
- Each summand is a copy of the spinor space.
- The biquaternion algebra acts on each summand by matrix multiplication.

So the spinor space is a summand of the biquaternion algebra viewed as a left module, not a subspace of it in the naive sense. The states of a spin-1/2 system live in this summand, and the algebra acts on them by the module structure.

This is a subtle point, but it is the correct statement. The simpler (and slightly imprecise) formulation is to say that the spinor space is the "fundamental representation" of the algebra, and to identify the states with elements of $\mathbb{C}^2$. The precise statement involves the module decomposition.

## The Rotations and the Boosts

The $*$-unitary biquaternions generate the spin rotation group, and the Hermitian biquaternions generate the boost group.

### $*$-Unitary Biquaternions

A biquaternion $\tilde Q$ is $*$-unitary if $\tilde Q\tilde Q^{*} = e_t$. In the matrix representation, $\tilde Q$ maps to a $*$-unitary matrix. The group of $*$-unitary biquaternions is $\mathrm{U}(2)$.

The subgroup of $\mathrm{U}(2)$ with determinant 1 (in the matrix representation) is $SU(2)$, which is the spin rotation group. It acts on the spinor space $\mathbb{C}^2$ by matrix multiplication, and its action on the material space $\mathbb{B}_{\Phi}$ (by rotor conjugation) is the group of spatial rotations $SO(3)$.

So the **spin rotations of a spin-1/2 particle are realized in the biquaternion framework by the $SU(2)$ subgroup of unit-norm biquaternions**.

### Hermitian Biquaternions

The Hermitian biquaternions in $\mathbb{B}_{\Psi}$ with unit norm are the boost biquaternions $\tilde U = \cosh(\theta_{\mathrm{rap}}/2) + i\sinh(\theta_{\mathrm{rap}}/2)\vec u_{\mathrm b}$, with $\theta_{\mathrm{rap}}$ the rapidity. They generate the Lorentz boosts, and their action on $\mathbb{B}_{\Phi}$ is the rotor conjugation.

In the quantum-mechanical context, the boosts are not $*$-unitary (they are Hermitian, and their squares are not the identity). They correspond to operations that are non-$*$-unitary but still invertible: a boost has unit norm, so it inverts to $\tilde U^{\natural}$, and it represents a reversible change of state — unlike the rank-one idempotent projections, which are not invertible.

The full group of unit-norm biquaternions is $SL(2,\mathbb{C})$, which is the double cover of the proper orthochronous Lorentz group $SO_{+}(1,3)$. It contains $SU(2)$ as the compact subgroup of spatial rotations, and the Hermitian elements as the non-compact set of boosts.

So the biquaternion framework contains:

- $SU(2)$: spin rotations of the quantum system.
- $SL(2,\mathbb{C})$: the full Lorentz group, containing the spin rotations and the boosts.

The quantum-mechanical sector is $SU(2)$; the relativistic extension is $SL(2,\mathbb{C})$.

## The Dirac Equation and the Spinor Field

The identification extends from a single spin-1/2 particle to a **spin-1/2 field** on spacetime.

### The Biquaternionic Dirac Equation

The biquaternion Dirac equation, derived in [The Free Dirac Equation in Biquaternionic Form](the-free-dirac-equation-in-biquaternionic-form.html), is the linear, value-mixing pair

$$
\boxed{\;\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}, \qquad (\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}\;},
$$

where $\tilde{Ξ} = \tilde{Ξ}_{L} + \tilde{Ξ}_{R}$ is a biquaternion-valued field with one component per value, and $m$ is the mass. In the massless case ($m = 0$), the pair decouples into two one-sided equations,

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} = 0,
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 0,
$$

one for each value of the chirality. No single equation on $\tilde{Ξ}$ gathers the two: the two values are read by different operators, and writing one letter for the sum would hide which operator acts on which value. Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

### The Interpretation as a Spinor Field

The biquaternion field $\tilde{Ξ}$ is a spinor field on the four-dimensional material space $\mathbb{B}_{\Phi}$. At each point of spacetime, it takes values in the biquaternion algebra. Equivalently, at each point, the field can be viewed as a pair of Weyl spinors (one left-handed, one right-handed), following the standard identification of the biquaternion algebra with $M_2(\mathbb{C})$ and its action on $\mathbb{C}^2$.

The Dirac equation is the equation of motion for a single spin-1/2 field. Its solutions describe relativistic spin-1/2 particles: electrons, muons, quarks, and other fermions.

### What the Dirac Equation Contains

The biquaternionic Dirac equation contains:

- The kinematics of a relativistic spin-1/2 particle: the mass-shell condition $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}= -m^{2}$ for plane-wave solutions.
- The spin structure: the polarization biquaternion $\tilde{Ξ}_{0}$ in the plane-wave solution has two independent components, corresponding to the two spin states.
- The mass term: the linear, value-mixing mass term $\nu_m\tilde{Ξ}_{L,R}$, which couples the two chiral components of the spinor.

### What the Dirac Equation Does Not Contain

The biquaternionic Dirac equation, as presented, does not contain:

- Quantization: the promotion of the classical field $\tilde{Ξ}$ to an operator-valued field $\tilde{Ξ}_{\mathrm{fop}}$ on Fock space.
- The full four-component Dirac spinor: the biquaternion formulation describes the field as a pair of Weyl spinors (left-handed and right-handed). The four-component Dirac spinor, including the antiparticle components, is obtained by taking the direct sum of this pair with its complex conjugate.
- Many-body structure: a single Dirac field describes a single particle (or a single field mode); many-particle states require tensor products.
- Interactions beyond electromagnetism: the weak and strong interactions require additional structure beyond the biquaternion algebra.

## What the Biquaternion Framework Contains

We can now make a precise statement about what the biquaternion framework contains in the spin-1/2 sector.

### Contains

1. The full algebra of observables of a spin-1/2 system. The Hermitian subspace $\mathbb{B}_{\Psi}$ is the space of Hermitian operators on $\mathbb{C}^2$, i.e., the observables.

2. The pure states. The idempotents of $\mathbb{B}_{\Psi}$ are the rank-1 idempotents, i.e., the pure states of a spin-1/2 system.

3. The Born rule. The The normalised Hermitian form $\langle\tilde Q_{\mathrm{id}},\tilde H_\Psi\rangle_{*}/\langle\tilde Q_{\mathrm{id}},e_t\rangle_{*}$ is the Born-rule expectation; in the $2\times2$ image it reads $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*}) = 2\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$. The spin rotation group. The $SU(2)$ subgroup of unit-norm biquaternions acts as the spin rotation group.

5. The relativistic extension. The full $SL(2,\mathbb{C})$ group of unit-norm biquaternions acts as the Lorentz group, and the Hermitian elements of $\mathbb{B}_{\Psi}$ generate the boosts.

6. The Dirac equation. The biquaternionic Dirac equation is the equation of motion for a relativistic spin-1/2 field, expressed in terms of a pair of Weyl spinors.

7. Maxwell's equations. The biquaternion framework contains Maxwell's equations in the form $\tilde\nabla_\Phi\tilde{F} = -Z\tilde{J}_{\Phi}$ (companion article). The coupling of the spinor field to the electromagnetic field — the analogue of the standard minimal coupling $\partial/\partial R_{\imath} \to \partial/\partial R_{\imath} -2\pi iqA_{\imath}$ — has a natural biquaternion form, but the precise expression depends on the representation conventions and is not developed in this article.

### Does Not Contain

1. Quantization. The framework is classical. Promoting fields to operators requires additional structure (a Hilbert space, a Fock space, a quantization prescription).

2. Bosonic fields of higher spin. The algebra's modules carry only spin one-half; the four-vector is carried by the adjoint action on $\mathbb{B}$, and its scalar component by the centre. Spin-3/2 and spin-2 have no subcarrier inside $\mathbb{B}$, and fields of higher spin require tensor products or larger algebras.

3. Many-body structure. A single spin-1/2 particle (or a single spin-1/2 field) is the natural content. Multiparticle states and entangled systems require tensor products of the algebra.

4. Dynamics beyond the Dirac equation. The framework contains the free Dirac equation and its coupling to electromagnetism. It does not contain the weak or strong interactions.

5. The measurement problem. The framework contains the idempotent projection as a formal operation, but the physical interpretation of measurement is not specified.

So the correct statement is:

> The biquaternion algebra contains the **complete algebraic structure** of a spin-1/2 quantum system, and it contains the **classical field theory** of a spin-1/2 particle coupled to electromagnetism. It does not contain the **quantization** of the spin-1/2 field, the extension to **bosonic fields**, or the structure of **many-body systems**.

This is a strong structural statement. The biquaternion algebra is not a speculative alternative to quantum physics; it is a specific algebraic realization of the spin-1/2 sector of quantum physics, embedded in a larger structure that also contains the Lorentz group.

## Open Questions

The identification raises several questions.

1. Quantization. The biquaternionic Dirac equation is classical. Can it be quantized? What is the natural Hilbert space, and how does the biquaternion algebra extend to the quantized theory?

2. Many-body extension. The biquaternion algebra contains one spin-1/2 degree of freedom. How does it extend to multiple spin-1/2 particles, and how does the tensor product structure emerge?

3. The state space. The spinor space $\mathbb{C}^2$ is the fundamental representation of the biquaternion algebra. Is there a natural interpretation of the spinor space in the material/informational dichotomy? Does the spinor space belong to $\mathbb{B}_{\Phi}$, or is it a separate structure?

4. The role of $\mathbb{B}_{\Phi}$. In the identification, $\mathbb{B}_{\Psi}$ is the space of observables and $\mathbb{B}_{\Phi}$ is the space of generators. The state space is the fundamental module, which is not directly $\mathbb{B}_{\Phi}$ or $\mathbb{B}_{\Psi}$. Is there a natural interpretation of $\mathbb{B}_{\Phi}$ in the spin-1/2 framework (beyond being the generators of $*$-unitary evolution)?

5. The extension to higher spins. The algebra's modules carry only spin one-half, and its adjoint action adds the vector of spin one; spin-3/2 and spin-2 have no subcarrier inside $\mathbb{B}$. How does the framework reach them? They would require tensor products or larger algebras.

6. The role of the Weyl spinors. The biquaternion Dirac equation is expressed in terms of a pair of Weyl spinors. The full Dirac spinor is four-component. What is the precise relation between the two, and how does the value structure of the Standard Model fit into the biquaternion framework?

7. The minimal coupling to electromagnetism. The precise form of the coupling of the biquaternionic Dirac field to the electromagnetic field, in the biquaternion framework, deserves a dedicated treatment.

These questions are open.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the spin-half states are read in the two values, and the display is the frame that reading costs.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector, and they are the coordinates in which this article's objects are printed. The spinor plane is $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ and the bispinor space is $S_+\oplus S_-$; the spin label is unchanged.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The biquaternion algebra $\mathbb{B} \cong M_2(\mathbb{C})$ contains the complete algebraic structure of a two-state quantum system, which is the spin-1/2 system. Under the isomorphism, the Hermitian subspace $\mathbb{B}_{\Psi}$ corresponds to the space of Hermitian operators on $\mathbb{C}^2$, which are the observables of a spin-1/2 particle. The idempotents of $\mathbb{B}_{\Psi}$, of the form $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(e_t + \vec u i),\quad \tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(e_t - \vec u i)$ for a unit pure quaternion $\vec u$, correspond to the rank-1 idempotents, i.e., the pure spin states. The The normalised Hermitian form $\langle\tilde Q_{\mathrm{id}},\tilde H_\Psi\rangle_{*}/\langle\tilde Q_{\mathrm{id}},e_t\rangle_{*}$ is the Born rule; its $2\times2$ reading is the reduction formula $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*}) = 2\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$.e spin rotation group $SU(2)$ is realized in the biquaternion framework as the group of unit-norm biquaternions with real vector part. The full Lorentz group $SL(2,\mathbb{C})$ is realized as the group of unit-norm biquaternions in general, and the Hermitian elements of $\mathbb{B}_{\Psi}$ generate the boosts.

The biquaternionic Dirac equation is the equation of motion for a relativistic spin-1/2 field. The biquaternion formulation describes this field as a pair of Weyl spinors (left-handed and right-handed); the full four-component Dirac spinor is recovered by taking the direct sum of this pair with its complex conjugate. The framework contains the classical Dirac field coupled to electromagnetism, but it does not contain the quantization of the field, the extension to bosonic or higher-spin fields, or the structure of many-body systems.

The identification is not an analogy. It is the same mathematics, expressed in the biquaternion algebra, and it is the deepest structural connection between the biquaternion framework and established quantum physics.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} \cong M_2(\mathbb{C})$ | Biquaternion algebra |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace = observables |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace = generators |
| $e_t, \vec e_x, \vec e_y, \vec e_z$ | Quaternion units, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\sigma_1, \sigma_2, \sigma_3$ | Pauli matrices |
| $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(e_t + \vec u i),\quad \tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(e_t - \vec u i)$ | Idempotent (pure spin state) |
| $\tilde H_\Psi= h_t e_t + ih_{\imath} \vec e_{\imath}$ | Hermitian element (observable) |
| $\langle\tilde Q_{\mathrm{id}},\tilde H_\Psi\rangle_{*}/\langle\tilde Q_{\mathrm{id}},e_t\rangle_{*} = 2\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ | Born-rule expectation value; scalar-part image $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ |
| $SU(2)$ | Spin rotation group |
| $SL(2,\mathbb{C})$ | Lorentz group (double cover) |
| $\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L},\ (\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}$ | Biquaternionic Dirac equation (linear chiral pair) |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- P. A. M. Dirac, *The Principles of Quantum Mechanics* (Oxford, 1930), for the spin-1/2 formalism and the Dirac equation.
- John von Neumann, *Mathematical Foundations of Quantum Mechanics* (Princeton, 1932), for the density matrix formalism.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the standard treatment of two-state systems and qubits.
- J. J. Sakurai and Jim Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the spin-1/2 algebra and the Born rule.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the connection between Clifford algebras and spinors.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric algebra formulation of spin-1/2.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the original formulation of the Dirac equation in geometric algebra.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the spinor formulation of the Lorentz group.

