# __The Informational Sector of the Biquaternions__

## Introduction

This article is the instance of the finite-dimensional theory at the biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$. It records the isomorphism $\mathbb B\cong M_2(\mathbb C)$, the sector $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$, the trace $2\,\mathrm{Sc}$ and the state space, develops the qubit reading of the three layers (carrier module, operator algebra and state space), and explains why $\mathbb B$ is the minimal finite-dimensional complex structure carrying the requirements of the finite-dimensional wing. It also points to the twenty-article Informational Theory on Biquaternions series, of which this article is the general-theory upstream.

The general definitions are in [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html) and [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html). The algebraic requirements for a finite-dimensional structure to carry the complex information theory are collected in [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html); the present article verifies them for $\mathbb B$ and proves the minimality statement in the biquaternion case.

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

## Minimality

The requirements of [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html) are met by $\mathbb B$ as follows:

| requirement | in $\mathbb B$ |
|---|---|
| finite-dimensional unital complex $*$-algebra with positive involution | $\mathbb B\cong M_2(\mathbb C)$ with conjugate transpose; complex dimension $4$, real dimension $8$ |
| Hermitian decomposition | $\mathbb B=\mathbb B_\Psi\oplus\mathbb B_\Phi$, with $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$ and $\mathbb B_\Phi=\mathfrak u(2)$, each of real dimension $4$ |
| positive cone, order unit | Lorentz cone $C=\{q_te_t+i\vec q':q_t\ge|\vec q'|\}$, order unit $e_t$ |
| Euclidean Jordan structure and spectral resolution | real eigenvalues $q_t\pm|\vec q'|$, orthogonal rank-one Hermitian idempotents, functional calculus |
| faithful positive trace | $\tau=2\,\mathrm{Sc}$, $\tau(e_t)=2$, $\tau(e)=1$ for every rank-one Hermitian idempotent |
| nontrivial projections | two orthogonal primitive idempotents at every unit axis, rank-one effects and POVMs |
| noncommutativity | $M_2(\mathbb C)$ noncommutative; noncommuting Hermitian elements |
| complex scalars | complex coefficients, relative phase, Bloch sphere |
| matrix amplifications and complete positivity | $M_k(\mathbb B)\cong M_{2k}(\mathbb C)$, Kraus/Choi/Stinespring channels |
| tensor closure | $\mathbb B^{\otimes_{\mathbb C}n}\cong M_{2^n}(\mathbb C)$ and $(\mathbb B^{\otimes_{\mathbb C}n})_\Psi=\mathbb B_\Psi^{\otimes_{\mathbb R}n}\cong\mathrm{Herm}_{2^n}(\mathbb C)$ |

### Minimal complex case

Among the finite-dimensional unital complex $\mathrm{C}^{*}$-algebras, the simple algebras are $M_n(\mathbb C)$; the quantum layer requires $n\ge2$. A complex $\mathrm{C}^{*}$-algebra carrying the complex information theory contains a block $M_n(\mathbb C)$ with $n\ge2$, hence has complex dimension at least $n^2\ge4$. The bound is attained only at $n=2$ and a single block:
$$
A=M_2(\mathbb C),\qquad \dim_{\mathbb C}A=4.
$$
A single block of size $n=1$ gives $\mathbb C$, which is commutative and has sector $\mathbb R$ of real dimension $1$; a direct sum of blocks with one block of size $n\ge2$ has dimension strictly larger than $4$. Therefore $M_2(\mathbb C)$ is the smallest complex algebra carrying the theory, and
$$
\mathbb B\cong M_2(\mathbb C)
$$
is exactly this minimal complex case. Its informational sector $\mathrm{Herm}_2(\mathbb C)$ has real dimension $4$, matching the three Bloch directions and the one trace direction.

### Real-type comparison

Among the real-type algebras, the smallest with a nontrivial Hermitian sector is $M_2(\mathbb R)$ — the split-quaternion algebra with its positive involution (the reversal, which is the transpose in the matrix model) — whose sector is $\mathrm{Sym}_2(\mathbb R)$ of real dimension $3$. It is a legitimate real quantum theory, but weaker than the complex theory: its pure states form a real projective space (a circle for $n=2$, the boundary of the Bloch disc) instead of the complex Bloch sphere, and there is no complex phase in the same sense.

The quaternion algebra $\mathbb H=M_1(\mathbb H)$ with quaternion conjugation has the one-dimensional Hermitian sector $\mathbb H^{+}=\mathbb R$ and the anti-fixed sector $\mathbb H^{-}=\operatorname{Im}\mathbb H\cong\mathbb R^3$; it is a division ring, its only idempotents are $0$ and $1$, and its information theory is trivial. Both $\mathbb H$ and the split-quaternion algebra complexify to the same algebra:
$$
\mathbb H\otimes_{\mathbb R}\mathbb C\cong M_2(\mathbb C)\cong\mathbb B,
\qquad
\mathbb H_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb C\cong M_2(\mathbb C)\cong\mathbb B.
$$
For the quaternion algebra the complexification gives
$$
\mathbb B_\Psi
=\mathbb H^{+}\oplus i\mathbb H^{-}
=\mathbb R\oplus i\operatorname{Im}\mathbb H
\cong\mathrm{Herm}_2(\mathbb C):
$$
the scalar part of $\mathbb H$ becomes the trace direction, and the three imaginary quaternion directions become the three Bloch-vector directions after multiplication by the central $i$. The biquaternion algebra is therefore the minimal complex algebra containing the two-level complex structure; the quaternion algebra itself is not, because its Hermitian sector is only the scalars.

### What the minimality does not say

The minimality is algebraic, not physical. It says nothing about a physical state space beyond the finite-dimensional algebraic model, and it does not make $\mathbb B$ a new coefficient field: $\mathbb B$ is $M_2(\mathbb C)$, the full operator algebra on $\mathbb C^2$. The qubit state space is the Bloch ball inside $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$; it is not $\mathbb B$ and not $\mathbb C^2$.

## The Biquaternion Series

The twenty articles of the biquaternion informational series are the specialisation of the general finite-dimensional articles at $\mathbb B\cong M_2(\mathbb C)$:

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html) — the lead article of the series.
- [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html) — from [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html).
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](biquaternion-measurements-povms-effects-and-the-positive-cone.html) — from [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html).
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html) — from [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html).
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html) — from [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html).
- [Biquaternion Accessible Information: The Holevo Bound and Discord](biquaternion-accessible-information-the-holevo-bound-and-discord.html) — from [Accessible Information: The Holevo Bound and Discord](accessible-information-the-holevo-bound-and-discord.html).
- [Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction](biquaternion-information-protocols-no-cloning-teleportation-and-error-correction.html) — from [Information Protocols: No-Cloning, Teleportation and Error Correction](information-protocols-no-cloning-teleportation-and-error-correction.html).
- [Biquaternion Information Thermodynamics: Erasure, Work and the Demon](biquaternion-information-thermodynamics-erasure-work-and-the-demon.html) — from [Information Thermodynamics: Erasure, Work and the Demon](information-thermodynamics-erasure-work-and-the-demon.html).
- [Biquaternion Entropy Rates and Tensor Powers](biquaternion-entropy-rates-and-tensor-powers.html) — from [Entropy Rates and Tensor Powers on an Informational Sector](entropy-rates-and-tensor-powers-on-an-informational-sector.html).
- The thermality articles ([Biquaternion Gibbs States and the Modular Hamiltonian](biquaternion-gibbs-states-and-the-modular-hamiltonian.html), [Biquaternion Thermality: KMS States and the Modular Flow](biquaternion-thermality-kms-states-and-the-modular-flow.html), [Biquaternion Temperature as a Period and Thermal Time](biquaternion-temperature-as-a-period-and-thermal-time.html)) are instances of the general thermality articles.
- The nine asymptotic articles are the instances of the finite-dimensional lifts of the classical asymptotic theorems: [Biquaternion Large Deviations and the Rate Function](biquaternion-large-deviations-and-the-rate-function.html), [Biquaternion Asymptotic Tensor Rank and the Asymptotic Spectrum](biquaternion-asymptotic-tensor-rank-and-the-asymptotic-spectrum.html), [Biquaternion Spectral Points and the Restriction Order](biquaternion-spectral-points-and-the-restriction-order.html), [Biquaternion Description Length and Prefix Codes](biquaternion-description-length-and-prefix-codes.html), [Biquaternion Codes: Rate, Capacity and the Asymptotic Picture](biquaternion-codes-rate-capacity-and-the-asymptotic-picture.html), [Biquaternion Method of Types and the Counting of Errors](biquaternion-method-of-types-and-the-counting-of-errors.html), [Biquaternion Shearer's Inequality and the Entropy Method](biquaternion-shearers-inequality-and-the-entropy-method.html) and [Biquaternion Bit Accounting: Congruence, Dyadic Approximation and Bit Loss](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html), together with the entropy-rates article above.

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
- [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The general requirements verified by $\mathbb B$ in the Minimality section.
- [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The general definitions of the sector.
- [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html). The general matrix instance.
- [The Informational Sector of the Quaternions](the-informational-sector-of-the-quaternions.html). The division algebra that complexifies to $\mathbb B$.
- [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html). The split-quaternion algebra that complexifies to $\mathbb B$.
- [The Informational Sector of the Split Biquaternions](the-informational-sector-of-the-split-biquaternions.html). The split companion, with the sector and the absent positive cone.
- [Duo-Complex Numbers](duo-complex-numbers.html), [The Peirce Carrier as an Algebra](the-peirce-carrier-as-an-algebra.html). The carrier side of the qubit.
- [The Minimal Left Ideals of the Biquaternion Algebra](the-minimal-left-ideals-of-the-biquaternion-algebra.html), [Spinors as Peirce Coordinates in Two Dimensions](spinors-as-peirce-coordinates-in-two-dimensions.html). The minimal left ideals and the spinor coordinates of $\mathbb C^2$.
- [The Peirce Basis at the Direction $\vec e_z$ and the Pauli Matrix Representation](the-peirce-basis-at-the-direction-ez-and-the-pauli-matrix-representation.html). The matrix-unit and Pauli basis at the root of one.
