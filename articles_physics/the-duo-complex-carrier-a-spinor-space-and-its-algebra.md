# __The Duo-Complex Carrier: A Spinor Space and Its Algebra__

----> <a href="../articles_physics_simplified/the-duo-complex-carrier-a-spinor-space-and-its-algebra_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The object.** Once an axis $\vec u_{\mathrm r}$ is chosen, the biquaternion algebra splits into two minimal left ideals
$$
S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm\pm},\qquad \mathbb{B}=S_+\oplus S_-.
$$
Each is a **carrier**: a complex two-dimensional space on which the algebra acts from the left. This article states the type of one carrier. **A carrier is not an algebra with a unit.** It is a two-dimensional complex space carrying an ordered pair: a right identity and a nilpotent.

**The name, once, and what it is not.** On $S_\pm$ the two elements
$$
Q_{\mathrm{id}}:=\tilde\Pi_{\mathrm{id},\pm\pm},\qquad Q_{\mathrm{nil}}:=\vec\Pi_{\mathrm{nil},\mp\pm}
$$
satisfy the four relations
$$
Q_{\mathrm{id}}^2=Q_{\mathrm{id}},\qquad Q_{\mathrm{id}}Q_{\mathrm{nil}}=0,\qquad Q_{\mathrm{nil}}Q_{\mathrm{id}}=Q_{\mathrm{nil}},\qquad Q_{\mathrm{nil}}^2=0.
$$
The complex algebra with basis $\{Q_{\mathrm{id}},Q_{\mathrm{nil}}\}$ and these four relations is what the corpus calls the **duo-complex algebra** $\mathcal D$ ([Duo-Complex Numbers](../articles_maths/duo-complex-numbers.html), §*The Peirce Carrier*; [The Peirce Carrier as an Algebra](../articles_maths/the-peirce-carrier-as-an-algebra.html)). The identification $S_+\cong\mathcal D$ is the corpus's own theorem. **It is not the dual-number algebra $\mathbb{C}[\varepsilon]/(\varepsilon^2)$**: that algebra is commutative and unital and is the type of the defective centraliser (article A9). The duo-complex algebra is nonunital and noncommutative. The four relations are printed here first, before the name, so that the corpus's nonstandard word cannot be read as the standard *dual*.

## 1. The Four Products and the Missing Unit

**The multiplication table.** In the basis $\{Q_{\mathrm{id}},Q_{\mathrm{nil}}\}$: $Q_{\mathrm{id}}$ is idempotent; $Q_{\mathrm{nil}}$ is nilpotent; $Q_{\mathrm{nil}}Q_{\mathrm{id}}=Q_{\mathrm{nil}}$ while $Q_{\mathrm{id}}Q_{\mathrm{nil}}=0$; $Q_{\mathrm{nil}}^2=0$.

**The right identity.** $Q_{\mathrm{id}}$ is a right identity: $Q_{\mathrm{id}}^2=Q_{\mathrm{id}}$ and $Q_{\mathrm{nil}}Q_{\mathrm{id}}=Q_{\mathrm{nil}}$. It is not a left identity: $Q_{\mathrm{id}}Q_{\mathrm{nil}}=0\neq Q_{\mathrm{nil}}$. **There is no two-sided unit.** Any candidate unit $u=aQ_{\mathrm{id}}+bQ_{\mathrm{nil}}$ has $Q_{\mathrm{nil}}u=aQ_{\mathrm{nil}}$, so acting from the left on $Q_{\mathrm{nil}}$ fixes $a=1$; and $uQ_{\mathrm{nil}}=0$, which cannot be $Q_{\mathrm{nil}}$. So no element is a two-sided identity.

**The radical.** $\mathbb{C}Q_{\mathrm{nil}}$ is a square-zero two-sided ideal, and the only nonzero proper two-sided ideal: any ideal containing an element with a nonzero $Q_{\mathrm{id}}$-coefficient contains $Q_{\mathrm{id}}$, hence the whole algebra. It is the radical, and it is the line of non-invertible directions.

**The centre.** An element $z=aQ_{\mathrm{id}}+bQ_{\mathrm{nil}}$ commutes with $Q_{\mathrm{nil}}$ iff $b=0$ ($zQ_{\mathrm{nil}}=0$, $Q_{\mathrm{nil}}z=aQ_{\mathrm{nil}}$), so the centre is zero. **The carrier has no centre at all**, in contrast to the reduced layer, whose centre is the whole of it.

**The unitisation.** Adjoining a unit gives $T_2(\mathbb{C})$, the upper triangular matrices ([The Unitisation and the Matrix Model of the Duo-Complex Algebra](../articles_maths/the-unitisation-and-the-matrix-model-of-the-duo-complex-algebra.html)). The same article realises the carrier itself as the subalgebra of $M_2(\mathbb{C})$ whose second column is zero: matrices $\begin{pmatrix}a&0\\b&0\end{pmatrix}$ with $aQ_{\mathrm{id}}+bQ_{\mathrm{nil}}$ the entry pair. The carrier is the matrices with one column: a spinor space, not an algebra with an identity.

**Same dimension, different algebra.** A carrier and the context of article A2 are both two-complex-dimensional and both carry an idempotent. They are not the same algebra: the context is unital, commutative and semisimple with two central idempotents; the carrier is nonunital, noncommutative, with a right identity only, centre zero and a square-zero radical. The dimension cannot tell them apart; the unit, the commutativity and the centre can. **The two-complex-dimensional types of the block are two different algebras and must not be identified.**

## 2. The Carrier Is a Right Module, Not a Two-Sided Module

$S_+$ is a right module over the diagonal $\mathbb{A}_{\vec u}$ (multiply on the right by elements of $\mathbb{A}_{\vec u}$), and a left module over the whole of $\mathbb{B}$ (multiply on the left). It is not a two-sided module over $\mathbb{A}_{\vec u}$: right multiplication by $Q_{\mathrm{id}}$ is the identity on the carrier, left multiplication by $Q_{\mathrm{id}}$ annihilates the nilpotent line. **The asymmetry of the two products is the carrier's type.**

## 3. The Physics of the Carrier

**A spinor space is a carrier, not a unit.** The carrier carries one value of a binary measurement: its complex dimension is two (the pair of complex coordinates $Q_{\varsigma\varsigma'}$ with one index fixed). "The spinor space is the space of one value" means: $S_+$ is the space of states that the projector $\tilde\Pi_{\mathrm{id},++}$ selects on the right; it does not mean an object with its own unit, metric, norm or probability.

**The norm lives in the sector.** An element of $S_+$ has no norm of its own inside the carrier. The biquaternion star and the Born pairing act on $\mathbb{B}$; a carrier has the Hermitian structure induced from the sector.

**The radical is the non-invertible line.** $Q_{\mathrm{nil}}$ is the radical; an element $aQ_{\mathrm{id}}+bQ_{\mathrm{nil}}$ is invertible in the right-module sense exactly with $a\neq0$. The radical line is the direction along which the carrier loses invertibility: the shift from one value to the other.

**What is not claimed.** The carrier is not a Hilbert space, not a factor, not a probability space, and not an algebra with unit. No dynamics is stated. The label "duo-complex" is not the dual numbers.

## 4. What This Article Does Not Claim

It does not claim that the carrier is an algebra with unit or a Hilbert space. It does not claim a tensor product of the carrier with a classical factor (article A4 says why). It does not claim that the duo-complex algebra is the dual numbers. It does not claim that the carrier has an outcome index; the index is the carrier label, written once.

## Summary

- One carrier $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm\pm}$ is a complex two-dimensional space, the space of one value.
- With $Q_{\mathrm{id}}=\tilde\Pi_{\mathrm{id},\pm\pm}$ and $Q_{\mathrm{nil}}=\vec\Pi_{\mathrm{nil},\mp\pm}$ it satisfies $Q_{\mathrm{id}}^2=Q_{\mathrm{id}}$, $Q_{\mathrm{id}}Q_{\mathrm{nil}}=0$, $Q_{\mathrm{nil}}Q_{\mathrm{id}}=Q_{\mathrm{nil}}$, $Q_{\mathrm{nil}}^2=0$ — the corpus's duo-complex algebra $\mathcal D$.
- Right identity $Q_{\mathrm{id}}$, no left identity, no two-sided unit; centre zero; the only nonzero proper two-sided ideal is the square-zero line $\mathbb{C}Q_{\mathrm{nil}}$.
- $\mathcal D$ is not the commutative unital dual-number algebra $\mathbb{C}[\varepsilon]/(\varepsilon^2)$; the unitisation is $T_2(\mathbb{C})$, the matrix model is the matrices with second column zero.
- $S_\pm$ is a right module over the diagonal and a left module over $\mathbb{B}$; it is not a two-sided module.
- A spinor space is a carrier, not a unit; the norm lives in the sector, the radical is the non-invertible line.

## Summary of Notation

| symbol | meaning |
|---|---|
| $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm\pm}$ | the two carriers, the minimal left ideals, complex dimension two |
| $Q_{\mathrm{id}},Q_{\mathrm{nil}}$ | the carrier's idempotent and nilpotent basis |
| $\mathcal D$ | the duo-complex algebra, the type of the carrier |
| $\mathbb{C}Q_{\mathrm{nil}}$ | the radical, the square-zero line |
| $T_2(\mathbb{C})$ | the unitisation (upper triangular matrices) |

## Further Reading

- [Duo-Complex Numbers](../articles_maths/duo-complex-numbers.html)
- [The Element and the Multiplication of the Duo-Complex Algebra](../articles_maths/the-element-and-the-multiplication-of-the-duo-complex-algebra.html)
- [The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra](../articles_maths/the-idempotents-the-nilpotents-and-the-zero-divisors-of-the-duo-complex-algebra.html)
- [The Ideals and the Nilradical of the Duo-Complex Algebra](../articles_maths/the-ideals-and-the-nilradical-of-the-duo-complex-algebra.html)
- [The Peirce Carrier as an Algebra](../articles_maths/the-peirce-carrier-as-an-algebra.html)
- [The Unitisation and the Matrix Model of the Duo-Complex Algebra](../articles_maths/the-unitisation-and-the-matrix-model-of-the-duo-complex-algebra.html)
- [Spinors as Peirce Coordinates in the Reduced Biquaternion Algebra](../articles_maths/spinors-as-peirce-coordinates-in-the-reduced-biquaternion-algebra.html)
- [The Chosen Axis: One Direction, One Involution, One Bit](the-chosen-axis-one-direction-one-involution-one-bit.html)
