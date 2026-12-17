# __Exercise: The Four Corners of a Two-Qubit State__

----> <a href="../articles_physics_simplified/exercise-the-four-corners-of-a-two-qubit-state_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This is one of the exercises of the multi-qubit series. It takes the corner decomposition of *The Rank-Two Split of $M_4(\mathbb{C})$* and computes it on three states, in the product basis, by hand. The point is not the arithmetic but the last problem: two states with identical *nuclear norms* of their corners and different corners.

**What is assumed.** The algebra is $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}\cong\mathsf M_4(\mathbb{C})$ and the split is by the coarse idempotent $P$ of rank two, as in *The Rank-Two Split of $M_4(\mathbb{C})$* and *The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy*. Nothing is restated.

**Notation.** In the product basis of rank-one idempotents $(\widetilde\Pi_{\mathrm{id},00},\widetilde\Pi_{\mathrm{id},01},\widetilde\Pi_{\mathrm{id},10},\widetilde\Pi_{\mathrm{id},11})$ let

$$
P=\operatorname{diag}(1,1,0,0),\qquad Q=1-P=\operatorname{diag}(0,0,1,1).
$$

The four corners of $\rho$ are $A_{11}=P\rho P$, $A_{12}=P\rho Q$, $A_{21}=Q\rho P$, $A_{22}=Q\rho Q$, each a $2\times2$ block, and $\rho=A_{11}+A_{12}+A_{21}+A_{22}$.

## Problem 1: The Three Corners

**Statement.** For each state, write $\rho$, compute the four corners, their traces, and the nuclear norm $\lVert A_{12}\rVert_{*}$ (the sum of the singular values).

**(a) The Bell state** $\widetilde\Pi_{\mathrm{id},\Phi_{+}}$, the pure-state idempotent of the auxiliary module vector $v_{\Phi_{+}}=\tfrac{1}{\sqrt2}(e_0\otimes e_0+e_1\otimes e_1)$.

$$
\rho=\frac12
\begin{pmatrix}
1&0&0&1\\
0&0&0&0\\
0&0&0&0\\
1&0&0&1
\end{pmatrix},
\qquad
A_{11}=\frac12\begin{pmatrix}1&0\\0&0\end{pmatrix},
\quad
A_{12}=\frac12\begin{pmatrix}0&1\\0&0\end{pmatrix},
\quad
A_{21}=\frac12\begin{pmatrix}0&0\\1&0\end{pmatrix},
\quad
A_{22}=\frac12\begin{pmatrix}0&0\\0&1\end{pmatrix}.
$$

**(b) The product state** $\widetilde\Pi_{\mathrm{id},00}$.

$$
A_{11}=\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad A_{12}=A_{21}=A_{22}=0 .
$$

**(c) The product state** $\widetilde\Pi_{\mathrm{id},+0}$, the pure-state idempotent of the auxiliary module vector $v_{+0}=\tfrac{1}{\sqrt2}(e_0\otimes e_0+e_1\otimes e_0)$.

$$
A_{11}=\frac12\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad
A_{12}=\frac12\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad
A_{21}=\frac12\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad
A_{22}=\frac12\begin{pmatrix}1&0\\0&0\end{pmatrix}.
$$

**Answer, tabulated.**

| state | $\operatorname{tr}A_{11}$ | $\operatorname{tr}A_{22}$ | rank $A_{12}$ | $\lVert A_{12}\rVert_{*}$ | $p_{0}$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\widetilde\Pi_{\mathrm{id},\Phi_{+}}$ | $\tfrac12$ | $\tfrac12$ | $1$ | $\tfrac12$ | $\tfrac12$ |
| $\widetilde\Pi_{\mathrm{id},00}$ | $1$ | $0$ | $0$ | $0$ | $1$ |
| $\widetilde\Pi_{\mathrm{id},+0}$ | $\tfrac12$ | $\tfrac12$ | $1$ | $\tfrac12$ | $\tfrac12$ |
| $\widetilde\Pi_{\mathrm{id},10}$ | $0$ | $1$ | $0$ | $0$ | $0$ |

The last column is the probability that the first qubit reads $0$, and in every row it equals $\operatorname{tr}A_{11}$. **The diagonal corners carry the marginal and nothing else.**

## Problem 2: Two Identities

**Statement.** (a) Show $\operatorname{tr}A_{11}+\operatorname{tr}A_{22}=1$. (b) Show that for a pure state $A_{12}$ has rank at most one and that $\lVert A_{12}\rVert_{*}^{2}=p_{0}p_{1}$, so that $2\lVert A_{12}\rVert_{*}=2\sqrt{p_{0}p_{1}}$.

**Solution of (a).** The trace is linear and $\operatorname{tr}(P\rho P)+\operatorname{tr}(Q\rho Q)=\operatorname{tr}((P+Q)\rho(P+Q))-\operatorname{tr}(P\rho Q)-\operatorname{tr}(Q\rho P)$, and the cross terms vanish because $PQ=0$. So the sum is $\operatorname{tr}\rho=1$.

**Solution of (b).** For the pure state $\tilde\rho_\psi=\widetilde\Pi_\psi$ write the amplitude array as a $2\times2$ matrix $c$. Then $A_{12}=u\,v^{\dagger}$ with $u=(c_{00},c_{01})^{\mathsf T}$ the column of first-qubit-$0$ amplitudes and $v=(c_{10},c_{11})^{\mathsf T}$ the column of first-qubit-$1$ amplitudes. A rank-one matrix has one singular value, $\lVert A_{12}\rVert_{*}=\lVert u\rVert\lVert v\rVert$, and $\lVert u\rVert^{2}=p_{0}$, $\lVert v\rVert^{2}=p_{1}$. So $\lVert A_{12}\rVert_{*}^{2}=p_{0}p_{1}$.

**The check on the table.** Bell: $p_{0}p_{1}=\tfrac14$, $\lVert A_{12}\rVert_{*}=\tfrac12$ ✓. Product $\widetilde\Pi_{\mathrm{id},+0}$: $p_{0}p_{1}=\tfrac14$, $\lVert A_{12}\rVert_{*}=\tfrac12$ ✓. Product $\widetilde\Pi_{\mathrm{id},00}$: $p_{1}=0$, nuclear norm $0$ ✓.

## Problem 3: The Trap

**Statement.** The quantity $2\lVert A_{12}\rVert_{*}=2\sqrt{p_{0}p_{1}}$ is *not* the concurrence. Exhibit a state where the two differ.

**Solution.** Take

$$
v_\psi=\frac{1}{\sqrt3}\bigl(e_0\otimes e_0+e_0\otimes e_1+e_1\otimes e_0\bigr),
\qquad
c=\frac{1}{\sqrt3}\begin{pmatrix}1&1\\1&0\end{pmatrix},
\qquad
\widetilde\Pi_\psi=\frac{v_\psi v_\psi^{*}}{v_\psi^{*}v_\psi}.
$$

Then $p_{0}=\tfrac23$, $p_{1}=\tfrac13$, so $2\sqrt{p_{0}p_{1}}=\tfrac{2\sqrt2}{3}\approx0.943$, while

$$
C=2\lvert\det c\rvert=2\cdot\frac{1}{3}\left\lvert 0-1\right\rvert=\frac23\approx0.667 .
$$

**The reason, and it is the article's point.** $\lVert A_{12}\rVert_{*}$ is a function of the two *marginals only*; it is the same for every state with the same marginals, entangled or not. The concurrence is a function of the *phase relation* between the two columns of $c$ — the determinant — and it is invariant under the local group, which the nuclear norm is not. **The corner data is the marginal data; the entanglement is in the corner's phase, and the nuclear norm throws the phase away.**

**The second trap, from the table.** The Bell state and $\widetilde\Pi_{\mathrm{id},+0}$ have the same corner traces *and* the same nuclear norm, and one is maximally entangled while the other is a product. Their corners differ — $\tfrac12\begin{pmatrix}0&1\\0&0\end{pmatrix}$ against $\tfrac12\begin{pmatrix}1&0\\0&0\end{pmatrix}$ — and no scalar built from singular values of the corner alone can tell them apart, because both have singular values $(\tfrac12,0)$.

## Problem 4: The Reduction

**Statement.** Show that $\operatorname{Tr}_2\rho$ equals the sum of the reductions of the diagonal corners, and compute it for the three states.

**Solution.** By *Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners*, $\operatorname{Tr}_2\rho=\sum_l(1\otimes Q_l)\rho(1\otimes Q_l)$ over a family $\{Q_l\}$ on the second factor. Take the family to be the two projectors of the second qubit's basis; the sum keeps exactly the entries whose second index agrees in row and column, so it keeps every entry of $A_{11}$ and $A_{22}$ that is already diagonal in the second index, and it kills $A_{12}$ and $A_{21}$ on these three states because their only entries are off-diagonal there. Tracing out the second index then gives $\operatorname{diag}(p_{0},p_{1})$.

| state | $\operatorname{Tr}_2\rho$ |
| --- | --- |
| $\widetilde\Pi_{\mathrm{id},\Phi_{+}}$ | $\tfrac12\mathrm I$ |
| $\widetilde\Pi_{\mathrm{id},00}$ | $\operatorname{diag}(1,0)$ |
| $\widetilde\Pi_{\mathrm{id},+0}$ | $\tfrac12\mathrm I$ |

The Bell state and the product state $\widetilde\Pi_{\mathrm{id},+0}$ have the same reduction; the difference between them is entirely in the discarding. **A reduction that agrees does not mean a state that agrees**, and the discarded parameters number $d_A^{2}(d_B^{2}-1)=12$ at two qubits.

## What the Exercise Shows

Four corners, four traces, one nuclear norm: the marginal data, reproduced twice. The entanglement appears only when the corner is kept as a matrix with its phase, which is why the corpus writes the concurrence as a determinant and not as a norm. Two states with identical marginals and identical corner spectra can be a Bell pair and a product, and only the off-diagonal *entry* distinguishes them.

## Further Reading

- [The Rank-Two Split of $M_4(\mathbb{C})$](../articles_maths/the-rank-two-split-of-m4c.html). The corners and their multiplication.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](../articles_maths/registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The identity used in Problem 4.
- [The Three Forms on the Square: Nine Pairings, Two Invariants, and the Multi-Qubit Concurrence](../articles_maths/the-three-forms-on-the-square-of-two-qubits.html). Why the determinant, and not a norm, measures entanglement.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The parent article, and the reduction's blindness.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](../articles_maths/biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The proof-level algebraic statement in Part VI; this physics article is its adaptation and numerical check.
