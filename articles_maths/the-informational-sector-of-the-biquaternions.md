# __The Informational Sector of the Biquaternions__

## Introduction

This article is the instance of the finite-dimensional theory at the biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$. It records the isomorphism $\mathbb B\cong M_2(\mathbb C)$, the sector $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$, the trace $2\,\mathrm{Sc}$ and the state space, and develops the qubit reading of the three layers (carrier module, operator algebra and state space). It also points to the twenty-three-article Informational Theory on Biquaternions series, of which this article is the general-theory upstream. The minimality of $\mathbb B$ among finite-dimensional complex structures is [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html).

The general definitions are in [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html) and [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html). The algebraic requirements for a finite-dimensional structure to carry the complex information theory are collected in [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html); the present article treats the sector and the qubit, and the verification of the requirements and the minimality proof are in [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html).

## The Algebra and Its Sector

The biquaternion algebra is
$$
\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C),
$$
with the Hermitian conjugation ${}^{*}=\overline{{}^{\natural}}$ (quaternion conjugation composed with coefficient conjugation). Its informational sector is the Hermitian slice
$$
\mathbb B_\Psi=\{\tilde Q\in\mathbb B:\tilde Q^{*}=\tilde Q\}
 =\{q_t e_t+i\vec q':q_t\in\mathbb R,\ \vec q'\in\mathbb R^3\}
 \cong\mathrm{Herm}_2(\mathbb C),
\qquad \dim_{\mathbb R}\mathbb B_\Psi=4.
$$
The positive cone is the Lorentz cone
$$
C=\{\tilde Q\in\mathbb B_\Psi:\tilde Q\ge0\}=\{q_te_t+i\vec q':q_t\ge|\vec q'|\},
$$
the order unit is $e_t$, and the canonical trace is $\tau(\tilde Q)=2\,\mathrm{Sc}(\tilde Q)$, which equals the matrix trace of $M_2(\mathbb C)$; $\tau(e_t)=2$ and $\tau(e)=1$ for every rank-one Hermitian idempotent. A state is an element $\tilde\rho\in C$ with $2\,\mathrm{Sc}(\tilde\rho)=1$, equivalently
$$
\tilde\rho=\frac12\bigl(e_t+i\vec r\cdot\mathbf e\bigr),\qquad \vec r\in\mathbb R^3,\quad |\vec r|\le1.
$$
The pure states are the rank-one Hermitian idempotents ($|\vec r|=1$, the Bloch sphere) and the maximally mixed state is $e_t/2$. The entropy is $S(\tilde\rho)=-2\,\mathrm{Sc}(\tilde\rho\log\tilde\rho)$ with $0\le S\le\log2$.

The general definitions, the state space and the entropy are specialised from [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html), [States and the Positive Cone of the Informational Sector](states-and-the-positive-cone-of-the-informational-sector.html) and [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html).

**The sector as a Jordan algebra.** With the symmetrised product
$$
\tilde Q_1\circ\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1\bigr),
$$
$\mathbb B_\Psi$ is a real Euclidean special Jordan algebra, isomorphic to $H_2(\mathbb C)\cong JSpin_3$. It is an algebra over $\mathbb R$ and not over $\mathbb C$: multiplication by $i$ carries $\mathbb B_\Psi$ to $\mathbb B_\Phi$. Its complexification as a Jordan algebra is $M_2(\mathbb C)^{+}$ with the symmetrised product, not the associative algebra $\mathbb B$. The Peirce decomposition at a rank-one idempotent has real dimensions $1+2+1=4$; the general computation is [The Hermitian Jordan Algebra](the-hermitian-jordan-algebra.html), §*The Biquaternion Algebra*, and the product, cone and JB-algebra checks are [The Plain Bilinear Product](the-plain-bilinear-product.html), §*The Biquaternion Algebra as a JB-Algebra*.

**The groups of the sector.** The derivation algebra is $\operatorname{Der}(\mathbb B_\Psi)\cong\mathfrak{so}(3)=\mathfrak{su}(2)$; the full Jordan automorphism group is $\operatorname{Aut}(\mathbb B_\Psi)\cong O(3)$, with identity component $\operatorname{SO}(3)\cong PU(2)$; and the structure group, the group of similitudes of the norm $N(\tilde Q)=q_t^2-|\vec q'|^2$, is the full conformal orthogonal group $CO(1,3)$. The subgroup preserving the positive cone is the identity component $CO^{+}(1,3)=\mathbb{R}_{>0}\cdot SO^{+}(1,3)$, of real dimension seven and Lie algebra $\mathfrak{so}(1,3)\oplus\mathbb R$; the dilation scales the cone, the proper orthochronous Lorentz factor preserves the future cone setwise, and the $O(3)$ automorphisms are the subgroup fixing the order unit. These groups are distinct from $\operatorname{Aut}(\mathbb B)$ of the associative algebra. The general spin-factor statement is [Spin Factors and the Clifford Envelope with Inner Conjugation](spin-factors-and-the-clifford-envelope-with-inner-conjugation.html), §*The Structure Group and Conformal Transformations*, and the biquaternion image $CO^{+}(1,3)$ is computed in [The Hermitian Pair of Operators Acting on Two Sides](the-hermitian-pair-of-operators-acting-on-two-sides.html), §*$\mathrm{U}(1)$ and $CO^{+}(1,3)$*.

## The Qubit Reading: Hilbert Space, Operator Algebra and State Space

The isomorphism $\mathbb B\cong M_2(\mathbb C)$ fixes the exact reading of “qubit” used in this article. A qubit is a two-level system; its Hilbert space is
$$
\mathcal H\cong\mathbb C^2,
$$
and the algebra of all linear operators on that Hilbert space is
$$
\operatorname{End}(\mathbb C^2)\cong M_2(\mathbb C)\cong\mathbb B.
$$
So $\mathbb B$ is the operator algebra of a single qubit, not the qubit state space itself. More concretely:

- **Pure qubit states** are rays in $\mathbb C^2$, i.e. unit vectors $|\psi\rangle$ modulo global phase. Equivalently they are rank-one projections
  $$
  P_\psi=|\psi\rangle\langle\psi|\in M_2(\mathbb C).
  $$
  In the Hermitian slice $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$ these are the rank-one Hermitian idempotents
  $$
  \tilde\Pi_{\mathrm{id},++}(\vec n)=\tfrac12(e_t+i\vec n\cdot\mathbf e),\qquad
  \tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n\cdot\mathbf e),
  \qquad |\vec n|=1,
  $$
  the points of the Bloch sphere.
- **Mixed qubit states** are density matrices
  $$
  \rho\in M_2(\mathbb C),\qquad \rho=\rho^{\dagger},\quad \rho\ge0,\quad \operatorname{Tr}\rho=1,
  $$
  equivalently the elements of the informational sector $\mathbb B_\Psi$ with $\rho\ge0$ and $2\,\mathrm{Sc}(\rho)=1$.
- **Observables** are Hermitian operators in $M_2(\mathbb C)$, i.e. elements of $\mathbb B_\Psi$.
- **Qubit gates** are unitary operators $U\in U(2)\subset M_2(\mathbb C)$, modulo global phase often taken in $SU(2)$; the projective group is $PU(2)\cong SO(3)$ and acts on the Bloch vector by rotations.
- The Hermitian part of $M_2(\mathbb C)$ is spanned by
  $$
  I,\ \sigma_x,\ \sigma_y,\ \sigma_z,
  $$
  so every qubit density matrix can be written
  $$
  \rho=\frac12\left(I+\mathbf r\cdot\boldsymbol\sigma\right),
  \qquad \|\mathbf r\|\le1,
  $$
  giving the Bloch ball; the pure states are the boundary $\|\mathbf r\|=1$, i.e. the Bloch sphere.

Thus the relation is:

$$
\boxed{\text{A qubit has Hilbert space }\mathbb C^2,\text{ and its full operator algebra is }M_2(\mathbb C).}
$$

In algebraic quantum theory language, $M_2(\mathbb C)$ is the $\mathrm{C}^{*}$-algebra of observables/operators of a single qubit, and $\mathbb C^2$ is its fundamental irreducible representation. The qubit state space is a convex subset of $M_2(\mathbb C)$ consisting of positive trace-one matrices, not the algebra itself.

The three layers are therefore:

| layer | object | biquaternion notation |
|---|---|---|
| carrier module (pure spinor) | $\mathbb C^2$, a unit vector modulo phase | the spinor $\Xi$ of the Peirce coordinates |
| operator algebra | $M_2(\mathbb C)$ | $\mathbb B$, with $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$ and $\mathbb B_\Phi=\mathfrak u(2)$ |
| state space | $\{\rho\in\mathrm{Herm}_2(\mathbb C):\rho\ge0,\ \operatorname{Tr}\rho=1\}$ | the trace-one slice of the Lorentz cone in $\mathbb B_\Psi$ |

The two state conventions agree: the **element convention** of the finite-dimensional wing takes states to be positive $\rho\in\mathbb B_\Psi$ with $\tau(\rho)=1$; the **functional convention** takes positive normalized linear functionals $\omega$ on $\mathbb B$, and $\rho\mapsto\tau(\rho\,\cdot)$ is an affine isomorphism between the two sets. The positive cone lives in $\mathbb B_\Psi$, and the trace is defined on $\mathbb B$ with real values on $\mathbb B_\Psi$; neither lives on the anti-fixed sector.

## The Carrier, the Peirce Coordinates and the Duo-Complex Algebra

The module $\mathbb C^2$ is not external to $\mathbb B$. For a primitive idempotent $\tilde\Pi_{\mathrm{id}}$ of $\mathbb B$, the left ideal
$$
S=\mathbb B\tilde\Pi_{\mathrm{id}}\cong\mathbb C^2
$$
is minimal; the two orthogonal idempotents of an axis $\vec u$ give $\mathbb B=S_+\oplus S_-$ with $S_\pm\cong\mathbb C^2$. The Peirce basis at a root of one produces the matrix-unit basis $(E_{11},E_{21},E_{12},E_{22})$ in the direction $\vec e_z$; the article [The Peirce Basis at the Direction $\vec e_z$ and the Pauli Matrix Representation](the-peirce-basis-at-the-direction-ez-and-the-pauli-matrix-representation.html) records this identification, and the general definitions are in [The Minimal Left Ideals of the Biquaternion Algebra](the-minimal-left-ideals-of-the-biquaternion-algebra.html).

The Peirce carrier $C(\tilde\Pi_{\mathrm{id}})=\mathbb B\tilde\Pi_{\mathrm{id}}$ is the **duo-complex algebra** $\mathcal D$: it has the basis $\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}$ with
$$
\Pi_{\mathrm{id}}^{2}=\Pi_{\mathrm{id}},\qquad
\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}}=0,\qquad
\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}}=\Pi_{\mathrm{nil}},\qquad
\Pi_{\mathrm{nil}}^{2}=0,
$$
and in the matrix model at the primitive idempotent $Q_{\mathrm{id}}=E_{11}$ it is $\mathbb C E_{11}\oplus\mathbb C E_{21}$, the matrices whose second column is zero (the opposite idempotent gives the transposed column space). This is the content of [The Peirce Carrier as an Algebra](the-peirce-carrier-as-an-algebra.html); the category is [Duo-Complex Numbers](duo-complex-numbers.html).

**Spinors as Peirce coordinates.** A spinor is a column $\Xi\in\mathbb C^2$, $\Xi\ne0$, and its idempotent is
$$
e_\Xi=\frac{\Xi\Xi^{*}}{\|\Xi\|^{2}}.
$$
Then $e_\Xi$ is a rank-one Hermitian idempotent with image the line $\mathbb C\Xi$; conversely every rank-one Hermitian idempotent is $e_\Xi$ for a spinor determined up to a phase. The unit spinors form $S^3$ and $\Xi\mapsto e_\Xi$ is the Hopf fibration $S^3\to S^2$ with fibre $U(1)$; the base is the Bloch sphere $\mathbb{CP}^1$. This is [Spinors as Peirce Coordinates in Two Dimensions](spinors-as-peirce-coordinates-in-two-dimensions.html). Hence a pure qubit has two readings:

- the **spinor reading**: a ray $[\Xi]\in\mathbb{CP}^1$, i.e. an element of $\mathbb C^2$ modulo phase;
- the **operator reading**: the rank-one idempotent $e_\Xi\in\mathrm{Herm}_2(\mathbb C)\subset\mathbb B$.

The two are joined by the Hopf fibration, and $\operatorname{End}(\mathbb C^2)\cong M_2(\mathbb C)\cong\mathbb B$ is the full operator algebra on the carrier. Two caveats keep the carrier side separate from the state theory:

- $\mathcal D$ is nonunital and is not closed under the adjoint in its matrix model: the adjoint of $E_{21}$ is $E_{12}$, which lies in the opposite carrier, not in $\mathcal D$; so $\mathcal D$ is not a $^*$-algebra with the inherited involution;
- the positive cone, the trace, the Hilbert-space structure and the entropy live in $\mathbb B_\Psi$ and in $\mathbb B$, not in $\mathcal D$; and a spinor determines a pure state only up to phase.

The chain is therefore
$$
\mathcal D=\mathbb B\tilde\Pi_{\mathrm{id}}\ \text{(carrier, spinor coordinates, }\mathbb C^2\text{)}
\quad\to\quad
\mathbb B=M_2(\mathbb C)\ \text{(operator algebra)}
\quad\to\quad
\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)\ \text{(observables, states)}.
$$
The first object is the Peirce/spinor side, the second is the operator algebra, the third is the informational sector; the state space is the positive trace-one slice of the third. Only after the second step does one have operators and channels; only after the third does one have effects, states, probabilities and entropy.

## The Biquaternion Series

This article is the instance article of the informational series: it lies in the group `The Informational Sector` below the lead [Informational-Material Theory on Biquaternions: The Common Setting](informational-material-theory-on-biquaternions.html), and the series lead is [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The linear-algebraic minimality of $\mathbb B$ is the subject of [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html); the general requirements are in [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The full list of the twenty-three entries of the series is kept in the catalogue menu, not repeated here.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ | the biquaternion algebra, $\cong M_2(\mathbb C)$ |
| $\mathbb B_\Psi$ | the informational sector, $\cong\mathrm{Herm}_2(\mathbb C)$ |
| $\mathbb B_\Phi$ | the anti-Hermitian slice, $\cong\mathfrak u(2)$ |
| $\mathbb C^2$ | the carrier module and qubit Hilbert space, $\mathbb B\tilde\Pi_{\mathrm{id}}\cong\mathbb C^2$ |
| $\operatorname{End}(\mathbb C^2)$ | the operator algebra, $\cong M_2(\mathbb C)\cong\mathbb B$ |
| $\mathcal D$ | the duo-complex algebra, the Peirce carrier $\mathbb B\tilde\Pi_{\mathrm{id}}$ |
| $\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}$ | the basis of $\mathcal D$ |
| $e_t$ | the order unit $1$ |
| $\tau=2\,\mathrm{Sc}$ | the canonical trace, the matrix trace |
| $\tilde\rho=\frac12(e_t+i\vec r\cdot\mathbf e)$ | a state, $|\vec r|\le1$ |
| $S(\tilde\rho)=-2\,\mathrm{Sc}(\tilde\rho\log\tilde\rho)$ | the entropy |

## Further Reading

- [The Biquaternion Material Sector](the-biquaternion-material-sector.html). The complementary material sector of the biquaternion algebra.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The lead of the biquaternion series.
- [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The general requirements for a finite-dimensional algebraic structure; the biquaternion classification is in the Classification article.
- [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The general definitions of the sector.
- [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html). The general matrix instance.
- [The Informational Sector of the Quaternions](the-informational-sector-of-the-quaternions.html). The division algebra that complexifies to $\mathbb B$.
- [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html). The split-quaternion algebra that complexifies to $\mathbb B$.
- [The Informational Sector of the Split Biquaternions](the-informational-sector-of-the-split-biquaternions.html). The split companion, with the sector and the absent positive cone.
- [Duo-Complex Numbers](duo-complex-numbers.html), [The Peirce Carrier as an Algebra](the-peirce-carrier-as-an-algebra.html). The carrier side of the qubit.
- [The Minimal Left Ideals of the Biquaternion Algebra](the-minimal-left-ideals-of-the-biquaternion-algebra.html), [Spinors as Peirce Coordinates in Two Dimensions](spinors-as-peirce-coordinates-in-two-dimensions.html). The minimal left ideals and the spinor coordinates of $\mathbb C^2$.
- [The Peirce Basis at the Direction $\vec e_z$ and the Pauli Matrix Representation](the-peirce-basis-at-the-direction-ez-and-the-pauli-matrix-representation.html). The matrix-unit and Pauli basis at the root of one.
