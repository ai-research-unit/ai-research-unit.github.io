# __Biquaternion Accessible Information: The Holevo Bound and Discord__

## Introduction

An ensemble of biquaternion states carries two different amounts of information: the information present in the average state, and the information recoverable by a measurement. The first is the **Holevo quantity** $\chi$; the second is the **accessible information** $I_{\mathrm{acc}}$. The Holevo bound says that the second never exceeds the first. This article proves the bound, computes both quantities for two pure states at an arbitrary overlap, and defines the **discord**, which measures the part of the mutual information that cannot be extracted by a measurement on one subsystem alone.

The notation is that of *Biquaternion Information Theory: States, Entropy and Relative Entropy*, *Biquaternion Measurements: POVMs, Effects and the Positive Cone*, and *Biquaternion Registers*. Entropies are in nats unless bits are displayed.

## Ensembles and the Holevo Quantity

**Definition.** A finite **ensemble** is a family $\{p_x,\tilde\rho_x\}_{x=1}^{m}$, where $p_x\ge0$, $\sum_xp_x=1$, and each $\tilde\rho_x$ is a state. Its **average state** is
$$
\tilde\rho_{\mathrm{avg}}=\sum_{x=1}^{m}p_x\tilde\rho_x.
$$
The **Holevo quantity** is
$$
\chi(\{p_x,\tilde\rho_x\})
 =S(\tilde\rho_{\mathrm{avg}})-\sum_xp_xS(\tilde\rho_x).
$$

**Proposition (nonnegativity).** $\chi\ge0$.

*Proof.* The von Neumann entropy is concave, so
$$
S\!\left(\sum_xp_x\tilde\rho_x\right)\ge\sum_xp_xS(\tilde\rho_x).
$$

**Proposition (purity case).** If every $\tilde\rho_x$ is pure, then $\chi=S(\tilde\rho_{\mathrm{avg}})$. If, in addition, the states are orthogonal rank-one projections, then $\chi=H(p)=-\sum_xp_x\ln p_x$.

*Proof.* A pure state has $S(\tilde\rho_x)=0$; an orthogonal ensemble has average state diagonal with eigenvalues $p_x$.

## Accessible Information

**Definition.** For a POVM $\{E_y\}_{y=1}^{k}$, the outcome probability conditioned on $x$ is
$$
p(y|x)=2\,\mathrm{Sc}(E_y\tilde\rho_x).
$$
The **accessible information** of the ensemble is
$$
I_{\mathrm{acc}}\bigl(\{p_x,\tilde\rho_x\}\bigr)
 =\max_{\{E_y\}}\Bigl(H(p_Y)-\sum_xp_x\,H\bigl(p(\cdot|x)\bigr)\Bigr),
$$
where $p_Y=\sum_xp_xp(y|x)=2\,\mathrm{Sc}(E_y\tilde\rho_{\mathrm{avg}})$.

**Theorem (Holevo bound).** For every ensemble and every POVM,
$$
I(X:Y)\le\chi(\{p_x,\tilde\rho_x\}),
$$
and therefore $I_{\mathrm{acc}}\le\chi$.

*Proof.* Construct the classical-quantum state on a classical register $X$ and the biquaternion system:
$$
\tilde\rho_{XB}=\sum_xp_x\,\widetilde\Pi_{X,x}\otimes\tilde\rho_x,
$$
where $\widetilde\Pi_{X,x}$ are the orthogonal classical idempotents of the classical register $X$. A POVM $\{E_y\}$ defines a channel from $B$ to the classical outcome $Y$. By the data-processing inequality for mutual information,
$$
I(X:Y)\le I(X:B).
$$
The mutual information of $\tilde\rho_{XB}$ is
$$
I(X:B)
 =S(\tilde\rho_B)-S(\tilde\rho_B|X)
 =S(\tilde\rho_{\mathrm{avg}})-\sum_xp_xS(\tilde\rho_x)
 =\chi.
$$
The equality $S(\tilde\rho_B|X)=\sum_xp_xS(\tilde\rho_x)$ uses the block diagonal form of $\tilde\rho_{XB}$ in the $X$ basis.

**Equality cases.** Equality holds for an ensemble of orthogonal pure states, measured in their eigenbasis: then $p(y|x)=\delta_{xy}$ and $I(X:Y)=H(p)=\chi$. It fails in general for nonorthogonal states; the two-state example below exhibits a strict gap. The asymptotic version, in which many copies of the ensemble are available, is the Holevo–Schumacher–Westmoreland theorem and belongs to *Biquaternion Codes: Rate, Capacity and the Asymptotic Picture*. No single-copy achievability is claimed here.

## Two Pure States at an Overlap

Let $\tilde\rho_0$ and $\tilde\rho_1$ be pure rank-one Hermitian idempotents with module representatives $v_0,v_1$ having real normalised overlap
$$
c=\frac{\langle v_0,v_1\rangle}{\|v_0\|\|v_1\|}\in[0,1],
\qquad p_0=p_1=\frac12.
$$

**The Holevo quantity.** The average state has eigenvalues $(1\pm c)/2$, so
$$
\chi=h_{\mathrm{nat}}\!\left(\frac{1+c}{2}\right).
$$

**The accessible information.** Choose a module basis and representatives
$$
v_0=(1,0),\qquad v_1=(c,s),
\qquad s=\sqrt{1-c^2},
$$
which determine $\tilde\rho_0$ and $\tilde\rho_1$ through their rank-one idempotent images.
The optimal measurement is the Helstrom measurement for the two equiprobable states. Its conditional guessing probability is
$$
p_{\mathrm{guess}}=\frac{1+s}{2},
$$
and the outcome distribution is symmetric, so
$$
I_{\mathrm{acc}}
 =\ln2-h_{\mathrm{nat}}\!\left(\frac{1+s}{2}\right)
 =\ln2-h_{\mathrm{nat}}\!\left(\frac{1+\sqrt{1-c^2}}{2}\right).
$$

**Strictness.** At $c=1/\sqrt2$, so $s=1/\sqrt2$,
$$
\chi=h_{\mathrm{nat}}\!\left(\frac{1+1/\sqrt2}{2}\right)
 \approx0.416496\ \text{nats}
 \approx0.600876\ \text{bits},
$$
while
$$
I_{\mathrm{acc}}
 \approx0.276652\ \text{nats}
 \approx0.399124\ \text{bits}.
$$
Thus $I_{\mathrm{acc}}<\chi$ strictly. At $c=0$ the states are orthogonal and both quantities equal $\ln2$; at $c=1$ the states coincide and both vanish.

## Discord

**Definition.** For a bipartite state $\tilde\rho_{AB}$ the **mutual information** is
$$
I(A:B)=S(A)+S(B)-S(AB).
$$
A projective measurement on $B$ in a complete family $\{\widetilde\Pi_{\mathrm{id},j}\}$ produces outcome probabilities
$$
p_j=2\,\mathrm{Sc}\bigl((e_t\otimes\widetilde\Pi_{\mathrm{id},j})\tilde\rho_{AB}\bigr)
$$
and conditional states
$$
\tilde\rho_{A|j}
 =\frac{\operatorname{Tr}_B\bigl((e_t\otimes\widetilde\Pi_{\mathrm{id},j})\tilde\rho_{AB}\bigr)}{p_j}.
$$
Define
$$
J(A|B)=\max_{\{\widetilde\Pi_{\mathrm{id},j}\}}\left\{S(\tilde\rho_A)-\sum_jp_jS(\tilde\rho_{A|j})\right\},
$$
where the maximum is over projective measurements on $B$ (equivalently, over complete Peirce families). The **discord** is
$$
D(A|B)=I(A:B)-J(A|B).
$$

**Proposition.** $0\le D(A|B)\le I(A:B)$.

*Proof.* A projective measurement on $B$ is a channel $\mathcal M_B$ from $B$ to a classical outcome $Y$. By the data-processing inequality for mutual information,
$$
I(A:Y)\le I(A:B).
$$
For the measurement in a family $\{\widetilde\Pi_{\mathrm{id},j}\}$,
$$
I(A:Y)=S(\tilde\rho_A)-\sum_jp_jS(\tilde\rho_{A|j}),
$$
since the joint state of $A$ and the classical outcome is block diagonal and the entropy of the outcome cancels. Taking the maximum gives $J(A|B)\le I(A:B)$, hence $D(A|B)\ge0$; the upper bound $D\le I$ is immediate from $J\ge0$.

**Theorem (zero discord).** $D(A|B)=0$ if and only if $\tilde\rho_{AB}$ is **classical on $B$**: there is a complete Peirce family $\{\widetilde\Pi_{\mathrm{id},j}\}$ of $B$ and states $\tilde\rho_A^j$ of $A$ such that
$$
\tilde\rho_{AB}=\sum_jp_j\,\tilde\rho_A^j\otimes\widetilde\Pi_{\mathrm{id},j}.
$$

*Proof.* If the display holds, measuring $B$ in $\{\widetilde\Pi_{\mathrm{id},j}\}$ leaves the conditional states $\tilde\rho_A^j$ with probabilities $p_j$ and attains $J(A:B)=I(A:B)$, so $D=0$. Conversely, equality in data processing for a projective measurement forces $\tilde\rho_{AB}$ to commute with the measured projectors on $B$ and to be block diagonal in them, which is the display.

### Examples

1. **Product state.** If $\tilde\rho_{AB}=\tilde\rho_A\otimes\tilde\rho_B$, then $I(A:B)=0$ and $D=0$.
2. **Bell idempotent.** For any Bell idempotent, $S(AB)=0$ and $S(A)=S(B)=\ln2$, hence
   $$
   I(A:B)=2\ln2,\qquad J(A|B)=\ln2,\qquad D(A|B)=\ln2.
   $$
   The discord equals the entanglement entropy of the pure state.
3. **Separable state with positive discord.** Put
   $$
   \tilde\rho_{AB}=\frac12\Bigl(\widetilde\Pi_{\mathrm{id},0}\otimes\widetilde\Pi_{\mathrm{id},0}
                 +\widetilde\Pi_{\mathrm{plus}}\otimes\widetilde\Pi_{\mathrm{plus}}\Bigr),
   \qquad \widetilde\Pi_{\mathrm{plus}}=\frac12(e_t+i\vec e_x).
   $$
   This is a mixture of product states, hence separable. Its reductions are
   $$
   \tilde\rho_A=\tilde\rho_B=\frac12\Bigl(\widetilde\Pi_{\mathrm{id},0}+\widetilde\Pi_{\mathrm{plus}}\Bigr)
   =\begin{pmatrix}3/4&1/4\\1/4&1/4\end{pmatrix},
   $$
   with eigenvalues $(1\pm1/\sqrt2)/2$, so
   $$
   S(\tilde\rho_A)=S(\tilde\rho_B)=h_{\mathrm{nat}}\!\left(\frac{1+1/\sqrt2}{2}\right)
    \approx0.416496\ \text{nats}.
   $$
   The joint state has eigenvalues $(3/4,1/4,0,0)$, hence $S(\tilde\rho_{AB})=h_{\mathrm{nat}}(3/4)\approx0.562335$ nats and
   $$
   I(A:B)=2(0.416496)-0.562335\approx0.270656\ \text{nats}.
   $$
   A numerical maximization over projective measurements on $B$ gives
   $$
   J(A|B)\approx0.170720\ \text{nats},\qquad
   D(A|B)\approx0.099936\ \text{nats}\approx0.144177\ \text{bits}.
   $$
   Thus a separable state can have strictly positive discord: separability and zero discord are different conditions.

## Summary

| quantity | formula | example value |
| --- | --- | --- |
| Holevo quantity | $\chi=S(\tilde\rho_{\mathrm{avg}})-\sum_xp_xS(\tilde\rho_x)$ | $\ln2$ for equiprobable orthogonal pure qubit states |
| accessible information | maximum $I(X:Y)$ over POVMs | $\ln2$ for that orthogonal ensemble |
| mutual information | $I(A:B)=S(A)+S(B)-S(AB)$ | $2\ln2$ for a two-qubit Bell idempotent |
| discord | $D(A|B)=I(A:B)-J(A|B)$ | $\ln2$ for a two-qubit Bell idempotent |

## Further Reading

- [Biquaternion Information Theory: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). Entropy, relative entropy and data processing.
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](biquaternion-measurements-povms-effects-and-the-positive-cone.html). POVMs and the Born rule.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). Bipartite states and reductions.
- [Biquaternion Codes: Rate, Capacity and the Asymptotic Picture](biquaternion-codes-rate-capacity-and-the-asymptotic-picture.html). The asymptotic Holevo theorem.
- [The Holevo Bound and Accessible Information in Biquaternionic Form](../articles_physics/the-holevo-bound-and-accessible-information-in-biquaternionic-form.html). The physical adaptation of the Holevo quantity and accessible information.
- [Quantum Discord and Correlations Beyond Entanglement in Biquaternionic Form](../articles_physics/quantum-discord-and-correlations-beyond-entanglement-in-biquaternionic-form.html). Discord, the Holevo quantity and correlations beyond entanglement.
