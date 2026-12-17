# __The Three Forms on the Square: Nine Pairings, Two Invariants, and the Multi-Factor Concurrence__

## Introduction

**What this article is.** A count and an identification. *The Three Canonical Forms on $\mathbb{C}^2$* fixes the symmetric form $\varepsilon$, the Hermitian form $h$ and the alternating form $\omega$ on $S=\mathbb{C}^2$. *The Tensor Square of $\mathbb{C}^2$* fixes the decomposition $S\otimes S=\operatorname{sym}^2S\oplus\Lambda^2S$, with $4=3+1$. Neither article squares the three forms. This one does, and the count that comes out is the reason two-factor entanglement is measured by a single object.

**The claim, in three parts.**

1. **Nine pairings, three types.** Each of the three forms can be placed on either factor of $S\otimes S$, giving nine bilinear forms on a four-dimensional space: two symmetric, two alternating, five Hermitian. The type of a product is the product of the types, and the two sign flips of an alternating form are what make $\omega\otimes\omega$ symmetric.
2. **Two invariants diagonally, one locally.** Under the diagonal $\mathrm{SL}(2,\mathbb{C})$ the invariant bilinear forms on $S\otimes S$ are two-dimensional, spanned by $\varepsilon\otimes\varepsilon$ and $\omega\otimes\omega$, and both are nondegenerate. Under the *local* group $\mathrm{SL}(2,\mathbb{C})\times\mathrm{SL}(2,\mathbb{C})$, which changes the basis of each factor separately, only $\omega\otimes\omega$ survives. That drop from two to one is the algebraic reason the concurrence is a single number.
3. **One determinant, read twice.** The singlet is $\omega$ read as an element of $\Lambda^2S$; the concurrence of a pure two-factor state is $\omega$ applied to the two columns of the coefficient matrix. The same form supplies the entangled vector and the number that measures it, and that is why the two-factor case has one entanglement monotone and not a family.

**What is used and what is new.** The three forms and the square are the corpus's. New here: the table of the nine pairings with their types, the two-dimensionality of the invariant forms on the square, and the reading of $\det c$ as $\omega$ evaluated on the columns.

**The order.** *The Nine Pairings* gives the table. *The Two Invariants* proves the two-dimensionality and nondegeneracy. *The Determinant* states the reading and checks it on four states. *What the Count Says* draws the consequence. *Limits* fixes what is not claimed.

## The Nine Pairings

**The table.** A pairing is a choice of one form for each factor. The type of the product is the product of the types, with $\text{alt}\cdot\text{alt}=\text{sym}$ because two sign flips cancel.

| first factor | second factor | form on $S\otimes S$ | type | space of such forms |
| --- | --- | --- | --- | ---: |
| $\varepsilon$ | $\varepsilon$ | $\varepsilon\otimes\varepsilon$ | symmetric | $10$ |
| $\omega$ | $\omega$ | $\omega\otimes\omega$ | symmetric | $10$ |
| $\varepsilon$ | $\omega$ | $\varepsilon\otimes\omega$ | alternating | $6$ |
| $\omega$ | $\varepsilon$ | $\omega\otimes\varepsilon$ | alternating | $6$ |
| $h$ | $h$ | $h\otimes h$ | Hermitian | $16$ |
| $h$ | $\varepsilon$ | $h\otimes\varepsilon$ | Hermitian | $16$ |
| $\varepsilon$ | $h$ | $\varepsilon\otimes h$ | Hermitian | $16$ |
| $h$ | $\omega$ | $h\otimes\omega$ | Hermitian | $16$ |
| $\omega$ | $h$ | $\omega\otimes h$ | Hermitian | $16$ |

**The count of types.** Two symmetric, two alternating, five Hermitian. The asymmetry is not an accident of the table: it is the count of ordered pairs from a set of three with one element, $h$, distinguishable by its conjugation behaviour.

**The sign that produces a symmetric product.** For $a,b,c,d\in S$,

$$
(\omega\otimes\omega)(a\otimes b,\,c\otimes d)=\omega(a,c)\,\omega(b,d)=\omega(c,a)\,\omega(d,b),
$$

because $\omega$ changes sign twice. A single alternating factor changes sign once, which is the alternating row. **An alternating form on a two-dimensional space is the only source of a symmetric product with an odd total degree**, and that is the algebraic origin of the singlet.

## The Two Invariants

**The invariant forms, diagonally.** An $\mathrm{SL}(2,\mathbb{C})$-invariant bilinear form on $S\otimes S$ is an invariant element of $(S^{*})^{\otimes4}$, and the invariant space of four spinor indices is two-dimensional, spanned by the two ways of pairing them. Concretely the two are

$$
\varepsilon\otimes\varepsilon
\qquad\text{and}\qquad
\omega\otimes\omega ,
$$

and the statement of this section is that these two span the whole invariant space: **two, not one, and not three.**

**Both are nondegenerate.** In the product basis $(e_0\otimes e_0,\,e_0\otimes e_1,\,e_1\otimes e_0,\,e_1\otimes e_1)$, the matrix of $\omega\otimes\omega$ is

$$
\begin{pmatrix}
0&0&0&1\\
0&0&-1&0\\
0&-1&0&0\\
1&0&0&0
\end{pmatrix},
\qquad \det=1 ,
$$

and the matrix of $\varepsilon\otimes\varepsilon$ is the corresponding array of $\varepsilon$'s with the same determinant. So both invariants are nondegenerate forms on a four-dimensional space, and neither is a metric of definite signature.

**What the two see.** $\varepsilon\otimes\varepsilon$ is the form of the symmetric square read in the product basis; $\omega\otimes\omega$ is the form whose only nonvanishing entries pair $e_0\otimes e_0$ with $e_1\otimes e_1$ and $e_0\otimes e_1$ with $e_1\otimes e_0$. The second is the one that vanishes on the three triplet directions taken singly and pairs them with their partners, and it is the one that survives as the symplectic structure of the composed system.

**The local group keeps one of them.** Let $u\otimes v$ act with $u,v\in\mathrm{SL}(2,\mathbb{C})$. Then

$$
(\omega\otimes\omega)(ua\otimes vb,\,uc\otimes vd)=(\det u)(\det v)\,\omega(a,c)\omega(b,d)=\omega(a,c)\omega(b,d),
$$

so $\omega\otimes\omega$ is invariant under the local group. The same computation for $\varepsilon\otimes\varepsilon$ gives $\varepsilon(a,c)\varepsilon(b,d)$ only when $u=v$, so it is invariant diagonally and not locally. **The local group is the one that matters physically** — a basis change in one subsystem is not a basis change in the other — and its unique invariant bilinear form is $\omega\otimes\omega$. One invariant, one measure.

**The mixed pairings are not invariants.** $\varepsilon\otimes\omega$ is invariant under the diagonal $\mathrm{SL}(2)$ only up to the sign of one factor, and its invariance group is smaller. The corpus uses it, in the form of the twisted product of *The Tensor Square of $\mathbb{C}^2$*, but it is not an invariant of the full group and it is not one of the two.

## The Determinant

**The reading.** Let $v_\psi=\sum_{i,j}c_{ij}\,e_i\otimes e_j$ be the auxiliary module vector in $S\otimes S$, with $c$ the $2\times2$ matrix of coefficients, and let $\widetilde\Pi_\psi=v_\psi v_\psi^{*}/(v_\psi^{*}v_\psi)$ be the pure state it represents in $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}$. The two columns of $c$ are vectors of $S$, and

$$
\det c=\omega(\text{column}_1,\text{column}_2) ,
$$

the alternating form applied to the pair of columns. So $\det c$ is a reading of $\omega$ — the same form that produced the singlet — and it is the unique invariant of the coefficient matrix under the local group, since $\det(ucv^{\mathsf T})=\det u\,\det c\,\det v=\det c$ for $u,v\in\mathrm{SL}(2,\mathbb{C})$ and the determinant is the only such polynomial of degree two. Under the diagonal group there is a second quadratic invariant, $\left(\psi_{01}-\psi_{10}\right)^{2}$, and it is blind to entanglement: it is the square of the antisymmetric part and it is nonzero for a product state.

**The concurrence.** For a normalised pure state the concurrence is $C=2\lvert\det c\rvert$. The factor two normalises the maximally entangled states to one.

**The check, on four states.** Every entry is exact.

| state | module representative $v_\psi$ | $c$ | $\det c$ | $C=2\lvert\det c\rvert$ |
| --- | --- | --- | ---: | ---: |
| $\widetilde\Pi_{\mathrm{id},00}$ | $e_0\otimes e_0$ | $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | $0$ | $0$ |
| $\widetilde\Pi_{\psi}$ | $(e_0\otimes e_0+e_0\otimes e_1)/\sqrt2$ | $\tfrac{1}{\sqrt2}\begin{pmatrix}1&1\\0&0\end{pmatrix}$ | $0$ | $0$ |
| $\widetilde\Pi_{\psi'}$ | $(e_0\otimes e_0+e_1\otimes e_1)/\sqrt2$ | $\tfrac{1}{\sqrt2}\begin{pmatrix}1&0\\0&1\end{pmatrix}$ | $\tfrac12$ | $1$ |
| $\widetilde\Pi_{\psi''}$ | $(e_0\otimes e_1-e_1\otimes e_0)/\sqrt2$ | $\tfrac{1}{\sqrt2}\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ | $-\tfrac12$ | $1$ |

**The reading of the table.** The two product states have linearly dependent columns and zero determinant. The two maximally entangled states have maximal determinant in modulus, and the singlet differs from the triplet state only in the *sign*: the determinant sees the singlet and the $m=0$ triplet as two signs of one modulus. That is the quantitative form of the statement that the singlet is $\omega$, since the state whose coefficient matrix is $\omega$ itself has $\det\omega=1$ and $C=2$ — the unnormalised singlet.

**Why the sign is not observable.** $C$ uses the modulus. The sign of $\det c$ records the orientation of the pair of columns, which a basis change in one factor flips. The entanglement is the modulus; the sign is the frame.

## What the Count Says

**One form, two jobs.** The nine pairings contain exactly one form that is alternating in one factor and alternating in the other, hence symmetric overall: $\omega\otimes\omega$. The same $\omega$ supplies the singlet vector, since $\Lambda^2S=\mathbb{C}\omega$, and the determinant, since $\det c=\omega(\text{col}_1,\text{col}_2)$. So the two facts of the two-factor case that look independent — *there is a singlet* and *there is a concurrence* — are one fact about one form.

**The count of invariants is the count of monotones.** Under the local group the invariant space is one-dimensional, generated by $\omega\otimes\omega$, so a polynomial entanglement measure of degree two is unique up to scale, and the concurrence is it. The diagonal group has a second invariant, and that invariant is not a measure of entanglement but a measure of the state's own antisymmetry — which is why the two-factor case has one monotone and three factors have several.

**The comparison with three systems.** For three factors the invariant space of six spinor indices is larger, and the corresponding measures are not unique: the three-tangle and the pairwise concurrences are different invariants and none of them dominates. The two-system case is the last in which the count leaves nothing to choose.

## Limits

The article treats pure states and forms. The extension of the concurrence to mixed states by the convex roof is a statement about a convex set and not about $\omega$, and it is not made here. The article does not claim that $\omega$ is the only invariant form: it is the only one invariant under the local group, and under the diagonal group $\varepsilon\otimes\varepsilon$ sits beside it. The two correspond to the two summands of $4=3+1$, and the choice between seeing them is a choice of which projection one applies to the state.

## Summary

The three forms on $S$ give nine pairings on $S\otimes S$; the diagonal invariants are two, $\varepsilon\otimes\varepsilon$ and $\omega\otimes\omega$, the local invariant is one, $\omega\otimes\omega$, and it is nondegenerate; it is symmetric precisely because an alternating form flips sign twice, and it is the same form that gives the singlet, $\Lambda^2S=\mathbb{C}\omega$, and the concurrence, $C=2\lvert\omega(\text{col}_1,\text{col}_2)\rvert=2\lvert\det c\rvert$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $S=\mathbb{C}^{2}$ | the defining module |
| $\varepsilon$ | the symmetric nondegenerate form on $S$ |
| $\omega$ | the alternating nondegenerate form on $S$ |
| $h$ | the Hermitian form on $S$ |
| $c$ | the $2\times2$ coefficient matrix of the auxiliary module vector of a two-factor state |
| $\det c$ | $\omega$ applied to the two columns of $c$ |
| $C=2\lvert\det c\rvert$ | the concurrence of a pure two-factor state |

## Further Reading

- [The Three Canonical Forms on $\mathbb{C}^2$](the-three-canonical-forms-on-c2.html). The three forms before squaring.
- [The Tensor Square of $\mathbb{C}^2$](the-tensor-square-of-c2.html). The decomposition $4=3+1$ and the twisted product.
- [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html). Why a second index is a second subsystem.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The basis in which the coefficient matrix is written.
