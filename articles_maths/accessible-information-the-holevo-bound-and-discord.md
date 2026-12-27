# __Accessible Information: The Holevo Bound and Discord__

## Introduction

Throughout, $A$ is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with the canonical positive trace $\tau$, and states and POVMs are those of $A$. An **ensemble** is a finite family $\{p_x,\rho_x\}$ of states with weights. The **Holevo quantity** $\chi$ is the entropy of the average state minus the average of the entropies; the **accessible information** is the largest mutual information between the label $x$ and the outcome of a POVM. This article proves the Holevo bound, defines discord and records its basic properties. The entropy is [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html), the measurements are [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html), and the biquaternion instance is [Biquaternion Accessible Information: The Holevo Bound and Discord](biquaternion-accessible-information-the-holevo-bound-and-discord.html).

## Ensembles and the Holevo Quantity

**Definition.** A finite **ensemble** is a family $\{p_x,\rho_x\}_{x=1}^{m}$ with $p_x\ge0$, $\sum_xp_x=1$ and each $\rho_x$ a state of $A$. Its **average state** is
$$
\rho_{\mathrm{avg}}=\sum_xp_x\rho_x.
$$
The **Holevo quantity** is
$$
\chi\bigl(\{p_x,\rho_x\}\bigr)=S(\rho_{\mathrm{avg}})-\sum_xp_xS(\rho_x).
$$

**Proposition (nonnegativity).** $\chi\ge0$.

*Proof.* This is the concavity of $S$: $S(\sum_xp_x\rho_x)\ge\sum_xp_xS(\rho_x)$. Equivalently, $\chi=\sum_xp_xD(\rho_x\|\rho_{\mathrm{avg}})\ge0$ by direct expansion and nonnegativity of $D$.

**Proposition (extremal cases).** If every $\rho_x$ is pure, then $\chi=S(\rho_{\mathrm{avg}})$; if, in addition, the states are mutually orthogonal minimal projections, then $\chi=H(p)=-\sum_xp_x\ln p_x$.

*Proof.* $S(\rho_x)=0$ for a pure state gives the first assertion; for orthogonal projections the spectral resolution of $\rho_{\mathrm{avg}}$ has eigenvalues $p_x$, so $S(\rho_{\mathrm{avg}})=H(p)$.

**Upper bound.** Since $S(\rho_{\mathrm{avg}})\le\log\dim A$ (where $\dim A=\tau(1_A)$) and $S(\rho_x)\ge0$,
$$
0\le\chi\le\log\dim A.
$$

## Accessible Information and the Holevo Bound

**Definition.** For a POVM $\{E_y\}_{y=1}^{k}$ put $p_{y\mid x}=\tau(\rho_xE_y)$ and $p_y=\sum_xp_xp_{y\mid x}$. The **mutual information** of the label and the outcome is
$$
I(X:Y)=\sum_{x,y}p_xp_{y\mid x}\ln\frac{p_{y\mid x}}{p_y}.
$$
The **accessible information** is the supremum of $I(X:Y)$ over all POVMs on $A$:
$$
I_{\mathrm{acc}}\bigl(\{p_x,\rho_x\}\bigr)=\sup_{\{E_y\}}I(X:Y).
$$

**Theorem (Holevo bound).** For every ensemble and every POVM,
$$
I(X:Y)\le\chi\bigl(\{p_x,\rho_x\}\bigr).
$$
Hence $I_{\mathrm{acc}}\le\chi$.

*Proof.* For each $x$,
$$
D(p_{\cdot\mid x}\|p_\cdot)=\sum_yp_{y\mid x}\ln\frac{p_{y\mid x}}{p_y},
$$
so $I(X:Y)=\sum_xp_xD(p_{\cdot\mid x}\|p_\cdot)$. Let $v_y$ be the standard basis vectors of $\mathbb C^{k}$ and let $\mathcal M$ be the measurement channel $A\to\mathbb C^{k}$,
$$
\mathcal M(\rho)=\sum_y\tau(\rho E_y)\,v_yv_y^{*}.
$$
Then $\mathcal M(\rho_x)$ and $\mathcal M(\rho_{\mathrm{avg}})$ are diagonal matrices with eigenvalues $p_{y\mid x}$ and $p_y$, so $D(p_{\cdot\mid x}\|p_\cdot)=D(\mathcal M\rho_x\|\mathcal M\rho_{\mathrm{avg}})\le D(\rho_x\|\rho_{\mathrm{avg}})$ by the data-processing inequality. Summing over $x$ with weights $p_x$ gives
$$
I(X:Y)\le\sum_xp_xD(\rho_x\|\rho_{\mathrm{avg}})=\chi.
$$


**Remark (tightness).** For mutually orthogonal pure states the bound is attained by the projection measurement; in general it need not be attained by any single POVM, and $I_{\mathrm{acc}}$ can be strictly smaller than $\chi$.

## Discord

Let $\rho_{AB}$ be a state of $A\otimes B$. The **mutual information** of the state is
$$
I(A:B)=S(\rho_A)+S(\rho_B)-S(\rho_{AB}).
$$
For a POVM $\{F_y\}$ on $B$, let $p_y=\tau_B(\rho_BF_y)$ and let
$$
\rho_{A\mid y}=\frac{\tau_B\bigl(\rho_{AB}(1_A\otimes F_y)\bigr)}{p_y}
$$
on the support of $F_y$. The **classical correlation** relative to the measurement is
$$
J(A\mid B)=S(\rho_A)-\sum_yp_yS(\rho_{A\mid y}),
$$
and the **discord** is
$$
D(A\mid B)=I(A:B)-\sup_{\{F_y\}}J(A\mid B).
$$

**Proposition.** $0\le D(A\mid B)\le I(A:B)$.

*Proof.* The upper bound is clear since $J\ge0$; the lower bound is the inequality $J\le I$, proved by the same data-processing argument as the Holevo bound applied to the measurement on $B$.

**Theorem (zero discord).** $D(A\mid B)=0$ if and only if $\rho_{AB}$ is **classical on $B$**: there is a complete family of orthogonal projections $\{P_j\}$ of $B$ and states $\rho_A^j$ of $A$ with
$$
\rho_{AB}=\sum_j\rho_A^j\otimes P_j.
$$

*Proof.* If $\rho_{AB}$ has the displayed form, the projection measurement $\{P_j\}$ leaves the conditionings $\rho_A^j$ unchanged and $I(A:B)=J(A\mid B)$. Conversely, equality in the data-processing inequality for the measurement forces the measured state to commute with the POVM, which for a maximal information POVM gives the orthogonal decomposition.

## Summary

For an ensemble $\{p_x,\rho_x\}$ the Holevo quantity $\chi=S(\rho_{\mathrm{avg}})-\sum_xp_xS(\rho_x)$ is nonnegative and satisfies $0\le\chi\le\log\dim A$. Every POVM satisfies $I(X:Y)\le\chi$, so the accessible information is at most $\chi$. Discord is the difference between the mutual information of a bipartite state and the largest classical correlation obtainable by measuring one factor; it vanishes exactly on states that are classical on that factor.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\{p_x,\rho_x\}$ | ensemble |
| $\rho_{\mathrm{avg}}$ | average state |
| $\chi$ | Holevo quantity |
| $I_{\mathrm{acc}}$ | accessible information |
| $I(A:B)$ | mutual information of a bipartite state |
| $D(A\mid B)$ | discord |

## Further Reading

- [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html). The entropy and the data-processing inequality.
- [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html). The POVMs.
- [Biquaternion Accessible Information: The Holevo Bound and Discord](biquaternion-accessible-information-the-holevo-bound-and-discord.html). The instance.
