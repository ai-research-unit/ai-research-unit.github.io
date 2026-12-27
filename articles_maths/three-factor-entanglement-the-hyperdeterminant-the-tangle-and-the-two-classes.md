# __Three-Factor Entanglement: The Hyperdeterminant, the Tangle and the Two Classes__

## Introduction

For two two-level factors the entanglement of a pure state is measured by the concurrence, a quadratic form of the Schmidt coefficients. For three factors the quadratic invariant is absent by parity, and the first genuine invariant is quartic: Cayley's hyperdeterminant of a $2\times2\times2$ tensor. Its modulus, normalized so that the Greenberger–Horne–Zeilinger state has tangle one, is the three-tangle $\tau=4\lvert\operatorname{Hdet}\rvert$. This article establishes the parity no-go for a quadratic invariant, defines the hyperdeterminant and the tangle, computes the GHZ and W entries, and states the two genuine classes of three-qubit pure states under stochastic local operations. It is the general three-factor layer required by [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html) and by [Multi-Factor Registers: The Three Obstructions and the Composition Counts](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html); the physics treatment is [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html).

Throughout, a pure state of three two-level factors is a rank-one Hermitian idempotent $\rho$ in $M_2(\mathbb C)^{\otimes3}\cong M_8(\mathbb C)$ with $\operatorname{tr}\rho=1$. With the computational basis $v_{ijk}=v_i\otimes v_j\otimes v_k$ and a unit vector representative $v=\sum_{i,j,k}a_{ijk}\,v_{ijk}$,
$$
\sum_{i,j,k\in\{0,1\}}\lvert a_{ijk}\rvert^2=1,\qquad \rho=vv^*,
$$
so the state depends on the ray of $v$ and not on the phase of the amplitude representative. The reduced state $\rho_A$ is the partial trace over $B$ and $C$, and $\rho_{AB}$ over $C$.

## Parity and the Absence of a Quadratic Invariant

Let $G=SL_2(\mathbb C)^3$ act on $V=\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2$ by local transformations. A homogeneous quadratic invariant of $G$ on $V$ is a $G$-invariant symmetric bilinear form on $V^*$ (equivalently on $V$ via the identification of $V$ and $V^*$ by the standard pairing). The invariant bilinear forms on the defining representation $\mathbb C^2$ of $SL_2(\mathbb C)$ are the scalar multiples of the alternating form
$$
\omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad \omega^{\mathsf T}=-\omega.
$$
The $G$-invariant bilinear forms on the tensor cube are therefore the scalar multiples of $\omega^{\otimes3}$. Under transpose,
$$
(\omega^{\otimes3})^{\mathsf T}=(-1)^3\omega^{\otimes3}=-\omega^{\otimes3},
$$
so $\omega^{\otimes3}$ is alternating, not symmetric. There is no nonzero $G$-invariant symmetric bilinear form, hence no nonzero quadratic invariant.

**Proposition (parity no-go).** For $n$ two-level factors, the invariant bilinear form $\omega^{\otimes n}$ is symmetric when $n$ is even and alternating when $n$ is odd. In particular, for $n=3$ there is no nontrivial quadratic invariant of $SL_2(\mathbb C)^3$ on $\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2$.

**Remark (the norm and the complexified group).** Under the compact local unitary group $SU(2)^3$ the Hermitian norm is invariant; it is the trivial quadratic invariant of the unitary group and does not distinguish entanglement classes. The statement above concerns holomorphic invariants of the complexified local group, which are the polynomial invariants used in the classification. The first nontrivial invariant is therefore quartic.

**The parity rule in the biquaternion language.** The antisymmetry of $\omega^{\otimes3}$ is the same parity that in [Multi-Factor Registers](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html) collapses the corner sign patterns to two eigenspaces: a sign $(-1)^k$ attached to the number of factors in the anti-Hermitian class. Both statements are instances of the rule that an odd tensor power of an alternating form is alternating.

## Cayley's Hyperdeterminant

**Definition.** For a $2\times2\times2$ array $a=(a_{ijk})$, Cayley's hyperdeterminant is
$$
\begin{aligned}
\operatorname{Hdet}(a)={}&
a_{000}^{2}a_{111}^{2}+a_{001}^{2}a_{110}^{2}+a_{010}^{2}a_{101}^{2}+a_{100}^{2}a_{011}^{2}\\
&-2\bigl(a_{000}a_{001}a_{110}a_{111}+a_{000}a_{010}a_{101}a_{111}
 +a_{000}a_{100}a_{011}a_{111}\\
&\qquad\qquad +a_{001}a_{010}a_{101}a_{110}+a_{001}a_{100}a_{011}a_{110}
 +a_{010}a_{100}a_{011}a_{101}\bigr)\\
&+4\bigl(a_{000}a_{011}a_{101}a_{110}+a_{001}a_{010}a_{100}a_{111}\bigr).
\end{aligned}
$$
It is homogeneous of degree four in the coefficients and invariant under $SL_2(\mathbb C)^3$.

**The tangle.** For a pure three-qubit state $\rho$ with coefficient representative $a=(a_{ijk})$ define the **three-tangle**
$$
\tau_{ABC}=4\lvert\operatorname{Hdet}(a)\rvert .
$$
The factor $4$ normalizes $\tau$ so that the GHZ state has $\tau=1$; with this normalization $0\le\tau\le1$.

**The relation to the pairwise concurrences.** For a pure three-qubit state,
$$
\tau_{ABC}=C_{A|BC}^{\,2}-C_{AB}^{\,2}-C_{AC}^{\,2},
$$
where $C_{A|BC}$ is the concurrence between $A$ and the composite $BC$ (the one-tangle, equal to $2\sqrt{\det\rho_A}$), and $C_{AB},C_{AC}$ are the Wootters concurrences of the two-qubit reductions. The identity is the content of the Coffman–Kundu–Wootters analysis; its nonnegativity is proved in [Quantitative Monogamy on a Two-Level Marginal](quantitative-monogamy-on-a-two-level-marginal-the-bloch-ball-form-and-the-cut-bound.html). For the two states of the next section it can be checked directly.

## The GHZ and W States

**The two states.** Put
$$
v_{\mathrm{GHZ}}=\frac1{\sqrt2}\bigl(v_{000}+v_{111}\bigr),
\qquad
v_{W}=\frac1{\sqrt3}\bigl(v_{001}+v_{010}+v_{100}\bigr),
\qquad
\rho_{\mathrm{GHZ}}=v_{\mathrm{GHZ}}v_{\mathrm{GHZ}}^*,\quad
\rho_W=v_Wv_W^*.
$$

**GHZ.** For $\rho_{\mathrm{GHZ}}$ the only nonzero coefficients are $a_{000}=a_{111}=1/\sqrt2$. Therefore
$$
\operatorname{Hdet}=\frac14,\qquad \tau=4\cdot\frac14=1.
$$
The one-qubit marginal is $\rho_A=\tfrac12\mathrm I_2$, so $\det\rho_A=\tfrac14$ and $4\det\rho_A=1$. The pair marginal is the classical mixture
$$
\rho_{AB}=\tfrac12\bigl(v_{00}v_{00}^*+v_{11}v_{11}^*\bigr),
$$
with $v_{00}=v_0\otimes v_0$ and $v_{11}=v_1\otimes v_1$, whose spin-flip spectrum gives Wootters concurrence $C_{AB}=0$ (and similarly $C_{AC}=0$). Tracing out one qubit leaves no quantum coherence in the remaining pair.

**W.** For $\rho_W$ the nonzero coefficients are $a_{001}=a_{010}=a_{100}=1/\sqrt3$. Every monomial in $\operatorname{Hdet}$ contains either a square of a zero coefficient or a product with a zero coefficient, so
$$
\operatorname{Hdet}=0,\qquad \tau=0.
$$
The one-qubit marginal has eigenvalues $(2/3,1/3)$, so $\det\rho_A=2/9$ and $4\det\rho_A=8/9$. The pair marginal has the nonzero matrix entries
$$
\rho_{00,00}=\tfrac13,\qquad \rho_{01,01}=\rho_{10,10}=\rho_{01,10}=\rho_{10,01}=\tfrac13,
$$
with all other entries zero; the Wootters concurrence is
$$
C_{AB}=2\max\bigl(0,\lvert\rho_{01,10}\rvert-\sqrt{\rho_{00,00}\rho_{11,11}}\bigr)=2\cdot\tfrac13=\tfrac23,
$$
and similarly $C_{AC}=2/3$.

**The table.**

| state | $C_{AB}$ (each pair) | $4\det\rho_A$ | $\tau$ | $\operatorname{Hdet}$ |
|---|---:|---:|---:|---:|
| GHZ ($\rho_{\mathrm{GHZ}}$) | $0$ | $1$ | $1$ | $\tfrac14\ne0$ |
| W ($\rho_W$) | $\tfrac23$ | $\tfrac89$ | $0$ | $0$ |

**What a lost qubit leaves.** In GHZ, tracing out a qubit leaves a classical mixture with no coherence: all the entanglement is three-way. In W, each remaining pair keeps concurrence $2/3$: the entanglement is distributed over the pairs. The polynomial $\operatorname{Hdet}$ distinguishes the two: nonzero on GHZ, zero on W.

**The pairwise values versus the one-tangle.** For GHZ the one-tangle is $C_{A|BC}^2=4\det\rho_A=1$, and the relation $1=1-0-0$ holds. For W the one-tangle is $8/9$, and $8/9=8/9-4/9-4/9$ holds. Both examples are consistent with the identity $\tau=C_{A|BC}^2-C_{AB}^2-C_{AC}^2$.

## The Two Genuine Classes

Under stochastic local operations and classical communication (SLOCC, implemented by invertible local matrices in $SL_2(\mathbb C)^3$), pure three-qubit states fall into the following classes: product states; biseparable states (a product across one of the three bipartitions); and two genuinely entangled classes, the GHZ class and the W class.

**Theorem (three-qubit classification, statement).** For pure three-qubit states:
- $\operatorname{Hdet}\ne0$ is the GHZ class; its orbit is open in the state space.
- $\operatorname{Hdet}=0$ and the state is not biseparable is the W class; it is the boundary of the GHZ orbit.
- The classes are separated by the vanishing of $\operatorname{Hdet}$ and by the pairwise concurrences: on GHZ all pair reductions are classical mixtures with $C_{AB}=0$; on W the pair reductions have $C_{AB}=2/3$ in the representative above.

**What the classification is and is not.** The classification is by SLOCC, not by local unitary equivalence; under local unitaries there are continuous families of states with the same tangle, and the table gives only the two representative states. The hyperdeterminant vanishes on the boundary of the GHZ orbit, which includes W and the biseparable and product states; the nonvanishing of $\operatorname{Hdet}$ is the invariant that detects the GHZ class.

**The symmetric polynomial.** The hyperdeterminant is symmetric under permutations of the three factors (up to a sign determined by the permutation and the choice of orientation of each $\mathbb C^2$; its square and its modulus are invariant). Consequently $\tau$ is permutation invariant.

## The Biquaternion Instance

For $\mathbb B^{\otimes_{\mathbb C}3}\cong M_8(\mathbb C)$, a pure three-factor state is a rank-one Hermitian idempotent in $M_8(\mathbb C)$. The balanced two-term idempotent with equal amplitudes on $000$ and $111$ is the GHZ state of the table; the three-term one-excitation idempotent with equal amplitudes on $001,010,100$ is the W state. The computations of the table and of the one-tangle are given in [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html); the tangle and the hyperdeterminant are the same invariants computed in the matrix model $M_8(\mathbb C)$.

## Summary

| object | definition / value |
|---|---|
| quadratic invariant for $n=3$ | none; $\omega^{\otimes3}$ is alternating |
| hyperdeterminant | Cayley's degree-four invariant of a $2\times2\times2$ tensor |
| three-tangle | $\tau=4\lvert\operatorname{Hdet}\rvert$ |
| GHZ | $C_{AB}=0$, $4\det\rho_A=1$, $\tau=1$, $\operatorname{Hdet}=\tfrac14$ |
| W | $C_{AB}=\tfrac23$, $4\det\rho_A=\tfrac89$, $\tau=0$, $\operatorname{Hdet}=0$ |
| two genuine SLOCC classes | GHZ ($\operatorname{Hdet}\ne0$) and W ($\operatorname{Hdet}=0$, not biseparable) |

## Further Reading

- [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). Reduced states and the partial trace.
- [Multi-Factor Registers: The Three Obstructions and the Composition Counts](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html). The composition counts and the parity rule.
- [Quantitative Monogamy on a Two-Level Marginal: The Bloch-Ball Form and the Cut Bound](quantitative-monogamy-on-a-two-level-marginal-the-bloch-ball-form-and-the-cut-bound.html). The CKW inequality and the identity $\tau=C_{A|BC}^2-C_{AB}^2-C_{AC}^2$.
- [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The entropic inequalities.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The physics treatment and the numerical checks.
- Arthur Cayley, "On the theory of linear transformations", *Cambridge Mathematical Journal* 4 (1845), 193–209, for the hyperdeterminant; and A. Miyake, "Classification of multipartite entangled states by multidimensional determinants", *Physical Review A* 67 (2003), 012108, for the three-qubit classification.
