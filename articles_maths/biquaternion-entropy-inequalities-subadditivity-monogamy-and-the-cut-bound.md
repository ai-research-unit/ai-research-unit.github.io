# __Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound__

## Introduction

This article collects the inequalities that govern the entropy of biquaternion registers. The first three are the standard entropy inequalities, here proved from the relative-entropy monotonicity of *Informational Theory on Biquaternions* together with the partial-trace map of *Biquaternion Registers*. The fourth is the monogamy of two-factor concurrence, read on the three-factor register $\mathbb B^{\otimes_{\mathbb C}3}$. The fifth is the cut bound, stated with its precise hypothesis so that it is not confused with a dimension count or with a universal area law.

All normalization conventions are those of *Biquaternion Registers*: on $\mathbb B^{\otimes n}$ the element-level scalar convention is $2^n\,\mathrm{Sc}$, which matches the trace of the named $M_{2^n}(\mathbb C)$ matrix image. Entropies are in nats unless a bit value is displayed. The Hermitian slice $\mathbb B_\Psi$ is also named the **informational sector**; the definition is in *Informational Theory on Biquaternions: States, Entropy and Relative Entropy*.

## Subadditivity

**Theorem (subadditivity).** For a state $\tilde\rho_{AB}$ on $\mathbb B\otimes\mathbb B$,
$$
S(AB)\le S(A)+S(B).
$$

*Proof.* The two reduced states are $\tilde\rho_A=\operatorname{tr}_B\tilde\rho_{AB}$ and $\tilde\rho_B=\operatorname{tr}_A\tilde\rho_{AB}$. The product state $\tilde\rho_A\otimes\tilde\rho_B$ defines a relative entropy. Using
$$
S(\tilde\rho_{AB}\|\tilde\rho_A\otimes\tilde\rho_B)
 =4\,\mathrm{Sc}\bigl(\tilde\rho_{AB}(\log\tilde\rho_{AB}-\log\tilde\rho_A-\log\tilde\rho_B)\bigr),
$$
and the identity $4\,\mathrm{Sc}(\tilde\rho_{AB}\log\tilde\rho_A)=2\,\mathrm{Sc}(\tilde\rho_A\log\tilde\rho_A)$ (similarly for $B$), the right side is
$$
-S(AB)+S(A)+S(B).
$$
The left side is nonnegative by the nonnegativity of relative entropy. Therefore $S(A)+S(B)-S(AB)\ge0$.

**Definition.** The **mutual information** is
$$
I(A:B)=S(A)+S(B)-S(AB)=S(\tilde\rho_{AB}\|\tilde\rho_A\otimes\tilde\rho_B)\ge0.
$$
Equality $I(A:B)=0$ holds exactly for product states $\tilde\rho_{AB}=\tilde\rho_A\otimes\tilde\rho_B$.

**Theorem (Araki–Lieb).** For any bipartite state,
$$
|S(A)-S(B)|\le S(AB).
$$

*Proof sketch.* Purify $\tilde\rho_{AB}$ to a pure three-partite state $\tilde\rho_{ABC}$ with $S(ABC)=0$. For a pure state the entropy of a subset equals the entropy of its complement, so $S(AC)=S(B)$ and $S(C)=S(AB)$. Subadditivity applied to the pair $A,C$ gives
$$
S(AC)\le S(A)+S(C)\ \Longrightarrow\ S(B)\le S(A)+S(AB).
$$
Subadditivity applied to $B,C$ gives
$$
S(BC)\le S(B)+S(C)\ \Longrightarrow\ S(A)\le S(B)+S(AB).
$$
These two inequalities are equivalent to $|S(A)-S(B)|\le S(AB)$.

**Conditional entropy can be negative.** The conditional entropy $S(A|B)=S(AB)-S(B)$ is not nonnegative in general. For a Bell idempotent, $S(AB)=0$ and $S(B)=\ln2$, so
$$
S(A|B)=-\ln2\ \text{nats}=-1\ \text{bit}.
$$
The negativity is the entropic signature of entanglement. Its absolute value is bounded by the entropy of the complementary system, as the Araki–Lieb inequality records.

## Strong Subadditivity

For a tripartite state $\tilde\rho_{ABC}$ on $\mathbb B^{\otimes_{\mathbb C}3}\cong M_8(\mathbb C)$, with reductions $\tilde\rho_{AB},\tilde\rho_{BC},\tilde\rho_B$, define the **conditional mutual information**
$$
I(A:C|B)=S(AB)+S(BC)-S(ABC)-S(B).
$$

**Theorem (strong subadditivity).** For every tripartite state,
$$
S(ABC)+S(B)\le S(AB)+S(BC),
$$
equivalently $I(A:C|B)\ge0$.

*Proof sketch.* Let $\sigma_{ABC}=\tilde\rho_{AB}\otimes\tilde\rho_C$, where $\tilde\rho_{AB}$ and $\tilde\rho_C$ are the marginals of $\tilde\rho_{ABC}$. Tracing out $C$ from $\sigma_{ABC}$ gives $\sigma_{AB}=\tilde\rho_{AB}\otimes\tilde\rho_C$ (with the last factor traced to $1$), while tracing out $A$ gives $\sigma_{BC}=\tilde\rho_B\otimes\tilde\rho_C$. By the monotonicity of relative entropy under the partial trace over $A$,
$$
S(\tilde\rho_{ABC}\|\sigma_{ABC})
 \ge S(\tilde\rho_{BC}\|\tilde\rho_B\otimes\tilde\rho_C).
$$
Now compute both sides. For the left side,
$$
S(\tilde\rho_{ABC}\|\tilde\rho_{AB}\otimes\tilde\rho_C)
 =-S(ABC)+S(AB)+S(C),
$$
because $8\,\mathrm{Sc}(\tilde\rho_{ABC}\log\tilde\rho_{AB})=4\,\mathrm{Sc}(\tilde\rho_{AB}\log\tilde\rho_{AB})=-S(AB)$ and similarly for $C$. For the right side,
$$
S(\tilde\rho_{BC}\|\tilde\rho_B\otimes\tilde\rho_C)
 =-S(BC)+S(B)+S(C).
$$
Subtracting the two inequalities and cancelling $S(C)$ gives
$$
-S(ABC)+S(AB)\ge -S(BC)+S(B),
$$
which rearranges to $S(ABC)+S(B)\le S(AB)+S(BC)$. The monotonicity of relative entropy used here is the finite-dimensional Lieb–Ruskai theorem, proved in the general operator-algebra chapter; in the biquaternion register it is the same theorem at $M_{2^n}(\mathbb C)$.

**Equivalent forms.**
1. $I(A:C|B)\ge0$ for all tripartite states.
2. The map $(X,Y)\mapsto S(X\|Y)$ is jointly convex on pairs of states, which is the original Lieb–Ruskai statement.
3. The conditional entropy is strongly subadditive: $S(A|BC)\le S(A|B)$.

**Consequence (data processing).** Stinespring dilation of the partial trace gives a CPTP map, which is the form in which strong subadditivity was used in *Biquaternion Channels*.

## Worked Three-Factor Examples

### Balanced Two-Term Idempotent

Let $\tilde Q_{\mathrm{bal},3}$ be the pure rank-one Hermitian idempotent whose computational coefficient representative has equal amplitudes on $000$ and $111$. Then $S(ABC)=0$, and each single-factor reduction is $e_t/2$ with $S=\ln2$. Each two-factor reduction has eigenvalues $(1/2,1/2,0,0)$, so $S(AB)=S(BC)=\ln2$. Hence
$$
I(A:C|B)=\ln2+\ln2-0-\ln2=\ln2\ \text{nats}.
$$
Strong subadditivity is strict by exactly one bit, and the deficit is saturated by the balanced two-term correlation.

### Three-Term One-Excitation Idempotent

Let $\tilde Q_{\mathrm{exc},3}$ be the pure rank-one Hermitian idempotent whose computational coefficient representative has equal amplitudes on $001$, $010$ and $100$. The single-factor and two-factor reductions have the same entropic spectrum: $\tilde\rho_A$ has eigenvalues $(2/3,1/3)$, so
$$
S(A)=S(AB)=S(BC)=h_{\mathrm{nat}}(2/3)\approx0.636514\ \text{nats},
$$
and $S(ABC)=0$, $S(B)=h_{\mathrm{nat}}(2/3)$. Therefore
$$
I(A:C|B)=h_{\mathrm{nat}}(2/3)\approx0.636514\ \text{nats},
$$
which is strictly positive but smaller than the balanced two-term value $\ln2\approx0.693147$. The inequality is strict for both states. For a pure three-factor state the maximum of $I(A:C|B)$ is $2\ln2$, attained when $A$ and $C$ form a Bell pair and $B$ is pure; the balanced two-term idempotent is not the maximizer.

## Monogamy of Concurrence

For three factors $A,B,C$ and a pure state $\tilde\rho_{ABC}$, let $C_{A|BC}$ be the concurrence between $A$ and the composite $BC$, and let $C_{AB}$ and $C_{AC}$ be the two-factor concurrences of the corresponding mixed reductions. The **Coffman–Kundu–Wootters inequality** is
$$
C_{A|BC}^{\,2}\ \ge\ C_{AB}^{\,2}+C_{AC}^{\,2}.
$$
For a pure state, $C_{A|BC}=2\sqrt{\det\tilde\rho_A}$ with $\tilde\rho_A$ the single-factor reduction; it is the one-tangle.

**Why it is called monogamy.** The square of the entanglement available between $A$ and the rest of the world bounds the sum of the pairwise squared concurrences that $A$ shares with individual partners. Entanglement cannot be shared freely among several partners.

**Example (balanced two-term).** Pairwise concurrences vanish: $C_{AB}=C_{AC}=0$. The one-tangle is $C_{A|BC}=1$ because $\tilde\rho_A=e_t/2$. Thus
$$
1^2\ge0^2+0^2,
$$
with a large gap. All the bipartite entanglement of the balanced two-term idempotent is genuinely tripartite.

**Example (three-term one-excitation).** Each pairwise reduction has spectrum $(2/3,1/3)$ and its mixed-state concurrence is $C_{AB}=C_{AC}=2/3$; the one-tangle is $C_{A|BC}=\sqrt{8/9}$. Then
$$
C_{A|BC}^{\,2}=\frac89
 =\frac49+\frac49
 =C_{AB}^{\,2}+C_{AC}^{\,2},
$$
so the inequality is saturated. The three-term one-excitation idempotent has no residual tripartite entanglement in this measure; it has only its pairwise concurrences.

**Consequence.** For a pure three-factor state the pairwise squared concurrences satisfy
$$
C_{AB}^{\,2}+C_{AC}^{\,2}\le C_{A|BC}^{\,2}\le1.
$$
If a fourth partner is added, the same argument applied to the bipartition $A$ versus the rest bounds $C_{AB}^{\,2}+C_{AC}^{\,2}+C_{AD}^{\,2}\le C_{A|BCD}^{\,2}$, and so on. The inequality is a theorem about two-level reductions, not a general statement about arbitrary dimensions; for higher-dimensional systems the corresponding monogamy relation requires a different measure.

## The Cut Bound

Let a register consist of $n$ sites $\mathbb B_1\otimes\cdots\otimes\mathbb B_n$, and let $A$ be a contiguous block of sites. Write $\partial A$ for the set of bonds crossing the boundary of $A$ in the chain.

**Definition.** A state of the register is a **cut-factorized state** if each bond crossing the cut is supported by a single maximally entangled pair that is the same on every site, and all other correlations are absent. Equivalently, after pairing the sites across the cut, the state is a product of Bell idempotents, one per crossing bond, tensored with an uncorrelated state on the unmatched sites.

**Proposition (cut bound).** For a cut-factorized state,
$$
S(\tilde\rho_A)\le |\partial A|\ln2,
$$
with equality when every crossing bond carries one Bell idempotent.

*Proof.* A Bell idempotent contributes $\ln2$ to the entropy of a block that contains exactly one endpoint, and $0$ if it contains both or neither. Since the state is a product over pairs, entropy is additive. At most $|\partial A|$ pairs cross the boundary, hence the upper bound.

**The bound is not universal.** For an unrestricted state of $n$ two-level factors, the dimension bound is
$$
S(\tilde\rho_A)\le |A|\ln2,
$$
and for a pure global state the Schmidt bound is $\min\{|A|,|A^c|\}\ln2$. These bounds grow with the volume of the subsystem, not with the boundary. The maximally mixed state on $A$ saturates the first, and a maximally entangled pure state across the cut saturates the second. Thus the linear-in-boundary bound is a consequence of the assumed cut-factorization (and the finite-dimensional analogue of the gapped area law), not of the biquaternion algebra alone.

**The bound is not a parameter count.** The reduced state of a block of $m$ sites has $4^m-1$ real parameters; the reduction of an $n$-site register to that block discards $4^m(4^{n-m}-1)$ real parameters in the two-factor convention. The entropy bound $|\partial A|\ln2$ counts bits across the boundary and is linear in $n$ for a chain, while the parameter counts are exponential in the block size (or in the register size for the discarded count). The two numbers answer different questions: one counts degrees of freedom, the other bounds the information that crosses a cut. This distinction is stated in *Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners*, where the parameter count is computed explicitly.

## Summary of Inequalities

| inequality | statement | equality case |
| --- | --- | --- |
| subadditivity | $S(AB)\le S(A)+S(B)$ | product state |
| Araki–Lieb | $|S(A)-S(B)|\le S(AB)$ | complementary pure reductions |
| strong subadditivity | $S(ABC)+S(B)\le S(AB)+S(BC)$ | conditionally independent $A,C$ over $B$ |
| CKW monogamy | $C_{A|BC}^2\ge C_{AB}^2+C_{AC}^2$ | three-term one-excitation idempotent |
| cut bound | $S(A)\le|\partial A|\ln2$ (cut-factorized states) | one Bell idempotent per crossing bond |

## Further Reading

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). Relative entropy and its monotonicity.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). Concurrence and reduced spectra.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The reduction and the parameter count.
- [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html). Data processing in channel form.
- [Shearer's Inequality and the Entropy Method](shearers-inequality-and-the-entropy-method.html). Another entropy inequality, in the classical setting.
- [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The general finite-dimensional upstream.
