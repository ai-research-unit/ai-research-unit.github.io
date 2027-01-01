# __The Biquaternion Vacuum as a Minimal Idempotent__

----> <a href="../articles_physics_simplified/the-biquaternion-vacuum-as-a-minimal-idempotent_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The **vacuum state** is the state of lowest energy, the reference state relative to which particles are counted. In the operator formulation of quantum field theory it is the standard Fock vacuum vector $v_0$ annihilated by every annihilation operator, $a_{\mathrm{fop},r}(\vec p)v_0 = 0$; in the algebraic formulation it is a state — a positive normalized linear functional — with a definite invariance property, and its reconstruction by the GNS theorem recovers the Hilbert space and the field operators up to $*$-unitary equivalence. Two questions therefore attach to the vacuum. Which state is it, and what object realises it?

The second question has a sharp answer in the biquaternion framework, and this article is about that answer.

- **Established, and recomputed below.** For a **single fermionic mode** the framework contains the vacuum as a concrete algebraic object: the Hermitian idempotent $\tfrac12\big(e_t+i\vec u_{\mathrm r}\big)$
$$
\tfrac12\big(e_t+i\vec u_{\mathrm r}\big) \;=\; \widetilde\Pi_{\mathrm{id},++} .
$$

Here $\vec u_{\mathrm r}$ is the **state's own axis** — the direction of its Bloch vector, the spin axis on which the mode is prepared — and $i\vec u_{\mathrm r}$ is a root of $+1$, $(i\vec u_{\mathrm r})^2=e_t$, so that $\tfrac12(e_t+i\vec u_{\mathrm r})$ and $\tfrac12(e_t-i\vec u_{\mathrm r})$ are its two associated idempotents. The axis is a datum of the state and not of the algebra: the algebra does not single out one, the sphere of them is the vacuum manifold below, and the choice $\vec u_{\mathrm r}=\vec e_z$ is the example computed in §*The One-Mode Vacuum*.
It is an element of the informational sector $\mathbb{B}_{\Psi}$, it is **minimal** in the sense of the algebra, its doubled scalar part is $2\,\mathrm{Sc}\bigl(\tfrac12(e_t+i\vec u_{\mathrm r})\bigr) = 1$, and it is the projector onto a **closed subspace** of $\mathbb{B}$, the two-complex-dimensional one-particle module. The complementary idempotent $\tfrac12(e_t-i\vec u_{\mathrm r})$ is the occupied-state idempotent, and the two are orthogonal and sum to the identity. The one-mode vacuum is thus, literally, a minimal idempotent.
- **Established, and worth separating from the above.** The vacuum idempotent is a **zero divisor**: its biquaternion norm vanishes, and its matrix representative has vanishing determinant. The vacuum state lies on the zero-divisor cone — the framework's light cone. This is not a defect of the state; it is the algebra's statement that a rank-one idempotent is not invertible, and it ties the choice of vacuum to the choice of a null direction.
- **The vacuum manifold.** The construction depends on a unit vector $\vec u\in S^2$ through $\tfrac12(e_t + i\vec u)$. Every such idempotent is a legitimate one-mode vacuum, and the family is the two-sphere — the Bloch sphere of the state space, so that the axis of the idempotent *is* the state's Bloch vector and the state carries its axis as part of its definition. The framework does not single one out, and that is a statement about the algebra: it singles out no point, and each state carries one. A global $SU(2)$ rotation moves one into another, and the orbit is the vacuum manifold.
- **Gap, left visible.** For a **field** the vacuum is not an element of $\mathbb{B}$. The Fock space of a field is a module over the algebra; its carrier is a subalgebra for one mode, but the Fock degree is not the algebra's product, so it is not a subalgebra in the sense of a state space. And the algebra contains no bosonic ladder at all: no pair $a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}\in\mathbb{B}$ can satisfy $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t$ because a commutator has vanishing scalar part while $2\,\mathrm{Sc}(e_t)=2$. So "the biquaternion vacuum" is not, in general, a biquaternion. It is an idempotent for one fermionic mode and a state in a module for a field.

The article proceeds as follows. The next section recalls the standard vacuum and the sense in which it is a state. The following section fixes the idempotents of $\mathbb{B}$ and the notion of minimality. The next two sections construct the one-mode vacuum and prove that it is a minimal idempotent, and then that it is a zero divisor. The following sections describe the closed subspace it defines, the vacuum manifold, and the field case. A section separates what is established from what is interpretation, and the article closes with open questions.

## The Vacuum as a State

In the potency vocabulary the vacuum is a scaled idempotent: the state is $\tilde Q_{\mathrm{id}}$ with $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$ and $Q_t=\tfrac12$, so it sits at the scale $c=1$ and belongs to $\Sigma_{01}$. The field vacuum below is not an idempotent, and that is the distinction the two sections draw.

In the standard formulation the vacuum is characterized in two equivalent ways, and it is worth keeping both in view because the biquaternion interpretation uses one and not the other.

**As a vector.** The one-particle space $\mathcal{H}_1$ generates the Fock space
$$
\mathcal{F} \;=\; \bigoplus_{n\ge 0}\Big(\mathcal{H}_1^{\otimes n}\Big)_{\pm},
$$
the symmetric or antisymmetric tensor algebra, and the vacuum spans the degree-zero term,
$$
v_0 \;\in\; \Big(\mathcal{H}_1^{\otimes 0}\Big)_{\pm} \cong \mathbb{C},
\qquad
a_{\mathrm{fop},r}(\vec p)v_0 = 0 \ \ \text{for all } r,\vec p.
$$
The state is normalized, $\langle v_0,v_0\rangle = 1$, and every $n$-particle state is built from it by creation operators. In this interpretation the vacuum is a module vector in an infinite-dimensional space.

**As a functional.** A state on an algebra $\mathcal{A}$ of observables is a linear functional $\omega:\mathcal{A}\to\mathbb{C}$ that is positive, $\omega(\tilde Q_3^{*} \tilde Q_3)\ge 0$, and normalized, $\omega(e_t)=1$. The vacuum expectation value
$$
\omega_0(\tilde Q_3) \;=\; \langle v_0,\pi(\tilde Q_3)v_0\rangle
$$
is such a functional on the algebra generated by the fields, and it is **pure** — it is not a nontrivial convex combination of other states. Purity is the algebraic content of "the vacuum is a single state and not a mixture", and it is the property that links the vacuum to minimal idempotents, because in a finite-dimensional algebra the pure states are exactly the rank-one density matrices.

For the biquaternion framework two facts make the second interpretation the operative one. First, the algebra $\mathbb{B}$ is finite-dimensional, so its states are the positive normalized elements of its dual and are realized by density matrices; a state is an element of the algebra, not a vector outside it. Second, the one-mode truncation of a fermionic field *is* an algebra inside $\mathbb{B}$, so that for one mode the abstract state becomes an explicit algebra element. That element is the subject of the next three sections.

## Idempotents and Minimality

An **idempotent** of $\mathbb{B}$ is an element $\tilde Q_{\mathrm{id}}$ with
$$
\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}} .
$$
A **Hermitian idempotent** is an idempotent fixed by the star, $\tilde Q_{\mathrm{id}}^{*} = \tilde Q_{\mathrm{id}}$, and in $\mathbb{B}_{\Psi}$ it is a *positive* idempotent, hence a density matrix up to normalization. The algebra $\mathbb{B}\cong M_2(\mathbb{C})$ has a simple classification of its idempotents, and it is the classification of the idempotents that the vacuum needs.

**Rank.** Under the isomorphism $\mathsf{M}_2$, an idempotent $\tilde Q_{\mathrm{id}}$ is sent to a projection matrix $\mathsf{M}_2(\tilde Q_{\mathrm{id}})$. Such a matrix has eigenvalues in $\{0,1\}$, and its **rank** is the number of unit eigenvalues. In two dimensions the possibilities are
$$
\mathrm{rank}\,\mathsf{M}_2(\tilde Q_{\mathrm{id}}) \in \{0,1,2\},
$$
corresponding to $\tilde Q_{\mathrm{id}} = 0$, to a rank-one idempotent, and to $\tilde Q_{\mathrm{id}} = e_t$. A rank-one idempotent is the smallest nonzero one, and it is called **minimal**:

> **Definition.** An idempotent $\tilde Q_{\mathrm{id}}\neq 0$ is **minimal** if it cannot be written as a sum of two nonzero orthogonal idempotents, $\tilde Q_{\mathrm{id}} = \tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}$ with $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$. Equivalently, $\mathsf{M}_2(\tilde Q_{\mathrm{id}})$ has rank one.

Minimality has three equivalent faces that will each be used below:
1. $\mathsf{M}_2(\tilde Q_{\mathrm{id}})$ has rank one, equivalently $\det\mathsf{M}_2(\tilde Q_{\mathrm{id}})=0$ and $\tilde Q_{\mathrm{id}}\neq0$;
2. the left ideal $\mathbb{B}\tilde Q_{\mathrm{id}}$ is **minimal** — it contains no proper nonzero left ideal;
3. the corner decomposition of $\mathbb{B}$ with respect to $\tilde Q_{\mathrm{id}}$ has components of dimensions $1,1,1,1$ over $\mathbb{C}$ — that is, $k^2$, $k(n-k)$, $k(n-k)$, $(n-k)^2$ with $n=2$, $k=1$ — so that
$$
\mathbb{B} \;=\; \tilde Q_{\mathrm{id}}\mathbb{B}\tilde Q_{\mathrm{id}} \;\oplus\; \tilde Q_{\mathrm{id}}\mathbb{B}(1-\tilde Q_{\mathrm{id}}) \;\oplus\; (1-\tilde Q_{\mathrm{id}})\mathbb{B}\tilde Q_{\mathrm{id}} \;\oplus\; (1-\tilde Q_{\mathrm{id}})\mathbb{B}(1-\tilde Q_{\mathrm{id}}),
\qquad \tilde Q_{\mathrm{id}}\mathbb{B}\tilde Q_{\mathrm{id}} \cong \mathbb{C}.
$$
The corner $\tilde Q_{\mathrm{id}}\mathbb{B}\tilde Q_{\mathrm{id}}$ is one-complex-dimensional exactly when $\tilde Q_{\mathrm{id}}$ is minimal; for a general idempotent it has dimension $(\mathrm{rank})^2$.

The reason minimality matters physically is the third face of the definition in the language of states: a Hermitian idempotent $\tilde Q_{\mathrm{id}}\in\mathbb{B}_{\Psi}$ with $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}})=1$ and rank one defines the **pure state**
$$
\omega_{\tilde Q_{\mathrm{id}}}(\tilde Q_3) \;=\; 2\,\mathrm{Sc}\big(\tilde Q_{\mathrm{id}}\tilde Q_3\big),
$$
which on an **observable** $\tilde H_\Psi\in\mathbb{B}_{\Psi}$ takes the real value $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*}) = 2\langle\tilde Q_{\mathrm{id}},\tilde H_\Psi\rangle_{*}$. A pure state is exactly what a vacuum is. A rank-two state with $2\,\mathrm{Sc}=1$ would be the maximally mixed state $\tfrac12 e_t$, and a general element of the Bloch ball is neither.

## The One-Mode Vacuum

For a single fermionic mode the algebra contains the whole ladder. The ladder is written at the **declared axis** $\vec u_{\mathrm r}$, the axis on which the mode is prepared, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. The axis is not chosen by the algebra — a rotation of it is an automorphism carrying every identity below with it — and it is declared once because the vacuum is a direction before it is an idempotent. With
$$
\vec\Pi_{\mathrm{nil},+-} = \tfrac12\big(i\vec u_{\mathrm r1} - \vec u_{\mathrm r2}\big),
\qquad
\vec\Pi_{\mathrm{nil},-+} = \tfrac12\big(i\vec u_{\mathrm r1} + \vec u_{\mathrm r2}\big),
$$
one has, as the Fock article establishes,
$$
\big\{\vec\Pi_{\mathrm{nil},+-}, \vec\Pi_{\mathrm{nil},-+}\big\} = e_t,
\qquad
\vec\Pi_{\mathrm{nil},+-}^2 = 0,
\qquad
(\vec\Pi_{\mathrm{nil},-+})^2 = 0,
\qquad
\tilde\Pi_{\mathrm{id},--} = \vec\Pi_{\mathrm{nil},-+} \vec\Pi_{\mathrm{nil},+-} = \tfrac12\big(e_t - i\vec u_{\mathrm r}\big).
$$
The number operator is a projector, so its spectrum is $\{0,1\}$: the mode is either empty or occupied. The **vacuum projector** is the spectral projector onto the empty eigenvalue,
$$
\boxed{\;\widetilde\Pi_{\mathrm{id},++} \;=\; e_t - \tilde\Pi_{\mathrm{id},--} \;=\; \tfrac12\big(e_t + i\vec u_{\mathrm r}\big)\;}.
$$
Here and below
$$
\tilde Q_{\mathrm{id}}(\pm\vec u) \;=\; \tfrac12\big(e_t \pm i\vec u\big),
\qquad \vec u\in S^2,
$$
denotes the pair of Hermitian idempotents associated with the unit vector $\vec u$. The vacuum idempotent is of this form with $\vec u=\vec u_{\mathrm r}$, and $\vec u_{\mathrm r}$ is the state's Bloch vector.

**The vacuum idempotent is minimal, Hermitian, and of unit doubled scalar part.** It is convenient to verify the four defining properties at once, using $\vec u_{\mathrm r}^2=-e_t$:
$$
\tilde\Pi_{\mathrm{id},++}^2 = \tfrac14\big(e_t + i\vec u_{\mathrm r}\big)^2 = \tfrac14\big(e_t + 2i\vec u_{\mathrm r} + (i\vec u_{\mathrm r})^2\big) = \tfrac14\big(e_t + 2i\vec u_{\mathrm r} - e_t\big) = \tfrac12\big(e_t+i\vec u_{\mathrm r}\big) = \tilde\Pi_{\mathrm{id},++},
$$
so it is idempotent; $\bar{\tilde\Pi_{\mathrm{id},++}} = \tfrac12(e_t - i\vec u_{\mathrm r})$ and $\tilde\Pi_{\mathrm{id},++}^{*} = \tfrac12(e_t + i\vec u_{\mathrm r})^{*} = \tfrac12(e_t + i\vec u_{\mathrm r}) = \tilde\Pi_{\mathrm{id},++}$, since $\vec u_{\mathrm r}^{*} = -\vec u_{\mathrm r}$ and $i^{*} = -i$, so it is Hermitian and lies in $\mathbb{B}_{\Psi}$;
$$
2\,\mathrm{Sc}\big(\tilde\Pi_{\mathrm{id},++}\big) = 2\cdot\tfrac12 = 1,
$$
so its doubled scalar part is one; and
$$
\mathsf{M}_2\big(\tilde\Pi_{\mathrm{id},++}\big) = \tfrac12\big(I_2 + i\mathsf{M}_2(\vec u_{\mathrm r})\big) = \begin{pmatrix}1&0\\0&0\end{pmatrix},
$$
in the module coordinates carried by the axis, which has rank one. Hence $\tilde\Pi_{\mathrm{id},++}$ is a **minimal idempotent** with doubled scalar part one: the one-mode vacuum.

**The worked example.** Take the axis $\vec u_{\mathrm r}=\vec e_z$, the third vector of the coordinate frame; nothing above depends on the choice, since a rotation of $\vec u_{\mathrm r}$ is an automorphism. At that axis, with $\vec u_{\mathrm r1}=\vec e_x$, $\vec u_{\mathrm r2}=\vec e_y$, the whole of the above is the third-vector form in which the identity is usually computed: $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y)$, $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y)$, $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec e_z)$, and $\mathsf{M}_2(i\vec e_z)=\sigma_3$, so that $\mathsf{M}_2(\tilde\Pi_{\mathrm{id},++})=\tfrac12(I_2+\sigma_3)$. Nothing in the derivation uses the third vector rather than another: it uses $\vec u_{\mathrm r}^2=-e_t$, which holds for every unit pure direction.

The complementary idempotent and the resolution of the identity are immediate:
$$
\tilde\Pi_{\mathrm{id},--} = \tfrac12\big(e_t - i\vec u_{\mathrm r}\big) = \mathsf{M}_2^{-1}\begin{pmatrix}0&0\\0&1\end{pmatrix},
\qquad
\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = e_t,
\qquad
\tilde\Pi_{\mathrm{id},++} \tilde\Pi_{\mathrm{id},--} = 0 .
$$
The two-dimensional identity is resolved into the empty and occupied idempotents, and the corner at the vacuum is $\mathbb{C}$. The fermion-parity operator is the difference obtained from the same pair,
$$
(-1)^F \;=\; \tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--} \;=\; i\vec u_{\mathrm r},
$$
which is the axis itself — the parity is the direction the vacuum was prepared on — and in agreement with the Fock article's $(-1)^F=i\vec u_{\mathrm r}$; as an operator it anticommutes with the ladder,
$$
(-1)^F \vec\Pi_{\mathrm{nil},+-} (-1)^F = -\vec\Pi_{\mathrm{nil},+-},
\qquad
(-1)^F \vec\Pi_{\mathrm{nil},-+} (-1)^F = -\vec\Pi_{\mathrm{nil},-+} .
$$

**A numerical check on the whole set.** Representing $\mathbb{B}$ by $2\times2$ complex matrices through $\mathsf{M}_2$ and using explicit complex arithmetic on the coefficients, one finds: $\tilde\Pi_{\mathrm{id},++}^2-\tilde\Pi_{\mathrm{id},++}=0$; $\tilde\Pi_{\mathrm{id},++}^{*}-\tilde\Pi_{\mathrm{id},++}=0$; $\det\mathsf{M}_2(\tilde\Pi_{\mathrm{id},++})=0$ with $\mathrm{tr}\,\mathsf{M}_2(\tilde\Pi_{\mathrm{id},++})=1$; $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ and $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=I_2$; $\mathsf{M}_2((-1)^F)=\sigma_3$; and $\mathsf{M}_2((-1)^F\vec\Pi_{\mathrm{nil},+-}(-1)^F) = -\mathsf{M}_2(\vec\Pi_{\mathrm{nil},+-})$, all to machine precision ($<10^{-16}$). The vacuum expectation values, $\langle\cdot\rangle_t=2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\,\cdot\,)$, reproduce the mode algebra,
$$
\langle \vec\Pi_{\mathrm{nil},-+} \vec\Pi_{\mathrm{nil},+-}\rangle_t = 2\,\mathrm{Sc}\big(\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}\big) = 0,
\qquad
\langle \vec\Pi_{\mathrm{nil},+-} \vec\Pi_{\mathrm{nil},-+}\rangle_t = 2\,\mathrm{Sc}\big(\tilde\Pi_{\mathrm{id},++}(e_t-\tilde\Pi_{\mathrm{id},--})\big) = 1,
$$
which are the statements that the vacuum is empty and the mode anticommutator is normalized.

## The Vacuum Is a Zero Divisor

The single most consequential algebraic property of the vacuum idempotent is that it is **not invertible**, and the framework makes this property visible through the biquaternion norm.

Compute $\langle\tilde\Pi_{\mathrm{id},++}\rangle_{\natural} = \tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},++}^{\natural}$, using $\vec u_{\mathrm r}^{\natural} = -\vec u_{\mathrm r}$ and $i^{\natural} = i$:
$$
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},++}^{\natural} = \tfrac14\big(e_t+i\vec u_{\mathrm r}\big)\big(e_t-i\vec u_{\mathrm r}\big) = \tfrac14\Big(e_t - i\vec u_{\mathrm r} + i\vec u_{\mathrm r} - i^2 \vec u_{\mathrm r}^2\Big) = \tfrac14\big(e_t - e_t\big) = 0 .
$$
So
$$
\boxed{\,\langle\tilde Q_{\mathrm{id}}(\vec u)\rangle_{\natural} = 0 \quad\text{for every invertible element vector } \vec u}
$$
and the same computation with $\tilde\Pi_{\mathrm{id},--}$ gives $\langle\tilde\Pi_{\mathrm{id},--}\rangle_{\natural}=0$. In the language of the biquaternion norm, every minimal idempotent of $\mathbb{B}$ is a **N-null element**: it lies on the cone $\langle\tilde Q\rangle_{\natural}=0$, which is the zero-divisor cone and the framework's light cone. Equivalently, $\det\mathsf{M}_2(\tilde Q_{\mathrm{id}}(\vec u))=0$, since the biquaternion norm is $\langle\tilde Q\rangle_{\natural}=\det\mathsf{M}_2(\tilde Q)$.

This is not an accident of the vacuum state; it is the algebra's statement about rank. A rank-one projector is a matrix of rank one, a rank-one matrix is singular, a singular matrix is a zero divisor, and the determinant-biquaternion norm detects exactly that. The vacuum is the simplest element of the algebra that has this property.

Two interpretations of the same fact are worth recording.

**The vacuum and its complement are the two null directions.** Because $\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = e_t$ with both null, the identity is written as the sum of two elements each of vanishing biquaternion norm. In sign language, $e_t$ is a positive-norm element decomposed along two null directions whose sum is timelike — the algebraic shape of a light-cone frame. The pair $\{\tilde\Pi_{\mathrm{id},++}, \tilde\Pi_{\mathrm{id},--}\}$ plays for the state space the role that the pair of null vectors plays for a Lorentz frame.

**The vacuum carries a definite phase direction.** The idempotent $\tilde Q_{\mathrm{id}}(\vec u)$ is determined by the *unit* vector $\vec u$, and the null-cone condition $\langle\tilde Q_{\mathrm{id}}(\vec u)\rangle_{\natural}=0$ is satisfied for every $\vec u$; the cone is the union of the one-dimensional rays that the idempotents single out. Choosing a vacuum is choosing a null direction, and different vacua are related by the rotations that move one null direction into another. This is made precise in the next two sections.

## The Minimal Left Ideal and the One-Particle Module

A left ideal of $\mathbb{B}$ is a linear subspace $\mathcal{I}$ with $\mathbb{B}\mathcal{I}\subseteq\mathcal{I}$. For an idempotent $\tilde Q_{\mathrm{id}}$ the set $\mathbb{B}\tilde Q_{\mathrm{id}}$ is always a left ideal, and the classification above implies:

> **Proposition.** $\mathbb{B}\tilde Q_{\mathrm{id}}$ is a minimal left ideal if and only if $\tilde Q_{\mathrm{id}}$ is a minimal idempotent.

For the vacuum this identifies a physically named object. Acting on the algebra with $\tilde\Pi_{\mathrm{id},++}$ on the right,
$$
\mathbb{B}\tilde\Pi_{\mathrm{id},++} = \big\{\tilde Q \tilde\Pi_{\mathrm{id},++} : \tilde Q\in\mathbb{B}\big\} \cong \mathbb{C}^2,
$$
a two-complex-dimensional space, because the map $\tilde Q\mapsto\tilde Q \tilde\Pi_{\mathrm{id},++}$ annihilates the rank-one complement and its image is the column space of $\mathsf{M}_2(\tilde\Pi_{\mathrm{id},++})$. With $\mathsf{M}_2(\tilde\Pi_{\mathrm{id},++}) = \mathrm{diag}(1,0)$ the image is the space of column vectors with second entry zero, that is, the **fundamental module** of the algebra — the two-component spinor space on which the field's spinors live. So

> the one-mode vacuum idempotent determines the one-particle (spinor) module as the module it generates, a minimal left ideal here.

This is the mechanism by which the vacuum situates the field in the framework: the algebra alone has no distinguished module, and the choice of vacuum idempotent selects one. Conversely the module fixes the idempotent only up to the equivalence $\tilde Q_{\mathrm{id}}\mapsto \tilde Q\tilde Q_{\mathrm{id}}\tilde Q^{*}$ by $*$-unitary units of the algebra, which is the statement that the module is unique while the vacuum is not.

The same construction, run in the reverse direction, is the Hermitian GNS reconstruction. The state $\omega_{\tilde Q_{\mathrm{id}}}(\tilde Q_3) = 2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde Q_3)$ has a GNS Hilbert space obtained from $\mathbb{B}$ by quotienting out the elements of zero $\omega_{\tilde Q_{\mathrm{id}}}$-norm; for a **pure** state that quotient is exactly the minimal left ideal, of complex dimension two, and the GNS representation is irreducible. For a mixed state the quotient is larger and the representation is reducible. The vacuum's minimality is thus the algebraic reason its GNS representation is irreducible, and the GNS construction itself is the subject of the companion article *The Hermitian GNS Construction in the Biquaternion Framework*.

## The Vacuum Manifold

The construction is written at the declared axis $\vec u_{\mathrm r}$ and uses it only through the unit vector it defines. Replacing $\vec u_{\mathrm r}$ by any other unit vector $\vec u = u_x \vec e_x + u_y \vec e_y + u_z \vec e_z$ with $u_x^2+u_y^2+u_z^2=1$ gives
$$
\tilde Q_{\mathrm{id}}(\vec u) = \tfrac12\big(e_t + i\vec u\big),
\qquad
\tilde Q_{\mathrm{id}}(-\vec u) = \tfrac12\big(e_t - i\vec u\big),
$$
and every identity above holds with $\vec u$ in place of $\vec u_{\mathrm r}$, because $\vec u^2 = -e_t$ for every unit pure direction. The third coordinate vector $\vec e_z$ is one point of the family and no more. The family
$$
\boxed{\;\mathcal{M}_{\text{vac}} \;=\; \big\{\,\tilde Q_{\mathrm{id}}(\vec u) : \vec u\in S^2\,\big\} \;\cong\; S^2\;}
$$
is the **vacuum manifold**. Its three properties, all immediate from the definitions, are worth naming.

1. **It is a two-sphere.** The idempotents are labelled by unit vectors, and the correspondence is one-to-one: $\tilde Q_{\mathrm{id}}(\vec u) = \tilde Q_{\mathrm{id}}(\vec u_2)$ if and only if $\vec u = \vec u_2$, since the vector part of the idempotent is $\tfrac{i}{2}\vec u$.
2. **It is the Bloch sphere of the state space.** Writing a general element of $\mathbb{B}_{\Psi}$ with $2\,\mathrm{Sc}\,\tilde{Ϛ}_{\Psi}=1$ as $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t + i\vec s_{\Psi})$ with $\vec s_{\Psi}\in\mathbb{R}^3$, the idempotent condition $\tilde{Ϛ}_{\Psi}^2=\tilde{Ϛ}_{\Psi}$ forces $|\vec s_{\Psi}|=1$. The minimal idempotents of unit doubled scalar part are exactly the Bloch sphere, and a general state (normalised, not rank-one, density matrix) fills the Bloch ball $|\vec s_{\Psi}|\le 1$.
3. **It is a single rotation orbit.** The conjugation $\tilde Q_{\mathrm{id}}\mapsto \tilde u\tilde Q_{\mathrm{id}}\tilde u^{*}$ by a unit real quaternion $\tilde u\in\mathbb{B}_{H}$, $\langle\tilde u\rangle_{\natural}=e_t$, acts on the vector part as a rotation of $\vec u$, and every unit vector is reached from every other. The rotation group of the framework acts transitively on the vacuum manifold, so the framework by itself does not distinguish a vacuum; the vacuum is a **spontaneously chosen** element, and the manifold is the order-parameter space of that choice.

That last point is the physical content of the manifold. A vacuum that is a minimal idempotent is a *pure state with a definite orientation*, and the orientation is not fixed by the algebra. Whether the framework provides a dynamics that selects one — a Hamiltonian whose ground projector is a particular $\tilde Q_{\mathrm{id}}(\vec u)$ — is a question about the dynamics, not about the state, and is not settled by the algebra alone.

## The Field Vacuum Is Not an Idempotent

Everything above is about one mode. For a field the situation changes, and the change is not a matter of detail.

The Fock space of a field is a **module** over the algebra rather than a subalgebra of it. That is the finding of the Fock article, and it is inherited here unchanged: the one-particle space is a module, the many-particle space is its tensor algebra, and beyond one mode not even the operator algebra is inside $\mathbb{B}$. In particular there is **no bosonic ladder in $\mathbb{B}$**, because a bosonic mode requires $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t$, whereas for any two elements of $\mathbb{B}$
$$
2\,\mathrm{Sc}\big([a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]\big) = 2\,\mathrm{Sc}(a_{\mathrm{fop}}a_{\mathrm{fop}}^{\dagger}) - 2\,\mathrm{Sc}(a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}) = 0
$$
by the vanishing of the scalar part of a commutator, while $2\,\mathrm{Sc}(e_t)=2$. Hence no pair of algebra elements satisfies the canonical commutation relation, and the photon's Fock vacuum — the vacuum of the electromagnetic field — is not an algebra element. It is the standard Fock vacuum of a module built from the transverse polarization plane, as *The Vacuum State and the Casimir Effect in Biquaternionic Form* records.

For a fermionic field the one-particle space is also a module, but here the algebra reaches one step further: the one-mode truncation is an algebra inside $\mathbb{B}$, and for that truncation the vacuum is the idempotent constructed above. The honest summary is therefore a sharp one:

> "The biquaternion vacuum" is not, in general, a biquaternion. It is a **minimal idempotent of $\mathbb{B}_{\Psi}$** for one fermionic mode — the largest truncation the algebra supports — and a **state in a module** for a field, where it is neither an idempotent nor an element of the algebra at all.

The minimal-idempotent interpretation is not a diminution of the field vacuum. It is the exact algebraic statement of what the vacuum is in the only case in which the algebra contains it, and it is the reason the vacuum is a natural starting point for the algebraic constructions — GNS reconstruction, the Wick theorem, and the thermal states — that the articles following this one develop.

## What Is Established and What Is Interpretation

**Established (algebra).**
- The idempotents of $\mathbb{B}$ are classified by rank; the rank-one (minimal) Hermitian idempotents of $\mathbb{B}_{\Psi}$ are exactly $\tilde Q_{\mathrm{id}}(\vec u) = \tfrac12(e_t+i\vec u)$ with $|\vec u|=1$.
- $\tilde Q_{\mathrm{id}}(\vec u)$ is Hermitian, idempotent, with $2\,\mathrm{Sc}\,\tilde Q_{\mathrm{id}}(\vec u)=1$, and minimal; $\tilde\Pi_{\mathrm{id},--} = e_t-\tilde\Pi_{\mathrm{id},++}$ is its orthogonal complement, and the two resolve the identity.
- $\langle\tilde Q_{\mathrm{id}}(\pm\vec u)\rangle_{\natural} = 0$ and $\det\mathsf{M}_2(\tilde Q_{\mathrm{id}}(\pm\vec u))=0$: the vacuum is a zero divisor on the light cone.
- $\mathbb{B}\tilde Q_{\mathrm{id}}(\vec u)$ is a minimal left ideal here, isomorphic to $\mathbb{C}^2$, the fundamental (spinor) module.
- The vacuum manifold is $S^2$, on which the unit real quaternions act transitively.

**Established (physics).**
- The Fock vacuum is annihilated by all annihilation operators, spans the degree-zero term, and is a pure state; the one-mode truncation of a fermionic field is realized by the idempotent above.
- The photon's Fock vacuum is built from a module, and no bosonic ladder exists in $\mathbb{B}$.

**Interpretation.**
- Reading the vacuum as a minimal idempotent, and reading the vacuum manifold as the order-parameter space of a spontaneously chosen state, are interpretations of algebraic facts. They are precise; they are not derivations of the field-theoretic vacuum.
- The identification of the one-particle module with the minimal left ideal, is standard representation theory applied to $\mathbb{B}$; its **physical interpretation** as "the vacuum determines the one-particle space" is the interpretive step.

**Open.**
- Whether a dynamics inside the framework selects a particular minimal idempotent, and by what mechanism, is not addressed by the algebra. An additional theory in the corpus proposes that the medium's local mode structure is what a declared axis is a choice of ([Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html)), a reading and not a mechanism; the question stays open.
- Whether the zero-divisor property of the vacuum has consequences for the framework's treatment of superselection sectors or of the theta vacuum is taken up in the companion articles on those subjects. What the zero-divisor property does to the *classical* reading of the field — the polar word fails on exactly this set, and the
fields of definite value are the ones that sit on it with a density that never vanishes — is [The Domain of the Polar Decomposition: N-Regular Elements and the Zero-Divisor Cone](the-domain-of-the-polar-decomposition-n-regular-elements-and-the-zero-divisor-cone.html), in
the fluid-physics block.

## The Zero-Point Sum, and Why Its Coefficient Is $2$ and Not $4$

**The vacuum's energy is the place where the metric's signature becomes a number, and the number is not the one a naive count gives.** Expanding the free potential in the four covariant polarisations and normal-ordering, the constant discarded per mode is $\sum_r\sigma_{\mathrm{met},r}\,\tfrac12 f_{\mathrm{frq},k}$, and

$$
\sum_{r=0}^{3}\sigma_{\mathrm{met},r}=-1+1+1+1=2 ,
$$

so the zero-point contribution is $f_{\mathrm{frq},k}$ per mode and not $2f_{\mathrm{frq},k}$. **The four polarisations do not contribute four half-quanta: the negative-metric one cancels one of the positive ones**, and the coefficient $2$ is the signature's trace.

**What that buys is the Casimir subtraction, stated as a statement about type.** The zero-point sum diverges, and the divergence is a **central scalar**: it is the trace part, the same in every frame and independent of the separation of any two boundaries. **A force is a derivative with respect to separation, so a central constant cannot contribute to it** — which is why the parallel-plate force is finite and why the subtraction that makes it finite is a subtraction in the central direction rather than a cancellation of two large numbers that happen to be equal.

**And the framework's reading of the subtraction.** Normal ordering discards the constant, and the article's earlier sections say what that act is: the vacuum is not an element of the algebra but a state in a module, so the constant it contributes is a *c-number* attached to the state and not an operator in the algebra. **Discarding it is therefore not throwing away physics; it is choosing not to count a property of the state among the properties of the field** — and the Casimir force is the part that survives because it depends on the state's *boundaries* and not on the state's norm.

## Summary

For a single fermionic mode the vacuum of the biquaternion framework is a concrete algebra element: the Hermitian, idempotent, normalised, **minimal** idempotent
$$
\boxed{\;\tilde\Pi_{\mathrm{id},++} = \tfrac12\big(e_t+i\vec u_{\mathrm r}\big) = \mathsf{M}_2^{-1}\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad
\tilde\Pi_{\mathrm{id},--} = \tfrac12\big(e_t-i\vec u_{\mathrm r}\big) = \mathsf{M}_2^{-1}\begin{pmatrix}0&0\\0&1\end{pmatrix}\;}
$$
at the state's own axis $\vec u_{\mathrm r}$, its Bloch vector, with $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--} = e_t$, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$, and $(-1)^F = i\vec u_{\mathrm r} = \tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$. The frame $\vec u_{\mathrm r}=\vec e_z$ is the worked example and not the law. Minimality is equivalently rank one, equivalently the one-dimensional corner $\tilde Q_{\mathrm{id}}\mathbb{B}\tilde Q_{\mathrm{id}}\cong\mathbb{C}$, equivalently the minimality of the left ideal $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$. That ideal is the two-complex-dimensional fundamental module — the one-particle spinor space — so the vacuum idempotent determines the module on which the field lives.

The vacuum idempotent is a **zero divisor**: $\langle\tilde\Pi_{\mathrm{id},++}\rangle_{\natural}=0$ and $\det\mathsf{M}_2(\tilde\Pi_{\mathrm{id},++})=0$. It lies on the zero-divisor cone, and the identity is the sum of two null idempotents. The family of vacua is the two-sphere $\tilde Q_{\mathrm{id}}(\vec u)$, $\vec u\in S^2$ — the Bloch sphere of pure states — on which the unit real quaternions act transitively, so the framework fixes the manifold of vacua but not one vacuum.

For a field the vacuum is a state in a module and not an element of the algebra: the Fock space is a module over $\mathbb{B}$, and no bosonic ladder exists inside $\mathbb{B}$ because a commutator has vanishing scalar part while $2\,\mathrm{Sc}(e_t)=2$. The minimal-idempotent interpretation is exact for the one-mode truncation, which is the largest truncation the algebra supports, and it is the starting point for the operator-algebraic constructions that follow.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_{\imath} \vec e_{\jmath}=\varepsilon_{\imath\jmath k}\vec e_{\imath}$ |
| $i$ | Scalar imaginary, central, $i^2=-1$ |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{H},\mathbb{B}_{C}$ | Real-quaternion subspace; centre $\mathrm{span}_\mathbb{R}\{e_t,ie_t\}$ |
| $\langle\tilde Q\rangle_{\natural} = \langle\tilde Q,\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_{\imath} Q_{\imath}^2=\det\mathsf{M}_2(\tilde Q)$ | Biquaternion norm |
| $2\langle\tilde{H}_{\Psi,1},\tilde{H}_{\Psi,2}\rangle_{*}=2\,\mathrm{Sc}(\tilde{H}_{\Psi,1}\tilde{H}_{\Psi,2}^{*})$, $2\,\mathrm{Sc}(e_t)=2$ | Scalar-part reading of the Hermitian form |
| $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, $\mathsf{M}_2(i)=iI_2$ | Matrix isomorphism |
| $\tilde Q_{\mathrm{id}}(\pm\vec u)=\tfrac12(e_t\pm i\vec u)$, $\vec u\in S^2$ | Minimal idempotents; vacuum idempotents |
| $\widetilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec u_{\mathrm r})$ | One-mode vacuum idempotent |
| $\tilde\Pi_{\mathrm{id},--}=\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$ | Number operator (occupied idempotent) |
| $\vec u_{\mathrm r}$, $\vec u_{\mathrm r1}$, $\vec u_{\mathrm r2}$ | Declared vacuum axis and its ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$ |
| $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2})$, $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ | Single-mode ladder |
| $(-1)^F=i\vec u_{\mathrm r}=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$ | Fermion-parity grading |
| $\mathbb{B}\tilde Q_{\mathrm{id}}(\vec u)\cong\mathbb{C}^2$ | Minimal left ideal; one-particle (spinor) module |
| $\mathcal{M}_{\text{vac}}\cong S^2$ | Vacuum manifold |
| $\omega_{\tilde Q_{\mathrm{id}}}(\tilde Q_3)=2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde Q_3^{*})$ | Pure state defined by a minimal idempotent |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- P. A. M. Dirac, *The Principles of Quantum Mechanics* (Oxford, 1930), for the projector calculus and the idempotent characterization of pure states.
- J. von Neumann, *Mathematical Foundations of Quantum Mechanics* (Princeton, 1955), for the density-matrix classification of states and the geometry of the state space.
- G. Birkhoff and J. von Neumann, "The logic of quantum mechanics," *Annals of Mathematics* **37** (1936) 823–843, for the lattice of projectors and the algebraic interpretation of the state space.
- F. J. Murray and J. von Neumann, "On rings of operators," *Annals of Mathematics* **37** (1936) 116–229, for minimal projectors, factors, and the classification of left ideals.
- R. V. Kadison and J. R. Ringrose, *Fundamentals of the Theory of Operator Algebras*, Vol. I (Academic Press, 1983), for idempotents, corner decompositions, and minimal ideals in finite-dimensional algebras.
- F. R. Gantmacher, *The Theory of Matrices*, Vol. I (Chelsea, 1959), for the rank classification of projectors and the determinant as a rank test.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the matrix representation of biquaternions, idempotents, and the fundamental module.
- J. C. Várilly and J. M. Gracia-Bondía, "Connes' noncommutative differential geometry and the standard model," *Journal of Geometry and Physics* **12** (1993) 223–301, for minimal left ideals as fermion modules in the algebraic interpretation of particle multiplets.
- Companion articles: [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html), for the single-mode ladder, the number operator, and the fermion-parity grading; [The Hermitian GNS Construction in the Biquaternion Framework](the-hermitian-gns-construction-in-the-biquaternion-framework.html), for the reconstruction that the pure state's minimality makes irreducible; §*The Zero-Point Sum, and Why Its Coefficient Is $2$ and Not $4$* above, for the field vacuum as a module state and the absence of a bosonic ladder; [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), for the state space, the Hermitian pairing, and the Bloch ball.
- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the additional theory that reads a declared axis as the medium's local mode structure.
