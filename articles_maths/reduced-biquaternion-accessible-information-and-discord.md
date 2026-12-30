# __Reduced Biquaternion Accessible Information and Discord__

## Introduction

An **ensemble** is a family $(p_x,\rho_x)$ of states of the reduced biquaternion algebra weighted by prior probabilities $p_x$ (*Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*). A measurement, a POVM $(e_y)$, produces the joint distribution $p_{xy}=p_x\tau(\rho_xe_y)$. This article develops the accessible information, the Holevo bound, its saturation here, and the vanishing of the discord.

**The results.**
1. **The ensemble.** $(p_x,\rho_x)$ with $\rho_x=\rho(p_x')=p_x'\Pi_{\mathrm{id},++}+(1-p_x')\Pi_{\mathrm{id},--}$: each state is a point of the segment, a Bernoulli law with parameter $p_x'\in[0,1]$.
2. **The joint distribution.** Given a POVM $(e_y)=(e_{y+},e_{y-})$, $p_{xy}=p_x\,[p_x'e_{y+}+(1-p_x')e_{y-}]$; the mutual information $I(X:Y)=\sum_{x,y}p_{xy}\log_2\tfrac{p_{xy}}{p_xp_y}$.
3. **The accessible information.** $I_{\mathrm{acc}}=\max_{\text{POVMs}}I(X:Y)$; the maximum is attained by a two-outcome POVM; the projective measurement $(\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--})$ is optimal and gives $p_{y|x}=p_x'$ for $y=+$.
4. **The Holevo quantity.** In the reduced algebra, with $S$ the entropy of the binary law: $\chi=H\bigl(\sum_xp_x\rho_x\bigr)-\sum_xp_xH(\rho_x)=H(\bar p)-\sum_xp_xH(p_x')$.
5. **The Holevo bound.** $I(X:Y)\le\chi$ for every POVM; the bound is **saturated**: $I_{\mathrm{acc}}=\chi=H(\bar p)-\sum_xp_xH(p_x')$, with $\bar p=\sum_xp_xp_x'$; there is no "quantum deficit" in the accessible information.
6. **The sufficiency of the idempotent measurement.** The measurement in the idempotent basis carries all the information about the ensemble: $I(X:Y)=I(X:\text{state})=H(\bar p)-\sum_xp_xH(p_x')$.
7. **The discord.** The **discord** of a joint state $\rho^{XY}$ (a distribution on the product segment, i.e. on the square) is $D(\rho^{XY})=I(X:Y)-\max_{(e_y)}I(X:Y_e)$, where $Y_e$ is the outcome of the measurement $(e_y)$ on $Y$; in the reduced algebra the idempotent measurement is optimal and the discord vanishes identically: $D=0$.
8. **The zero-discord property.** Every state of the algebra is "classical": the algebra is commutative; the measurement in the idempotent basis does not disturb the state; hence the discord and the one-way information deficit vanish.
9. **The chain rule and the data processing.** $I(X:Y)$ is the mutual information of the classical joint distribution; the data processing holds; $\chi$ is monotone under channels; $\chi\ge I(X:Y)$ with equality iff the idempotent measurement is used.
10. **The interpretation.** The accessible information is the classical mutual information between the preparation label $X$ and the measurement outcome $Y$; the Holevo bound is saturated because the ensemble lies on the classical segment; the discord measures the failure of the commutativity, which is total here.

**The warning.** The Holevo quantity is defined with the Shannon entropies of the coordinate laws; the saturation $I_{\mathrm{acc}}=\chi$ is the classical equality and fails for ensembles in the matrix case.

**The boundaries.** The entropy: *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*; the measurements: *Reduced Biquaternion Measurements: POVMs, Effects and the Positive Cone*; the channels: *Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*; the general theory: *Accessible Information and Discord*.

**Notation.** $(p_x,\rho_x)$ the ensemble; $p_x'$ the Bernoulli parameter of $\rho_x$; $(e_y)$ a POVM; $I(X:Y)$; $\chi$ the Holevo quantity; $D$ the discord.

## The Ensemble and the Fourier Distribution

**Definition (ensemble).** An ensemble is a finite family $(p_x,\rho_x)$ with $p_x\ge0$, $\sum_xp_x=1$, $\rho_x=\rho(p_x')$ the state of parameter $p_x'\in[0,1]$.

**Theorem (the average state).** $\bar\rho=\sum_xp_x\rho_x=\rho(\bar p)$ with $\bar p=\sum_xp_xp_x'$; its entropy is $H(\bar p)$.

*Proof.* Linearity in the parameter of the segment.

**Theorem (the joint distribution).** $p_{xy}=p_x[p_x'e_{y+}+(1-p_x')e_{y-}]$; the marginal $\sum_y e_{y\pm}=1$ gives $\sum_yp_{xy}=p_x$; the conditional law is the Bernoulli mixture.

*Proof.* The Born weights of the POVM.

## The Accessible Information

**Definition (accessible information).** $I_{\mathrm{acc}}=\max_{(e_y)}I(X:Y)$.

**Theorem (the projective measurement is optimal).** For the ensemble $(p_x,\rho(p_x'))$ and the projective measurement $(\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--})$: $I(X:Y)=H(\bar p)-\sum_xp_xH(p_x')$; for every POVM $(e_y)$: $I(X:Y)\le H(\bar p)-\sum_xp_xH(p_x')$.

*Proof.* The projective measurement gives $p_{y|x}=p_x'$ ($y=+$); the mutual information is the difference of the entropies. The bound: the data processing for $I(X:Y)$ under the channel $x\mapsto$ state $\mapsto$ outcome; the outcome is a stochastic map of the Bernoulli parameter $p_x'$: $p_{y|x}=p_x'e_{y+}+(1-p_x')e_{y-}$; the entropy of a stochastic map of a Bernoulli law does not exceed $H(p_x')$ — the entropy of the outcome is at most $H(p_x')$, so the conditional entropy is at most $\sum p_xH(p_x')$, and the mutual information is at most $H(\bar p)-\sum p_xH(p_x')$.

## The Holevo Quantity

**Definition (Holevo).** $\chi=H(\bar p)-\sum_xp_xH(p_x')$.

**Theorem (the Holevo bound).** $I(X:Y)\le\chi$ for every POVM, with equality for the projective measurement; hence $I_{\mathrm{acc}}=\chi$.

*Proof.* The previous theorem; the equality at the projective measurement.

**Corollary (the saturation).** $I_{\mathrm{acc}}=H(\bar p)-\sum_xp_xH(p_x')$: the accessible information equals the Holevo quantity; the classical entropy difference is both an upper bound and an attained value.

*Proof.* The two theorems.

## The Discord

**Definition (discord).** For a joint distribution on the square (a state of the two-factor register), the discord is $D=I(X:Y)-\max_{(e_y)}I(X:Y_e)$, where $Y_e$ is the outcome of the measurement $(e_y)$ on $Y$ and $I(X:Y_e)$ the mutual information after the measurement.

**Theorem (the discord vanishes).** Every state of the reduced register has a joint probability law on the square; the measurement in the idempotent basis on $Y$ gives the same mutual information $I(X:Y)$ (the measurement does not disturb the state); hence $D=0$ for all states.

*Proof.* The state is a probability distribution; the idempotent measurement is the identity on the distribution; commuting algebra has no disturbance.

**Corollary (the one-way deficit).** The one-way information deficit and the symmetric discord both vanish: the state is classical in the sense of the information theory.

*Proof.* The same argument with the roles of $X$ and $Y$ exchanged.

## The Chain Rule and the Data Processing

**Theorem (the chain rule).** For a Markov chain $X\to Y\to Z$: $I(X:Z)\le I(X:Y)$; $I(X:YZ)=I(X:Y)+I(X:Z\mid Y)$.

*Proof.* The chain rule for the Shannon mutual information.

**Theorem (the data processing).** For every channel $T$: $\chi(T\mathcal E)\le\chi(\mathcal E)$ (the Holevo quantity contracts); $I(X:TY)\le I(X:Y)$.

*Proof.* The data processing for the mutual information and the entropy contraction; the Holevo quantity is the mutual information of the idempotent measurement.

## The Interpretation

**Theorem (the accessible information as a classical mutual information).** $I_{\mathrm{acc}}=I(X:M)$ where $M$ is the idempotent measurement: the accessible information is the classical mutual information between the preparation label and the idempotent outcome.

*Proof.* The joint distribution $p_{x\pm}=p_xp_x'^{\pm}$.

**Theorem (the meaning of the discord).** The discord measures the obstruction to the commutativity; here the algebra is commutative, the idempotent measurement is undoing, and $D=0$; in the matrix case the discord is a non-negative quantity vanishing iff the state is classical.

*Proof.* The definition and the vanishing theorem.

## Summary

| object | reduced |
|---|---|
| ensemble | $(p_x,\rho(p_x'))$ on the segment |
| joint law | $p_{xy}=p_x(p_x'e_{y+}+(1-p_x')e_{y-})$ |
| accessible information | $I_{\mathrm{acc}}=H(\bar p)-\sum_xp_xH(p_x')$ |
| Holevo bound | $I(X:Y)\le\chi$; equality at the idempotent measurement |
| discord | $0$ for every state |
| data processing | $\chi(T\mathcal E)\le\chi(\mathcal E)$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $(p_x,\rho_x)$ | the ensemble | this article |
| $\chi$ | the Holevo quantity | this article |
| $D$ | the discord | this article |
| $I_{\mathrm{acc}}$ | the accessible information | this article |

## Further Reading

- [Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy](informational-theory-on-reduced-biquaternions-states-entropy-and-relative-entropy.html), for the states and the entropy.
- [Reduced Biquaternion Measurements: POVMs, Effects and the Positive Cone](reduced-biquaternion-measurements-povms-effects-and-the-positive-cone.html), for the measurements.
- [Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](reduced-biquaternion-channels-kraus-operators-choi-rank-and-the-reversible-irreversible-dichotomy.html), for the channels.
- [Accessible Information and Discord](accessible-information-the-holevo-bound-and-discord.html), for the general theory.
