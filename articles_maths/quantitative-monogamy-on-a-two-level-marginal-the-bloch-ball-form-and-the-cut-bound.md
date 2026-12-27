# __Quantitative Monogamy on a Two-Level Marginal: The Bloch-Ball Form and the Cut Bound__

## Introduction

The qualitative monogamy of [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html) says that a pure pair factorizes from every extension. For three two-level factors it sharpens to the Coffman–Kundu–Wootters inequality for the squared concurrences,
$$
C_{A|BC}^{\,2}\ \ge\ C_{AB}^{\,2}+C_{AC}^{\,2},
$$
where $C_{A|BC}$ is the concurrence between $A$ and the composite $BC$ and $C_{AB},C_{AC}$ are the Wootters concurrences of the two-qubit reductions. Read on the one-qubit marginal $\rho_A=\tfrac12(\mathrm I+\vec s_A\cdot\vec\sigma)$ of a pure three-qubit state, the inequality becomes the Bloch-ball statement
$$
C_{AB}^{\,2}+C_{AC}^{\,2}+\lvert\vec s_A\rvert^{2}\le1 .
$$
This article states and proves the equivalence, computes the two extremes (GHZ and W), separates the monogamy deficit from the $\ln2$ deficit of strong subadditivity on GHZ, and records the cut bound with its cut-factorization hypothesis. The quantitative inequality is a two-level statement; the cut bound is the general entropy bound, conditional on cut-factorization.

## Concurrence and the One-Tangle

**Wootters concurrence.** For a two-qubit state $\rho_{AB}$ on $\mathbb C^2\otimes\mathbb C^2$, put
$$
\widetilde\rho=(\sigma_y\otimes\sigma_y)\overline{\rho}(\sigma_y\otimes\sigma_y),
$$
and let $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$ be the square roots of the eigenvalues of $\rho\widetilde\rho$. The **concurrence** is
$$
C(\rho)=\max\bigl(0,\lambda_1-\lambda_2-\lambda_3-\lambda_4\bigr)\in[0,1].
$$
It vanishes exactly on separable states and equals one on the maximally entangled pure states. For a pure two-qubit state $\rho_{AB}$ with one-qubit marginal $\rho_A$, it reduces to
$$
C(\rho_{AB})=2\sqrt{\det\rho_A}.
$$

**The one-tangle.** For a pure three-qubit state $\rho_{ABC}$, the **one-tangle** of $A$ with the rest is
$$
C_{A|BC}=2\sqrt{\det\rho_A},
$$
where $\rho_A$ is the one-qubit marginal. Since $\rho_A$ has eigenvalues $\tfrac12(1\pm r)$ with $r=\lvert\vec s_A\rvert$, one has
$$
\det\rho_A=\frac{1-r^{2}}{4},\qquad
C_{A|BC}^{\,2}=4\det\rho_A=1-\lvert\vec s_A\rvert^{2}.
$$

## The CKW Inequality and Its Bloch-Ball Form

**Theorem (Coffman–Kundu–Wootters).** For every pure state $\rho_{ABC}$ of three two-level factors,
$$
C_{A|BC}^{\,2}\ \ge\ C_{AB}^{\,2}+C_{AC}^{\,2}.
$$
The inequality is symmetric in the three factors and is saturated by the W class; the residual
$$
\tau_{ABC}=C_{A|BC}^{\,2}-C_{AB}^{\,2}-C_{AC}^{\,2}\ge0
$$
is the three-tangle, equal to $4\lvert\operatorname{Hdet}\rvert$ as in [Three-Factor Entanglement: The Hyperdeterminant, the Tangle and the Two Classes](three-factor-entanglement-the-hyperdeterminant-the-tangle-and-the-two-classes.html).

**Theorem (Bloch-ball form).** For every pure state of three two-level factors, with $\rho_A=\tfrac12(\mathrm I+\vec s_A\cdot\vec\sigma)$ the one-qubit marginal,
$$
C_{AB}^{\,2}+C_{AC}^{\,2}+\lvert\vec s_A\rvert^{2}\le1,
$$
and the deficit is the three-tangle:
$$
1-\lvert\vec s_A\rvert^{2}-C_{AB}^{\,2}-C_{AC}^{\,2}=\tau_{ABC}.
$$

*Proof.* The identity $C_{A|BC}^{\,2}=1-\lvert\vec s_A\rvert^{2}$ from the previous section substitutes into the CKW inequality $C_{A|BC}^{\,2}\ge C_{AB}^{\,2}+C_{AC}^{\,2}$ and gives the inequality; subtracting both sides from $1$ gives the stated deficit. $\square$

**The geometric reading.** The three numbers $C_{AB}$, $C_{AC}$ and $\lvert\vec s_A\rvert$ are attached to the one marginal $A$: its entanglement with $B$, its entanglement with $C$, and its own mixedness (the length of its Bloch vector). The inequality says that they fill at most the unit ball of that marginal. This is stronger than the bare fact $\lvert\vec s_A\rvert\le1$: it bounds the sum of the two pairwise concurrence squares by the mixedness budget $1-\lvert\vec s_A\rvert^{2}$.

**The equality case.** Equality holds exactly when $\tau_{ABC}=0$, that is, when $\operatorname{Hdet}=0$; this is the boundary of the GHZ class (the W class and the biseparable states). For the W representative below the three squares are $4/9+4/9+1/9=1$.

**The proof of CKW.** The CKW inequality is a theorem about two-level reductions; its standard proof uses the Wootters concurrence of the pair reductions and the pure-state marginal, and shows that the quantity $\tau_{ABC}=C_{A|BC}^2-C_{AB}^2-C_{AC}^2$ is nonnegative and equal to $4\lvert\operatorname{Hdet}\rvert$. The identity is verified on the GHZ and W representatives in [Three-Factor Entanglement](three-factor-entanglement-the-hyperdeterminant-the-tangle-and-the-two-classes.html); the inequality is not a consequence of subadditivity and is not implied by strong subadditivity.

**Dimension restriction.** The Bloch ball and the CKW inequality are statements about two-level factors. For higher-dimensional factors there is no single inequality of the form $C_{A|BC}^2\ge C_{AB}^2+C_{AC}^2$ with the same concurrence; a general monogamy statement requires a different measure and additional hypotheses. The entropy inequalities of the general register are in [Entropy Inequalities](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html); the quantitative CKW is the two-level theorem.

## The Two Extremes and the $\ln2$ Deficit

**The representatives.** Let
$$
\mathrm{GHZ}=\frac1{\sqrt2}(v_{000}+v_{111}),\qquad
W=\frac1{\sqrt3}(v_{001}+v_{010}+v_{100}).
$$

**GHZ.** The one-qubit marginal is $\rho_A=\tfrac12\mathrm I_2$, so $\vec s_A=0$ and the pair reductions are classical mixtures with $C_{AB}=C_{AC}=0$. The Bloch-ball left side is $0+0+0=0$, the deficit is $1$, and the three-tangle is $\tau=1$. This is the extreme where all the entanglement is three-way.

**W.** The one-qubit marginal has eigenvalues $(2/3,1/3)$, so $\lvert\vec s_A\rvert=\tfrac13$; the pair concurrences are $C_{AB}=C_{AC}=\tfrac23$. The Bloch-ball left side is
$$
\frac49+\frac49+\frac19=1,
$$
with deficit zero and $\tau=0$. This is the equality case of the Bloch-ball form.

**The $\ln2$ deficit of strong subadditivity.** For GHZ, $S(\rho_{ABC})=0$, $S(\rho_A)=S(\rho_B)=S(\rho_C)=\ln2$, and $S(\rho_{AB})=S(\rho_{BC})=\ln2$. Hence the conditional mutual information is
$$
I(A:C\mid B)=S(AB)+S(BC)-S(ABC)-S(B)=\ln2 .
$$
This is the strong-subadditivity deficit of [Entropy Inequalities](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html): the inequality is strict by exactly one bit on GHZ. On W the same quantity is
$$
I(A:C\mid B)=h_{\mathrm{nat}}\bigl(\tfrac23\bigr)\approx0.636514\ \text{nats}<\ln2,
$$
strictly positive but smaller.

**Do not identify the deficits.** The monogamy deficit on GHZ is $1$ (dimensionless, in squared concurrence units); the strong-subadditivity deficit is $\ln2$ nats (in entropy units). They are different functions of the state, attached to different objects: the first is the residual three-tangle of the concurrence inequality; the second is the conditional mutual information of the entropy inequality. The equality cases also differ: W saturates the monogamy inequality and has $\tau=0$, while W has $I(A:C\mid B)=h_{\mathrm{nat}}(2/3)>0$; GHZ has $\tau=1$ and $I(A:C\mid B)=\ln2$. Neither deficit determines the other.

## The Cut Bound and Its Hypothesis

**Set-up.** Let a register consist of $n$ sites $A_1\otimes\cdots\otimes A_n$ with each $A_i=M_{d_i}(\mathbb C)$, and let $X$ be a subset of the sites. Write $\partial X$ for the set of bonds crossing the cut between $X$ and its complement.

**Definition (cut-factorized state).** A state of the register is **cut-factorized** across the cut if each bond crossing the cut carries a single maximally entangled pure state of the two site algebras and no other correlation is present; equivalently, after pairing the crossing sites, the state is a tensor product, one factor per crossing bond, of a maximally entangled pure state and an arbitrary state of the unmatched sites.

**Theorem (cut bound).** For a cut-factorized state across the cut,
$$
S(\rho_X)\le\sum_{\text{bonds }(i,j)\in\partial X}\min\{\log d_i,\log d_j\},
$$
and when all $d_i=d$ this is
$$
S(\rho_X)\le\lvert\partial X\rvert\log d .
$$
For $d=2$ the bound is $S(\rho_X)\le\lvert\partial X\rvert\ln2$. Equality holds when every crossing bond carries a maximally entangled pair of full rank on the smaller endpoint.

*Proof.* A maximally entangled pure state on a bond with endpoints $i\in X$ and $j\notin X$ has reduced state on the $i$-th endpoint equal to the maximally mixed state on a subspace of dimension $\min(d_i,d_j)$, of entropy $\min\{\log d_i,\log d_j\}$; it contributes that entropy to the reduced state of $X$ and the complementary entropy to the other side. The state is a tensor product over the bonds and the unmatched sites; entropy is additive on tensor products; at most the crossing pairs contribute, and each contributes at most the minimum. $\square$

**The hypothesis is essential.** For an unrestricted state of the register the dimension bound is
$$
S(\rho_X)\le\log\dim X=\sum_{i\in X}\log d_i,
$$
which grows with the volume of $X$, not with its boundary. For a pure global state the Schmidt bound is
$$
S(\rho_X)\le\min\bigl\{\log\dim X,\log\dim X^{c}\bigr\}.
$$
The maximally mixed state on $X$ saturates the volume bound; a maximally entangled pure state across the cut saturates the Schmidt bound. The linear-in-boundary bound is a consequence of cut-factorization and not of the algebra alone. In particular, GHZ and W are not cut-factorized across any nontrivial cut of the three sites, so the cut bound is not applicable to them; the fact that their one-qubit entropies are $\ln2$ and $h(1/3)$ respectively is a dimension/Schmidt statement, not the cut bound. The finite-dimensional "area law" is therefore a conditional locality statement; no geometry, cutoff or Hamiltonian is present in the definition.

**Comparison with monogamy.** CKW is an inequality about the two-level pair reductions of a pure three-factor state; the cut bound is an entropy inequality about a cut-factorized state on a chain of arbitrary two-level factors. The hypotheses are different and neither inequality implies the other. Both are boundary statements of a sort—CKW bounds the pairwise share of one marginal, the cut bound bounds the entropy of a region by its boundary—but the objects bounded (squared concurrence versus von Neumann entropy) and the hypotheses (pure three-factor state versus cut-factorized state) are distinct.

## The Biquaternion Instance

For $\mathbb B^{\otimes_{\mathbb C}3}\cong M_8(\mathbb C)$, the two representatives are the balanced two-term idempotent (GHZ) and the three-term one-excitation idempotent (W) of [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The CKW inequality, the saturation on W, the strict gap on GHZ and the strong-subadditivity value $\ln2$ on GHZ are computed there; this article supplies the general two-level statement and the Bloch-ball form. The biquaternion cut bound has the two-level form $S(\rho_A)\le\lvert\partial A\rvert\ln2$ with the same cut-factorization hypothesis and the same warning that it is not universal.

## Summary

| statement | formula |
|---|---|
| Wootters concurrence | $C(\rho)=\max(0,\lambda_1-\lambda_2-\lambda_3-\lambda_4)$ |
| pure-pair concurrence | $C=2\sqrt{\det\rho_A}$ |
| one-tangle | $C_{A|BC}=2\sqrt{\det\rho_A}=\sqrt{1-\lvert\vec s_A\rvert^2}$ |
| CKW | $C_{A|BC}^2\ge C_{AB}^2+C_{AC}^2$ |
| Bloch-ball form | $C_{AB}^2+C_{AC}^2+\lvert\vec s_A\rvert^2\le1$ |
| deficit | $\tau=C_{A|BC}^2-C_{AB}^2-C_{AC}^2=1-\lvert\vec s_A\rvert^2-C_{AB}^2-C_{AC}^2$ |
| GHZ | $C_{AB}=C_{AC}=0$, $\lvert\vec s_A\rvert=0$, $\tau=1$, $I(A:C\mid B)=\ln2$ |
| W | $C_{AB}=C_{AC}=\tfrac23$, $\lvert\vec s_A\rvert=\tfrac13$, $\tau=0$, $I(A:C\mid B)=h(2/3)$ |
| cut bound | $S(\rho_X)\le\sum_{\partial X}\min(\log d_i,\log d_j)$; two-level $S\le\lvert\partial X\rvert\ln2$ (cut-factorized) |

## Further Reading

- [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The qualitative monogamy, strong subadditivity and the cut bound.
- [Three-Factor Entanglement: The Hyperdeterminant, the Tangle and the Two Classes](three-factor-entanglement-the-hyperdeterminant-the-tangle-and-the-two-classes.html). The hyperdeterminant, the GHZ/W table and the two classes.
- [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). The partial trace and reduced states.
- [Multi-Factor Registers: The Three Obstructions and the Composition Counts](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html). The composition counts and the two-level obstruction.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The worked biquaternion three-factor examples.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The physical reading and the numerical checks.
- Valerie Coffman, Joydip Kundu and William K. Wootters, "Distributed entanglement", *Physical Review A* 61 (2000), 052306.
