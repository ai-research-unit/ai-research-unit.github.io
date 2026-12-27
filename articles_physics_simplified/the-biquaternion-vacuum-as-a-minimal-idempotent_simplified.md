# __The Biquaternion Vacuum as a Minimal Idempotent (simplified)__

----> <a href="../articles_physics/the-biquaternion-vacuum-as-a-minimal-idempotent.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For a single fermionic mode the vacuum of the biquaternion framework is a concrete algebra element — the Hermitian, normalised, minimal idempotent $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_{t}+i\vec u_{\mathrm r})=|0\rangle\langle0|$ at the state's own axis $\vec u_{\mathrm r}$ — its Bloch vector, the axis it is prepared on — and for a field it is not a biquaternion at all: "the biquaternion vacuum" is a minimal idempotent of $\mathbb{B}_{\Psi}$ for one fermionic mode, the largest truncation the algebra supports, and a state in a module for a field.

## The Load-Bearing Ideas

### 1. Idempotents are classified by rank, and minimality has three equivalent faces

An idempotent satisfies $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$; a Hermitian one satisfies $\tilde Q_{\mathrm{id}}^{*}=\tilde Q_{\mathrm{id}}$ and, in $\mathbb{B}_{\Psi}$, is a positive idempotent, hence a density matrix up to normalisation. Under the isomorphism $\mathsf{M}_{2}$ to $2\times2$ complex matrices the image is a projection with eigenvalues in $\{0,1\}$, so its rank lies in $\{0,1,2\}$ — corresponding to $0$, a rank-one idempotent, and $e_{t}$ — and a rank-one idempotent is the smallest nonzero one, called *minimal*. Minimality has three equivalent faces: the matrix has rank one ($\det\mathsf{M}_{2}(\tilde Q_{\mathrm{id}})=0$ with $\tilde Q_{\mathrm{id}}\neq0$); the left ideal $\mathbb{B}\tilde Q_{\mathrm{id}}$ is minimal, containing no proper nonzero left ideal; and the corner decomposition has components of dimensions $1,1,1,1$ over $\mathbb{C}$ — $k^{2}$, $k(n-k)$, $k(n-k)$, $(n-k)^{2}$ at $n=2$, $k=1$ — with $\tilde Q_{\mathrm{id}}\mathbb{B}\tilde Q_{\mathrm{id}}\cong\mathbb{C}$. The reason the algebraic formulation matters for the vacuum is that $\mathbb{B}$ is finite-dimensional, so its states are realised by density matrices — a state is an element of the algebra, not a vector outside it — and in a finite-dimensional algebra the pure states are exactly the rank-one density matrices, which is the link between "the vacuum is a single state and not a mixture" and minimal idempotents.

### 2. The one-mode vacuum is that idempotent, and the algebra contains the whole one-mode ladder

With the nilpotents written at the declared axis $\vec u_{\mathrm r}$, completed by $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$,

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\qquad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2}),
$$

one has $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_{t}$, both squares zero, and $\tilde\Pi_{\mathrm{id},--}=\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tfrac12(e_{t}-i\vec u_{\mathrm r})$, so the number operator is a projector with spectrum $\{0,1\}$ — the mode is either empty or occupied — and the vacuum projector is the spectral projector onto the empty eigenvalue,

$$
|0\rangle\langle0|=e_{t}-\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_{t}+i\vec u_{\mathrm r})=\tilde\Pi_{\mathrm{id},++}.
$$

The four defining properties hold at once, using $\vec u_{\mathrm r}^{2}=-e_{t}$: idempotent ($\tfrac14(e_{t}+2i\vec u_{\mathrm r}-e_{t})=\tfrac12(e_{t}+i\vec u_{\mathrm r})$), Hermitian and in $\mathbb{B}_{\Psi}$ (since $\vec u_{\mathrm r}^{*}=-\vec u_{\mathrm r}$ and $i^{*}=-i$), of doubled scalar part $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++})=1$, and minimal, because $\mathsf{M}_{2}(\tilde\Pi_{\mathrm{id},++})=\tfrac12(I_{2}+i\mathsf{M}_2(\vec u_{\mathrm r}))=\begin{pmatrix}1&0\\0&0\end{pmatrix}$ in the module coordinates carried by the axis, which has rank one. Take the axis $\vec u_{\mathrm r}=\vec e_z$, the third vector of the coordinate frame; nothing above depends on the choice. At that axis, with $\vec u_{\mathrm r1}=\vec e_{x}$, $\vec u_{\mathrm r2}=\vec e_{y}$, this is the familiar form, with $\mathsf{M}_{2}(i\vec e_z)=\sigma_{3}$. The complement resolves the identity, $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_{t}$ and $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$, the corner at the vacuum is $\mathbb{C}$, and the fermion-parity operator is the difference $(-1)^{F}=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}=i\vec u_{\mathrm r}$ — the axis itself — which anticommutes with both nilpotents. A numerical check in $2\times2$ complex matrices confirms idempotence, Hermiticity, $\det\mathsf{M}_{2}=0$ with $\mathrm{tr}\,\mathsf{M}_{2}=1$, the resolution of the identity, $\mathsf{M}_{2}((-1)^{F})=\sigma_{3}$ and the anticommutation, all to machine precision ($<10^{-16}$), and the vacuum expectation values $\langle\cdot\rangle_{t}=2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\,\cdot\,)$ reproduce the mode algebra — $\langle\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\rangle_{t}=0$ and $\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_{t}=1$, the statements that the vacuum is empty and the mode anticommutator is normalised.

### 3. The vacuum idempotent is a zero divisor on the light cone

Using $\vec u_{\mathrm r}^{\natural}=-\vec u_{\mathrm r}$ and $i^{\natural}=i$,

$$
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},++}^{\natural}=\tfrac14(e_{t}+i\vec u_{\mathrm r})(e_{t}-i\vec u_{\mathrm r})=\tfrac14(e_{t}-e_{t})=0,
$$

so $\langle\tilde Q_{\mathrm{id}}(\vec u)\rangle_{\natural}=0$ for every unit vector $\vec u$, the same holding for the complement: every minimal idempotent is an N-null element, lying on the cone $\langle\tilde Q\rangle_{\natural}=0$ that is the zero-divisor cone and the framework's light cone, equivalently $\det\mathsf{M}_{2}(\tilde Q_{\mathrm{id}}(\vec u))=0$ since the biquaternion norm is that determinant. This is not an accident of the state but the algebra's statement about rank: a rank-one projector is singular, a singular matrix is a zero divisor, and the determinant-norm detects exactly that. Two readings follow: since $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_{t}$ with both null, the identity is written as the sum of two elements of vanishing norm — a positive-norm element decomposed along two null directions whose sum is timelike, the algebraic shape of a light-cone frame — and, since the null condition holds for every unit $\vec u$, the cone is the union of the one-dimensional rays the idempotents single out, so choosing a vacuum is choosing a null direction.

### 4. The minimal left ideal is the one-particle module

$\mathbb{B}\tilde Q_{\mathrm{id}}$ is a minimal left ideal exactly when $\tilde Q_{\mathrm{id}}$ is minimal, and for the vacuum

$$
\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\{\tilde Q\tilde\Pi_{\mathrm{id},++}:\tilde Q\in\mathbb{B}\}\cong\mathbb{C}^{2},
$$

because the map annihilates the rank-one complement and its image is the column space of $\mathsf{M}_{2}(\tilde\Pi_{\mathrm{id},++})=\mathrm{diag}(1,0)$ — the column vectors with vanishing second entry, the *fundamental module*, the two-component spinor space on which the field's spinors live. So the one-mode vacuum idempotent determines the one-particle (spinor) module as the closure it generates; the algebra alone has no distinguished module, and the choice of vacuum selects one — while conversely the module fixes the idempotent only up to $\tilde Q_{\mathrm{id}}\mapsto\tilde Q\tilde Q_{\mathrm{id}}\tilde Q^{*}$ by $*$-unitary units, the statement that the module is unique while the vacuum is not. The same construction run backwards is the Hermitian GNS reconstruction: the state $\omega_{\tilde Q_{\mathrm{id}}}(\tilde Q_{3})=2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde Q_{3})$ has a GNS Hilbert space obtained from $\mathbb{B}$ by quotienting out the elements of zero norm, and for a *pure* state that quotient is exactly the minimal left ideal of complex dimension two, so the representation is irreducible — the vacuum's minimality is the algebraic reason its GNS representation is irreducible.

### 5. The vacuum manifold is the two-sphere, and it is chosen, not fixed

Replacing the declared axis $\vec u_{\mathrm r}$ by any other unit $\vec u$ with $u_{x}^{2}+u_{y}^{2}+u_{z}^{2}=1$ leaves every identity intact, because $\vec u^{2}=-e_{t}$ for every unit vector, and the family

$$
\mathcal{M}_{\text{vac}}=\{\tilde Q_{\mathrm{id}}(\vec u):\vec u\in S^{2}\}\cong S^{2}
$$

is the vacuum manifold, with three properties immediate from the definitions: the correspondence is one-to-one, since the idempotent's vector part is $\tfrac{i}{2}\vec u$; it is the Bloch sphere of the state space, since writing a normalised element as $\tfrac12(e_{t}+i\vec s_{\Psi})$ the idempotent condition forces $|\vec s_{\Psi}|=1$ while a general state fills the Bloch ball $|\vec s_{\Psi}|\le1$; and it is a single rotation orbit, since conjugation by a unit real quaternion $\tilde u\in\mathbb{B}_{H}$ with $\langle\tilde u\rangle_{\natural}=e_{t}$ acts on the vector part as a rotation of $\vec u$ and reaches every unit vector from every other. So the framework by itself does not distinguish a vacuum: the vacuum is a spontaneously chosen element, and the manifold is the order-parameter space of that choice. Whether the framework provides a dynamics that selects one — a Hamiltonian whose ground projector is a particular $\tilde Q_{\mathrm{id}}(\vec u)$ — is a question about the dynamics, not about the state, and is not settled by the algebra alone.

### 6. The zero-point sum: the coefficient is $2$, not $4$

Normal-ordering the four covariant polarisations leaves, per mode, $\sum_r\sigma_{{\mathrm{met}},r}\,\tfrac12 f=-1+1+1+1=2$ halves — so the zero-point contribution is $f$ per mode, and **the coefficient $2$ is the signature's trace**, not the polarisation count. **The divergence is a central scalar**, the same in every frame and independent of separation, so **a force (a derivative with respect to separation) cannot see it**: the parallel-plate Casimir force is finite, and the subtraction that makes it finite happens in the central direction. Discarding the constant is not throwing physics away — it is declining to count a property of the *state* (a c-number in a module) among the properties of the field.

### 7. For a field the vacuum is not an element at all

The Fock space of a field is a module over the algebra rather than a subalgebra of it: the one-particle space is a module, the many-particle space its tensor algebra, and beyond one mode not even the operator algebra is inside $\mathbb{B}$. In particular there is no bosonic ladder in $\mathbb{B}$, because a bosonic mode requires $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_{t}$ while

$$
2\,\mathrm{Sc}\big([a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]\big)=2\,\mathrm{Sc}(a_{\mathrm{fop}}a_{\mathrm{fop}}^{\dagger})-2\,\mathrm{Sc}(a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}})=0
$$

by the vanishing of the scalar part of a commutator, whereas $2\,\mathrm{Sc}(e_{t})=2$ — so no pair of algebra elements satisfies the canonical commutation relation, and the photon's Fock vacuum is not an algebra element. For a fermionic field the one-particle space is also a module, but the algebra reaches one step further: the one-mode truncation is an algebra inside $\mathbb{B}$, and for that truncation the vacuum is the idempotent above.

## What the Article Does Not Claim

- It does not claim "the biquaternion vacuum" is generally a biquaternion: it is an idempotent only for one fermionic mode, and a state in a module for a field.
- It does not claim the algebra selects a vacuum: the vacuum manifold is a single rotation orbit of $S^{2}$, and no dynamics inside the framework is shown to pick a point.
- It does not claim the zero-divisor property is a defect: it is the algebra's statement that a rank-one idempotent is not invertible.
- It separates what is established from what is interpretation: reading the vacuum as a minimal idempotent and the manifold as an order-parameter space are precise interpretations of algebraic facts, not derivations of the field-theoretic vacuum; and identifying the carrier with the one-particle module is standard representation theory, whose physical reading as "the vacuum determines the one-particle space" is the interpretive step.

## Five-Sentence Summary

1. For a single fermionic mode the vacuum is the Hermitian minimal idempotent $\tfrac12(e_{t}+i\vec u_{\mathrm r})$ at the state's own spin axis, normalised and generated by the mode's nilpotent ladder.
2. Minimality means rank one, which means the biquaternion norm vanishes: the vacuum sits on the zero-divisor cone, the framework's light cone.
3. The minimal left ideal the idempotent generates is the two-complex-dimensional fundamental module, the one-particle spinor space, which the state's GNS construction recovers.
4. The idempotents are labelled by unit vectors, so the vacuum manifold is $S^{2}$ — the Bloch sphere — and a single rotation orbit, so the vacuum is chosen rather than fixed.
5. For a field the vacuum is a state in a module, since no bosonic ladder exists in the algebra and a commutator has vanishing scalar part.

## One-Sentence Version

The one-mode vacuum is literally a minimal Hermitian idempotent of the biquaternion algebra, an N-null element on the light cone that generates the one-particle module and ranges over a two-sphere of possible vacua, while a field's vacuum lies outside the algebra altogether.

## What This Simplification Omits

- The introduction's recap of the vector and functional characterisations of the vacuum and of the purity argument, the Peirce-decomposition display in full, the section separating established algebra, established physics, interpretation and open questions, the open questions, the summary, the summary of notation, and the further reading.

Kept: the rank classification with the $\{0,1,2\}$ cases and the three faces of minimality; the nilpotent ladder, the $\{0,1\}$ number-operator spectrum, the vacuum projector, the four properties with the matrix representative, the resolution of the identity, $(-1)^{F}=i\vec u_{\mathrm r}$ and the machine-precision check with the two vacuum expectation values; the norm computation with the null-cone reading and the two-null-direction frame image; the left-ideal proposition, the $\mathbb{C}^{2}$ module, the uniqueness statement and the GNS quotient; the vacuum manifold with its three properties and the dynamics remark; and the field case with the commutator-trace argument.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
