# __Reduced Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound__

## Introduction

On the register $A^{\otimes n}\cong\mathbb C^{2^{n}}$ the states are probability distributions on the Boolean cube and the entropy is the Shannon entropy (*Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*). This article develops the entropy inequalities: subadditivity, strong subadditivity, the cut bound, the failure of monogamy, the Rényi moments, the trivial area law and the additivity $S(\rho^{\otimes n})=nS(\rho)$.

**The results.**
1. **Subadditivity.** $H(p^{AB})\le H(p^A)+H(p^B)$; the mutual information $I(A:B)=H(p^A)+H(p^B)-H(p^{AB})\ge0$; equality iff $p^{AB}=p^A\otimes p^B$ (a product distribution).
2. **Strong subadditivity.** $H(p^{ABC})+H(p^B)\le H(p^{AB})+H(p^{BC})$; equivalently $I(A:C\mid B)\ge0$; the proof by the chain rule and conditioning.
3. **The cut bound.** $I(S:S^{c})\le\min(|S|,|S^{c}|)$ bits (*Reduced Biquaternion Multi-Factor Registers: the Chain, the Central Involution and the Cut Bound*).
4. **The data processing.** For every stochastic map $T$ on the cube: $I(TA:TB)\le I(A:B)$; the mutual information is monotone under local channels.
5. **The failure of monogamy.** For three factors, $I(A:BC)\ge I(A:B)+I(A:C)$ is **false** in general: the fully correlated distribution $\tfrac12(\delta_{000}+\delta_{111})$? — no: monogamy would be the inequality $I(A:BC)\ge I(A:B)+I(A:C)$; counterexample: a distribution with $A$ perfectly correlated with $B$ and with $C$: $p=\tfrac12(\delta_{000}+\delta_{111})$ gives $I(A:B)=1$, $I(A:C)=1$, $I(A:BC)=1$: $1\ge2$ fails; the "monogamy" holds only for the classical *shared* correlations in the form $I(A:BC)\ge\max(I(A:B),I(A:C))$, which is true (the data processing: $I(A:BC)\ge I(A:B)$).
6. **The Rényi moments.** $H_\alpha(p)=\tfrac{1}{1-\alpha}\log_2\sum_\sigma p_\sigma^{\alpha}$; $H_1=H$ (Shannon); $H_0=\log_2|\operatorname{supp}p|$; $H_\infty=-\log_2\max p_\sigma$; the monotonicity in $\alpha$ and the inequalities between the moments (the Rényi sandwiching).
7. **The trivial area law.** For the register with a cut $S|S^{c}$: the entropy of the marginal $H(p^S)\le|S|$ bits: the "area" is the number of cut factors, not the number of edges; hence the area law holds with the trivial bound $|S|$ and there is no volume-to-area transition.
8. **The additivity.** $S(\rho\otimes\sigma)=S(\rho)+S(\sigma)$; inductively $S(\rho^{\otimes m})=mS(\rho)$; the entropy is additive and not only subadditive: equality in the subadditivity for the tensor powers.
9. **The concavity.** $S$ is concave on the state simplex: $S(t\rho_1+(1-t)\rho_2)\ge tS(\rho_1)+(1-t)S(\rho_2)$; the relative entropy is the corresponding divergence.

**The warning.** Monogamy in the form $I(A:BC)\ge I(A:B)+I(A:C)$ **fails** in the reduced register; what holds is the monotonicity $I(A:BC)\ge I(A:B)$ and $I(A:BC)\ge I(A:C)$. The monogamy of entanglement is a quantum phenomenon and has no classical analogue.

**The boundaries.** The registers: *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*; the chain and the cut bound: *Reduced Biquaternion Multi-Factor Registers: the Chain, the Central Involution and the Cut Bound*; the general theory: *Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound*

**Notation.** $p$ a distribution on $\{0,1\}^{n}$; $p^{AB}$ a marginal; $I(A:B)$; $H_\alpha$ the Rényi entropy; $S$ the entropy.

## Subadditivity and Strong Subadditivity

**Theorem (subadditivity).** $H(p^{AB})\le H(p^A)+H(p^B)$, with equality iff $p^{AB}=p^A\otimes p^B$.

*Proof.* $H(p^{AB})-H(p^A)-H(p^B)=-I(A:B)\le0$ since $I(A:B)=D(p^{AB}\|p^A\otimes p^B)\ge0$ (Gibbs); equality iff $p^{AB}=p^A\otimes p^B$.

**Theorem (strong subadditivity).** $H(p^{ABC})+H(p^B)\le H(p^{AB})+H(p^{BC})$, equivalently $I(A:C\mid B)=H(p^{AC}\mid B)-H(p^A\mid B)-H(p^C\mid B)\ge0$? — $I(A:C\mid B)=H(p^{AB})+H(p^{BC})-H(p^{ABC})-H(p^B)\ge0$.

*Proof.* $H(p^{ABC})-H(p^{BC})=H(p^A\mid BC)$ and $H(p^{AB})-H(p^B)=H(p^A\mid B)$; the conditional information $H(p^A\mid B)-H(p^A\mid BC)=I(A:C\mid B)\ge0$ from the convexity of $t\log t$ (conditioning on a larger variable decreases the conditional entropy).

**Corollary (the cut bound).** $I(S:S^{c})\le\min(|S|,|S^{c}|)$ bits.

*Proof.* $I(S:S^{c})\le H(p^S)\le|S|$ and symmetrically $\le|S^{c}|$.

## The Data Processing

**Theorem (the data processing for the mutual information).** For stochastic maps $T_A$ on the $A$-cube and $T_B$ on the $B$-cube: $I(T_AA:T_BB)\le I(A:B)$.

*Proof.* The relative entropy contracts under the stochastic map $T_A\otimes T_B$: $I(A:B)=D(p^{AB}\|p^A\otimes p^B)$ and $(T_A\otimes T_B)(p^A\otimes p^B)=T_Ap^A\otimes T_Bp^B$.

**Corollary (the monotonicity).** $I(A:BC)\ge I(A:B)$ and $I(A:BC)\ge I(A:C)$.

*Proof.* $B$ marginalises from $BC$: the data processing with the partial trace (a stochastic map).

## The Failure of Monogamy

**Definition (monogamy).** A quantity $I$ is **monogamous** if $I(A:BC)\ge I(A:B)+I(A:C)$ for all states of three factors and all partitions.

**Theorem (monogamy fails).** The inequality $I(A:BC)\ge I(A:B)+I(A:C)$ is false in the reduced register: for the distribution $p=\tfrac12(\delta_{000}+\delta_{111})$ one has $I(A:B)=I(A:C)=I(A:BC)=1$ bit, so $1\ge2$ fails.

*Proof.* Every $2$-factor marginal is $\tfrac12(\delta_{00}+\delta_{11})$, of entropy $1$, with uniform marginals; $H(p)=1$; $I(A:B)=1+1-1=1$; the same for $A:C$ and $A:BC$.

**Theorem (what holds).** The modular (monotone) inequalities $I(A:BC)\ge I(A:B)$, $I(A:BC)\ge I(A:C)$ and the subadditivity of the residual correlations hold; the **shared** correlation satisfies $I(A:B)+I(A:C)-I(A:BC)\le\min(|B|,|C|)$? — the triple interaction $I(A:B:C)=I(A:B)+I(A:C)-I(A:BC)\ge0$? — the triple information is $I(A:B:C)=I(A:B)+I(B:C)+I(A:C)-I(A:BC)-H(A)-H(B)-H(C)+H(ABC)$, which can be negative; in the example it is $1$.

*Proof.* The monotonicity from the data processing; the triple information computed from the definitions in the example.

## The Rényi Moments

**Definition (Rényi).** $H_\alpha(p)=\tfrac{1}{1-\alpha}\log_2\sum_\sigma p_\sigma^{\alpha}$ for $\alpha\ge0$, $\alpha\ne1$; $H_1=H$ (limit); $H_0=\log_2|\operatorname{supp}p|$; $H_\infty=-\log_2\max p_\sigma$.

**Theorem (the monotonicity in $\alpha$).** $H_\alpha\ge H_\beta$ for $\alpha\le\beta$; $H_\alpha$ is concave in $p$ for $\alpha\ge1$? — the concavity holds for $\alpha\in[0,1]$; $H_0\ge H\ge H_\infty$; $H_\alpha(\rho\otimes\sigma)$? — the additivity holds for all $\alpha$: $H_\alpha(p\otimes q)=H_\alpha(p)+H_\alpha(q)$.

*Proof.* The monotonicity in $\alpha$ from $\sum p^\alpha\ge(\sum p^\beta)^{\alpha/\beta}$ (Hölder); additivity from the multiplicativity of the power sums on product distributions.

**Corollary (the moments and the support).** $H_0\le|S|$ for a state on $S$ factors; $H_\infty\ge0$; the sandwiching $H_\infty\le H\le H_0$ gives the min-entropy and max-entropy bounds used in the classical smooth-entropy calculus.

*Proof.* The support of a distribution on the $|S|$-cube is at most $2^{|S|}$ atoms.

## The Area Law and the Additivity

**Theorem (the trivial area law).** For a state of the register and a cut $S|S^{c}$: $H(p^S)\le|S|$ bits; the bound depends only on the number of factors in $S$, i.e. on the "area" of the cut (the number of cut factors); there is no volume term and no transition.

*Proof.* $H(p^S)\le\log_2 2^{|S|}=|S|$.

**Theorem (the additivity).** $S(\rho\otimes\sigma)=S(\rho)+S(\sigma)$ for all states; hence $S(\rho^{\otimes m})=mS(\rho)$; the entropy of the register is additive and the subadditivity is an equality on the tensor powers? — on $\rho^{\otimes m}$ the two factor marginals $\rho^{\otimes k}$ and $\rho^{\otimes(m-k)}$ satisfy $S(\rho^{\otimes m})=S(\rho^{\otimes k})+S(\rho^{\otimes(m-k)})$, i.e. $I=0$: the tensor power has no correlations.

*Proof.* The product distribution's entropy is the sum; the marginal of $\rho^{\otimes m}$ on any factor subset is the tensor power of the marginal.

**Theorem (the concavity).** $S$ is concave on the simplex: $S(t\rho_1+(1-t)\rho_2)\ge tS(\rho_1)+(1-t)S(\rho_2)$.

*Proof.* The concavity of $x\mapsto-x\log_2x$.

## Summary

| inequality | reduced |
|---|---|
| subadditivity | $H(AB)\le H(A)+H(B)$; equality iff product |
| strong subadditivity | $H(ABC)+H(B)\le H(AB)+H(BC)$ |
| cut bound | $I(S:S^{c})\le\min(|S|,|S^{c}|)$ |
| data processing | $I(TA:TB)\le I(A:B)$ |
| monogamy | **fails**: $\tfrac12(\delta_{000}+\delta_{111})$ |
| Rényi | $H_\alpha$ monotone in $\alpha$; additive |
| area law | $H(p^S)\le|S|$ |
| additivity | $S(\rho\otimes\sigma)=S(\rho)+S(\sigma)$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $I(A:B)$ | mutual information | this article |
| $H_\alpha$ | Rényi entropy | this article |
| $p^{AB}$ | marginal distribution | *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement* |

## Further Reading

- [Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement](reduced-biquaternion-registers-tensor-products-partial-trace-and-the-absence-of-entanglement.html), for the registers.
- [Reduced Biquaternion Multi-Factor Registers: the Chain, the Central Involution and the Cut Bound](reduced-biquaternion-multi-factor-registers-the-chain-the-central-involution-and-the-cut-bound.html), for the cut bound.
- [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html), for the general theory.
