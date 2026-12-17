
# __The Hermitian Pair in the Biquaternion Algebra with Hermitian Adjoint__

## Introduction

The biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ is the one algebra in which every object of the Hermitian theory can be written down in coordinates and checked by hand. It is eight-dimensional over $\mathbb{R}$ and four-dimensional over $\mathbb{C}$, it is isomorphic to the algebra $M_2(\mathbb{C})$ of two-by-two complex matrices, its four conjugations form the Klein four-group of *The Group of Involutions of the Biquaternion Algebra*, and the Hermitian pair on it is the map that produces the Lorentz transformation of *Biquaternion Rotations and Lorentz Transformations*. This article is the example article of the Hermitian-adjoint group: it takes the general results — the operator $\mathrm{Hp}_x$, the identities on the Clifford group, the forms, positivity, the unitary slice, complete positivity — and instantiates them in $\mathbb{B}$, so that the reader has one algebra in which all of them are visible at once.

The plan is to recall the dagger of the biquaternion algebra, to identify the general operator of the family with the Hermitian pair already used in the corpus, to read off the general identities of *The Hermitian Pair of Operators on a Hermitian Algebra with Hermitian Adjoint* in the coordinates of the involution lattice, to compute the two sectors and the unitary slice, to see that the dagger of this algebra is a positive involution in the sense of *Positivity and the Hermitian Cone of a Hermitian Algebra with Hermitian Adjoint*, and to identify the slice as $\mathrm{U}(2)$ with determinant-one part $\mathrm{Spin}(3)$. The article carries an example and points to the corpus for the applications.

The algebra is *Introduction to the Algebra of Biquaternions* and *The Realification and the Effect of the Change of Scalars*; the four conjugations are *The Group of Involutions of the Biquaternion Algebra*; the matrix model is *$M_4(\mathbb{C})$ Axis-Free Representation*; the Hermitian and anti-Hermitian subspaces are *The Hermitian Subspace and the Anti-Hermitian Subspace*; the Hermitian pair and its Lorentzian application are *Biquaternion Rotations and Lorentz Transformations*; the general operator is *The Hermitian Pair of Operators on a Hermitian Algebra with Hermitian Adjoint*; and the general forms, positivity and slice are *Hermitian Forms on a Hermitian Algebra with Hermitian Adjoint*, *The Blade Form and the Hermitian Structure with Hermitian Adjoint*, *Positivity and the Hermitian Cone of a Hermitian Algebra with Hermitian Adjoint* and *The Unitary Slice and the Compact Real Form with Hermitian Adjoint*.

## The Dagger of the Biquaternion Algebra

**Notation.** Write $\tilde{Q}_1 = Q_te_t + Q_{1x}\vec e_x + Q_{1y}\vec e_y + Q_{1z}\vec e_z$ with $Q_{1,\mu} \in \mathbb{C}$ and $\vec e_x, \vec e_y, \vec e_z$ the quaternion units, so that $e_t = 1$ and $\vec e_k^{2} = -1$. The four conjugations are the quaternion conjugation $\bar\cdot$, the coefficient conjugation $\bar{\cdot}$, their composite **Hermitian conjugation** ${}^{*} = \bar\cdot\circ\bar{\cdot}$,

$$
\tilde{Q}_1^{*} = \bar{Q_{1t}}e_t - \bar{Q_{1x}}\vec e_x - \bar{Q_{1y}}\vec e_y - \bar{Q_{1z}}\vec e_z ,
$$

and the reversal $\flat = -{}^{*}$. The involution ${}^{*}$ is the dagger of the corpus in this algebra.

**Proposition (the dagger is positive here).** The scalar form of the dagger is positive definite,

$$
\boxed{\;\mathrm{Sc}\bigl(\tilde{Q}_1^{*}\tilde{Q}_1\bigr) = |Q_{1t}|^{2} + |Q_{1x}|^{2} + |Q_{1y}|^{2} + |Q_{1z}|^{2} > 0 \quad (\tilde{Q}_1 \neq 0)\;},
$$

so ${}^{*}$ is a positive involution of $\mathbb{B}$ and $\mathbb{B}$ is in the good case of *Positivity and the Hermitian Cone of a Hermitian Algebra with Hermitian Adjoint*.

**Proof.** Multiplying out and using $\vec e_k^{2} = -1$, the terms $-\bar{Q_k}\vec e_k\cdot Q_k\vec e_k = |Q_k|^{2}$ and the cross terms $\vec e_j \vec e_k$ for $j \neq k$ have zero scalar part, so the scalar part is the displayed sum of squares, positive for every nonzero $\tilde{Q}_1$.

**Remark (the two signatures).** The norm $\langle\cdot\rangle_{\natural}$ of the algebra and the scalar form of the dagger are different forms and there is no contradiction between them: $\langle\cdot\rangle_{\natural}$ is the quaternion norm, multiplicative and central, of signature $(1,3)$ on the Hermitian subspace $\mathbb{B}_{\Psi}$ of *The Hermitian Subspace and the Anti-Hermitian Subspace*; the scalar form of the dagger is the Euclidean form of the eight-dimensional real algebra. The Lorentzian signature lives on a subspace, the positivity lives on the whole algebra.

## The Operator

**Proposition (the Hermitian pair is the two-sided operator of the corpus).** The operator of *The Hermitian Pair of Operators on a Hermitian Algebra with Hermitian Adjoint* specialized to $\mathbb{B}$ is the map

$$
\boxed{\;\mathrm{Hp}_{\tilde{Q}_1}(x) = \tilde{Q}_1\,x\,\tilde{Q}_1^{*}\;}
$$

of *Two-Sided Operators on the N-regular stratum*, §*The Two-Sided Operator of the Word*. Its two general laws read in this algebra as the composition

$$
\mathrm{Hp}_{\tilde{Q}_1\tilde Q_2} = \mathrm{Hp}_{\tilde{Q}_1}\circ\mathrm{Hp}_{\tilde Q_2},
$$

which is $\mathrm{Hp}_{xz} = \mathrm{Hp}_x\circ\mathrm{Hp}_z$, and the central rule

$$
\mathrm{Hp}_{z\tilde{Q}_1} = |z|^{2}\,\mathrm{Hp}_{\tilde{Q}_1} \quad (z \in \mathbb{C} \text{ central}),
$$

which is $\mathrm{Hp}_{ax} = a\,\sigma(a)\mathrm{Hp}_x$ with $\sigma$ the coefficient conjugation of $\mathbb{C}$ and $a = z$, $z\,\bar{z} = |z|^{2}$. Both are the general laws and neither is special to $\mathbb{B}$.

**Remark (why the central rule is the semilinearity).** The central rule is the biquaternion shadow of the fact that $\mathrm{Hp}_x$ is $A$-linear in its argument and only $\sigma$-semilinear in its parameter. In $\mathbb{B}$ the scalar field is $\mathbb{C}$ and the involution on it is the complex conjugation, so the rule $|z|^{2}$ is exactly the form $a\sigma(a)$ of the general statement; this is the example that makes the correction of *The Hermitian Pair of Operators on a Hermitian Algebra with Hermitian Adjoint* visible, since with the exponent $+1$ in place of ${}^{*}$ the rule would have been $z^{2}$ and the operator would not have been invariant under a phase.

## The Two Sectors and the Sectors of the Hermitian Pair

**Theorem (the Hermitian pair preserves the sectors).** For every invertible $\tilde{Q}_1$, the Hermitian pair maps the Hermitian subspace to itself and the anti-Hermitian subspace to itself:

$$
\boxed{\;x^{\dagger} = x \ \Longrightarrow \ \mathrm{Hp}_{\tilde{Q}_1}(x)^{\dagger} = \mathrm{Hp}_{\tilde{Q}_1}(x), \qquad
x^{\dagger} = -x \ \Longrightarrow \ \mathrm{Hp}_{\tilde{Q}_1}(x)^{\dagger} = -\mathrm{Hp}_{\tilde{Q}_1}(x)\;}.
$$

**Proof.** $(\tilde{Q}x\tilde{Q}_1^{*})^{\dagger} = \tilde{Q}_1^{\dagger{}^{*}}x^{\dagger}\tilde{Q}_1^{*} = \tilde{Q}x\tilde{Q}_1^{*}$ when $x^{\dagger} = x$, and the same computation with a sign in the anti-Hermitian case; this is the general sector-preservation of *The Hermitian Pair of Operators on a Hermitian Algebra with Hermitian Adjoint* instantiated at ${}^{*}$.

**Corollary (the Lorentzian reading).** On the Hermitian subspace $\mathbb{B}_{\Psi}$, whose norm has signature $(1,3)$, the Hermitian pair acts by the Lorentz similarity, and on the unit-norm slice $|\langle\tilde{Q}_1\rangle_{\natural}| = 1$ it acts by the proper orthochronous Lorentz group; the norm scaling

$$
\langle\mathrm{Hp}_{\tilde{Q}_1}(x)\rangle_{\natural} = |\langle\tilde{Q}_1\rangle_{\natural}|^{2}\,\langle x\rangle_{\natural}
$$

is the general similarity statement of *The Hermitian Pair of Operators on a Hermitian Algebra with Hermitian Adjoint* in its biquaternion form. The operator is *Two-Sided Operators on the N-regular stratum*, §*The Two-Sided Operator of the Word*; the Lorentzian application is *Biquaternion Rotations and Lorentz Transformations*.

**Corollary (the operator is not an automorphism off the slice).** $\mathrm{Hp}_{\tilde{Q}_1}(xy) = \mathrm{Hp}_{\tilde{Q}_1}(x)\mathrm{Hp}_{\tilde{Q}_1}(y)$ holds exactly when $\tilde{Q}_1^{*}\tilde{Q}_1 = 1$, which is the general unitality and automorphism theorem of *Completely Positive Maps of a Hermitian Algebra with Hermitian Adjoint*; the insertion between $x$ and $y$ is the defect $\tilde{Q}_1^{*}\tilde{Q}_1$, and the Hermitian pair is an automorphism only on the slice.

## The Unitary Slice of the Biquaternion Algebra

**Theorem.** The unitary slice of $\mathbb{B}$ is the unitary group $\mathrm{U}(2)$ under the identification $\mathbb{B}\cong M_2(\mathbb{C})$ of *$M_2(\mathbb{C})$ Pauli Representation*, and its determinant-one part is $\mathrm{SU}(2)\cong\mathrm{Spin}(3)$.

**Proof.** The matrix model sends ${}^{*}$ to the conjugate transpose of a matrix, since its fixed space is the space of Hermitian matrices $\mathbb{B}_{\Psi}$; the condition $x^{\dagger}x = 1$ is therefore the condition that the matrix be unitary, so the slice is $\mathrm{U}(2)$, and the determinant-one part is $SU(2)$, which is $\mathrm{Spin}(3)$.

**Corollary (the slice is compact, and contains the spin group).** The general compactness theorem of *The Unitary Slice and the Compact Real Form with Hermitian Adjoint* gives the compactness of $\mathrm{U}(2)$ without any matrix model, because the dagger of $\mathbb{B}$ is positive; and the determinant-one part is the spin group, so the biquaternion algebra exhibits in one example the compact slice, its Lie algebra of anti-Hermitian elements, the Cartan decomposition of the group of invertibles, and the identification of the compact real form with a classical group.

**Remark (the slice differs from the norm-one slice).** The slice $U$ is $\mathrm{U}(2)$, of real dimension four; the norm-one slice $\{|\tilde Q_1|=1\}$ used for the Lorentz action is $SL(2,\mathbb{C})$ up to phase, of real dimension six, as in *Biquaternion Versors and the Orthogonal Group*. So the unitary slice and the Lorentz act on different carriers: $\mathrm{U}(2)$ acts by automorphisms of the algebra and fixes the form of the dagger, while $SL(2,\mathbb{C})$ acts by the similarities of the quaternion norm, which is the Lorentz action on $\mathbb{B}_{\Psi}$. The distinction is the biquaternion form of the general statement that the unitary slice adds operators and not isometries of the quadratic space.

## The Forms and Positivity in Coordinates

**Proposition (the three forms in the biquaternion algebra).** On $\tilde{Q}_1 = \sum_\mu Q_{1,\mu} e_\mu$, $\tilde Q_2 = \sum_\mu R_\mu e_\mu$,

$$
h_{\dagger}(\tilde{Q}_1,\tilde Q_2) = \sum_\mu Q_{\bar{\mu}}R_\mu + (\text{blade cross terms}), \qquad
\mathrm{Sc}\bigl(\tilde{Q}_1^{*}\tilde Q_2\bigr) = \sum_\mu Q_{\bar{\mu}}R_\mu ,
$$

so the scalar form of the dagger is the standard Hermitian form of $\mathbb{C}^{4}$ and the blade form is the coefficient form twisted by the signature of the quaternion units, as in *The Blade Form and the Hermitian Structure with Hermitian Adjoint*.

**Corollary (the cone in coordinates).** The Hermitian cone of $\mathbb{B}$ is the image of $x \mapsto x^{\dagger}x$; over the positive involution it is the cone of the $C^{*}$-algebra $M_2(\mathbb{C})$, whose scalar part is $\sum_\mu|Q_{1,\mu}|^{2}$ and whose boundary elements are the singular matrices; its restriction to the Hermitian subspace has the Lorentzian cone of $\mathbb{B}_{\Psi}$ on its diagonal, which is the null cone of *The Topology of the Zero-Divisor Cone*.

## Summary

The biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes\mathbb{H}$, with Hermitian conjugation ${}^{*}$, has a **positive** dagger, since $\mathrm{Sc}(\tilde{Q}_1^{*}\tilde{Q}_1) = \sum_\mu|Q_{1,\mu}|^{2}$; the scalar form of the dagger is the Euclidean form of the algebra while the Lorentzian signature of the quaternion norm lives on the Hermitian subspace only. The Hermitian pair is $\mathrm{Hp}_{\tilde{Q}_1}(x) = \tilde{Q}_1\,x\,\tilde{Q}_1^{*}$, the operator already used in the corpus, with the composition law $\mathrm{Hp}_{\tilde{Q}_1\tilde Q_2} = \mathrm{Hp}_{\tilde{Q}_1}\circ\mathrm{Hp}_{\tilde Q_2}$ and the central rule $\mathrm{Hp}_{z\tilde{Q}_1} = |z|^{2}\mathrm{Hp}_{\tilde{Q}_1}$, which is the general parameter-semilinearity in coordinates; the Hermitian and anti-Hermitian sectors are preserved, the norm is scaled by $|\langle\tilde{Q}_1\rangle_{\natural}|^{2}$, and the map is an automorphism exactly on the slice, all of which are the general theorems of the group in one algebra. The **unitary slice is $\mathrm{U}(2)$**, with determinant-one part $\mathrm{SU}(2)\cong\mathrm{Spin}(3)$, compact by the general theorem and distinct from the norm-one slice $SL(2,\mathbb{C})$ that gives the Lorentz action; the forms specialize to the standard Hermitian form of $\mathbb{C}^{4}$ and to the coefficient form twisted by the signature, and the Hermitian cone is the cone of $M_2(\mathbb{C})$ with the Lorentzian cone of $\mathbb{B}_{\Psi}$ on its diagonal.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t, \vec e_x, \vec e_y, \vec e_z$ | Unit and quaternion units, $\vec e_k^{2}=-1$ |
| $\bar\cdot$, $\bar{\cdot}$, ${}^{*} = \bar\cdot\circ\bar{\cdot}$, $\flat = -{}^{*}$ | The four conjugations |
| $\mathrm{Hp}_{\tilde{Q}_1}(x) = \tilde{Q}x\tilde{Q}_1^{*}$ | Hermitian pair, $=\mathrm{Hp}_{\tilde{Q}_1}$ |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | Hermitian and anti-Hermitian subspaces |
| $\langle\cdot\rangle_{\natural}$ | Quaternion norm, signature $(1,3)$ on $\mathbb{B}_{\Psi}$ |
| $U \cong \mathrm{U}(2)$ | Unitary slice, $\mathrm{SU}(2)$ its determinant-one part |
| $\mathrm{Sc}(\tilde{Q}_1^{*}\tilde{Q}_1) = \sum_\mu\lvert Q_{1,\mu}\rvert^{2}$ | Scalar form of the dagger, positive definite |

## Further Reading

- The corpus articles [The Biquaternion Algebra](introduction-to-the-algebra-of-biquaternions.html), [The Group of Involutions](the-group-of-involutions-of-the-biquaternion-algebra.html), [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), [Biquaternion Versors and the Orthogonal Group](biquaternion-versors-and-the-orthogonal-group.html), [Biquaternion Rotations and Lorentz Transformations](biquaternion-rotations-and-lorentz-transformations.html) and [Topology in the Space of Biquaternions](topology-in-the-space-of-biquaternions.html), for the coordinate and geometric background used here.
- Ian R. Porteous, *Clifford Algebras and the Classical Groups*, Cambridge Studies in Advanced Mathematics 50 (Cambridge University Press, 1995), for the identification of the complexified quaternions with $M_2(\mathbb{C})$ and the Lorentz group.
- Pertti Lounesto, *Clifford Algebras and Spinors*, London Mathematical Society Lecture Note Series 286 (Cambridge University Press, 2nd ed. 2001), for the complexified quaternion algebra and its involutions.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge University Press, 1984), for the Hermitian-matrix model of Lorentzian space and the $SL(2,\mathbb{C})$ action.
