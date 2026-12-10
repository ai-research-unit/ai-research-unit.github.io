# __The Carrier of the Row and the Two Halves in $M_4(\mathbb{C})$__

## Introduction

**The subject.** The article fixes the vocabulary. A carrier element is a vector of the module of dimension four; a Weyl carrier element is a vector of one of the two halves of dimension two; a two-half element is a pair of Weyl carrier elements, that is a vector of the whole module. The article shows where each object lives in the algebra.

**The order of the article.** The first section defines the three kinds of element. The second locates them in the algebra. The third treats the pairing and the reality conditions. The fourth compares the dimension counts with the biquaternion row. The fifth draws the boundary.

**It assumes** *Introduction to the Spin-$\tfrac32$ Carrier at $n=4$* and *The Quaternionic Structure of the Module: Why $V_{3/2}$ Admits Real Forms*. The row at order two is *The Three Levels of the Spin-Half Carrier*.

**The result in one line.** A carrier element is an element of $V_{3/2}=\mathbb{C}^{4}$, a Weyl carrier element an element of one of the two halves $S_{\pm}$ of dimension two, and a two-half element a pair of Weyl carrier elements, that is a carrier element.

**Boundaries.** The article fixes terminology and localisation; the identities among the operators are the subject of *The Fierz–Kofink Identities and the Classification of the Operators at $n=4$*.

## The Three Kinds

**Definition.** A **carrier element** is a vector of $V_{3/2}=\mathbb{C}^{4}$; a **Weyl carrier element** is a vector of one of the two halves $S_{+}$ or $S_{-}$ of dimension two; a **two-half element** is a pair $(Ξ_{\mathrm{wfn},+},Ξ_{\mathrm{wfn},-})$ of Weyl carrier elements, that is a vector of $S_{+}\oplus S_{-}$.

**Proposition.** The three spaces have dimensions four, two and four, and the two-half element is the same object as the carrier element: $S_{+}\oplus S_{-}\cong V_{3/2}$.

*Proof.* The halves are two-dimensional and their sum is four-dimensional; the sum is the whole module.

**Corollary.** The label $\tfrac32$ belongs to the carrier element and to the two-half element, and the halves carry the pair $(\tfrac12,\tfrac12)$.

*Proof.* The halves are the pieces of the block reading; the whole module has the label $\tfrac32$.

**Corollary.** A two-half element is a pair of Weyl carrier elements, and the decomposition into halves is not invariant under the principal copy but only under the block copy.

*Proof.* The halves are invariant under the block copy and not under the principal one, which mixes them.

**The reading.** The three words describe two spaces: the module of dimension four and its splitting into two halves of dimension two.

## Where They Live

**Proposition.** The carrier elements are the columns of the algebra: the minimal left ideal $M_4P_0$ consists of the matrices whose only nonzero column is the first, and it is isomorphic to $\mathbb{C}^{4}$.

*Proof.* Left multiplication by $P_0$ selects the first column; the map from the column to the matrix is an isomorphism onto the ideal.

**Corollary.** The dual carrier elements are the rows, and the minimal right ideal $P_0M_4$ consists of the matrices whose only nonzero row is the first.

*Proof.* The transpose of the left statement.

**Corollary.** An operator is a matrix, that is a carrier element times a dual carrier element summed over a basis, which is the content of the operator identification.

*Proof.* The rank-one matrices are $Ξ_{\mathrm{wfn}}\bar\chi^{\dagger}$ and they span the algebra.

**The reading.** The carrier elements are the columns, the dual carrier elements the rows, and the algebra is the space of operators: the three objects are the three ways of looking at a matrix.

## Pairing and Reality

**Proposition.** The module carries an invariant alternating form $\omega$, and the pairing of a carrier element with a dual carrier element is the evaluation; there is no invariant symmetric form.

*Proof.* The Frobenius–Schur indicator of $V_{3/2}$ is $-1$, so the invariant form is alternating and unique up to a scalar.

**Corollary.** The symmetry between a carrier element and its dual is antisymmetric, so a carrier element is never paired with itself to a nonzero scalar.

*Proof.* $\omega(Ξ_{\mathrm{wfn}},Ξ_{\mathrm{wfn}})=0$ for an alternating form.

**Corollary.** The reality condition is quaternionic: there is an anti-linear $T$ with $T^{2}=-1$, and a Majorana element in the strict sense, which would need $T^{2}=+1$, does not exist.

*Proof.* $T\bar T=(-1)^{2j}=-1$ at $2j=3$; a real structure would need $T^{2}=+1$.

**The reading.** The half-integral label forces the alternating pairing and the quaternionic reality condition, exactly as it forces the absence of a real form of the module.

## The Comparison with Order Two

**Proposition.** At order two the module is $V_{1/2}$ of dimension two, the pairing is again alternating, and the quaternionic structure is the multiplication by $j$ on $\mathbb{H}$.

*Proof.* $2j=1$ is odd, so the indicator is $-1$; the module $V_{1/2}$ is $\mathbb{C}^{2}$ with the quaternionic structure of $\mathbb{H}$.

**Corollary.** At order two there are no Weyl halves: the module has dimension two and cannot split into two invariant lines.

*Proof.* A splitting into lines would need two invariant one-dimensional subspaces, and the module is irreducible.

**Corollary.** At order four the number of Weyl carrier elements is two and at order two there is one carrier element; the count is the number of halves, which is two exactly when the module has even dimension greater than two.

*Proof.* The halves exist when the module can be split by the block copy, which needs a two-dimensional block structure.

**The reading.** The words "Weyl" and "Dirac" belong to the row of order four; at order two there is only the carrier element, of dimension two.

## The Boundary

**Against the operator introduction.** That article treats the space of pairs; this one names the members of the pair.

**Against the quaternionic article.** That article computes the indicator; this one reads the reality condition from it.

**Against the Fierz article.** The classification of carrier elements by the rank of the associated operator is the next article.

## The Vocabulary in the Module

**The two-half element.** An element of the module is a two-half element of the algebra, and its four components are the coordinates in the standard basis; the copy acts on it through the three generators, and the weights are the four half-integers.

**The Weyl carrier element.** Under the block copy the module splits into two two-component halves, and a Weyl carrier element is a nonzero element of one half; the Cartan generator acts on the halves with the two signs, so a Weyl carrier element is an eigenvector of the chirality up to a phase.

**The Majorana element.** A Majorana condition is a real structure on the module, and the module of half-integer label does not carry one; the quaternionic structure gives an anti-linear map whose square is minus one, so it defines a symplectic pairing rather than a real form.

**The reading.** The three words name three different objects: an element of the four-dimensional module, an element of a two-dimensional half, and a real element, which does not exist at this order.

## The Check of the Components

**The four components.** A two-half element has four complex components, and the copy acts on them through the three generators; the components are the coordinates in the basis of weight vectors, and the weights are the four half-integers.

**The two halves.** Under the block copy the components split into two pairs, and each pair is a Weyl carrier element; the split is the decomposition of the module under the subgroup, and it is not invariant under the whole copy.

**The reality.** The module has no real structure, so no Majorana condition can be imposed; the quaternionic structure pairs the module with its conjugate, and the pairing is antilinear with square minus one.

## Summary

A carrier element is a vector of the module of dimension four, a Weyl carrier element a vector of one of its two halves of dimension two, and a two-half element a pair of Weyl carrier elements. The two-half element and the carrier element are the same object; the halves are invariant under the block copy and not under the principal one.

The carrier elements are the columns of the algebra and the dual carrier elements its rows; the operators are the matrices. The invariant pairing is alternating, and the reality condition is quaternionic, so a strict Majorana element does not exist at order four.

At order two there is one carrier element of dimension two and no halves.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $V_{3/2}=\mathbb{C}^{4}$ | the carrier elements and the two-half elements |
| $S_{\pm}$ | the Weyl halves, dimension two |
| $(\tfrac12,\tfrac12)$ | the labels of the halves |
| $\omega$ | the invariant alternating form |

## Further Reading

- [Introduction to the Spin-$\tfrac32$ Carrier at $n=4$](introduction-to-the-spin-three-halves-carrier-at-n-4.html), for the operator space.
- [The Quaternionic Structure of the Module: Why $V_{3/2}$ Admits Real Forms](the-quaternionic-structure-of-the-module-at-n-4.html), for the reality conditions.
- [The Fierz–Kofink Identities and the Classification of the Operators at $n=4$](the-fierz-kofink-identities-and-the-classification-of-the-operators-at-n-4.html), for the classification.
- [The Three Levels of the Spin-Half Carrier](the-three-levels-of-the-spin-half-carrier.html), for the row at order two.
- [The Spin-$\tfrac32$ Carrier and the Minimal Left Ideals](the-spin-three-halves-carrier-and-the-minimal-left-ideals-at-n-4.html), for the ideals.
