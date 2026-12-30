# __Quaternion-Valued Neural Network Compression__

----> <a href="../articles_physics_simplified/quaternion-valued-neural-network-compression_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

A dense layer of a neural network with $n$ quaternion inputs and $m$ quaternion outputs has weights $W\in\mathbb H^{m\times n}$ acting **on the left**, $\tilde y=W\tilde x$; a real dense layer with $4n$ inputs and $4m$ outputs has $16mn$ real weights and the quaternion layer has $4mn$: four times fewer. The multiplication count is the same ($16$ real multiplications per quaternion product). The gain is the parameter count (storage, regularisation, and the equivariance of the left action), and the algebra's price is that the weight matrix must act on the left only, since the quaternions do not commute.

This article states the layer, the parameter and multiplication ledger, the left-linearity constraint, and the reduced-biquaternion alternative (commutative, two complex channels, zero divisors). The arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*; the quaternion-valued networks of the literature (Parcollet et al.; Zhu et al.) are in the further reading.

## The Layer and the Ledger

**Definition.** A **quaternion dense layer** is $\tilde y_i=\sum_{j=1}^{n}W_{ij}\tilde x_j$ with $W_{ij}\in\mathbb H$ and $\tilde x_j\in\mathbb H$; a **quaternion convolution layer** is the same with the kernel sharing weights across positions.

**Proposition (the parameter count).** With $n$ quaternion inputs and $m$ quaternion outputs, the layer has $mn$ quaternion weights $=4mn$ real parameters, against $16mn$ for the real dense layer on $4n\to 4m$. The number of real multiplications per output is $16n$ in both cases ($12n$ with the Gauss bilinear form).

*Proof.* A $m\times n$ quaternion matrix has $mn$ entries, four reals each; the real dense matrix is $4m\times 4n=16mn$. One output $y_i$ sums $n$ quaternion products, each $16$ real multiplications (or the bilinear $12$); the real layer's row has $4n$ entries and $4$ outputs, $16n$ real multiplications.

**The numbers.** $n=m=1024$: real $16{,}777{,}216$ parameters, quaternion $4{,}194{,}304$ ($4\times$ fewer); $n=m=256$: $1{,}048{,}576$ against $262{,}144$. The forward pass: $16mn$ real multiplications either way ($16.8$M for the $1024$ layer), $12mn$ with the bilinear form ($12.6$M).

## The Left-Linearity Constraint

**Proposition (why the weights act on one side).** The map $\tilde x\mapsto W\tilde x=L_W\tilde x$ is left $\mathbb H$-linear: $L_W(\tilde a\tilde x)=\tilde a L_W(\tilde x)$ for $\tilde a\in\mathbb H$. It commutes with the right multiplications ($L_WR_a=R_aL_W$, by associativity), but with another left multiplication only iff $aW=Wa$: $L_{\tilde a}L_W=L_{\tilde a W}=L_{W\tilde a}=L_WL_{\tilde a}$. **A composition of left-multiplication layers is again one left multiplication ($W_2W_1$), which is the equivariance; the parameterisation is one-sided, and a two-sided layer $W_1\tilde xW_2$ has $8mn$ parameters and $32mn$ real multiplications.**

*Proof.* $L_{W_2}L_{W_1}\tilde x=W_2(W_1\tilde x)=(W_2W_1)\tilde x$ by associativity; $L_{\tilde a L_W}\tilde x=\tilde a W\tilde x$ against $L_WL_{\tilde a}\tilde x=W\tilde a\tilde x$, equal for all $x$ iff $\tilde aW=W\tilde a$ (take $\tilde x=e_t$).

## The Reduced-Biquaternion Alternative

A layer over $\mathbb B_{\mathrm{red}}$: $\tilde y=W\tilde x$ with the commutative product. By the idempotent coordinates the layer is two complex dense layers $\breve y_\pm=\breve W_\pm\breve x_\pm$ with $2mn$ complex weights $=4mn$ real parameters, the same count as the quaternion layer, and **no cross-channel coupling**: the two idempotent channels are independent, so the layer is a block-diagonal complex layer. The zero divisors ($\breve x_\pm=0$) mean a weight with $\breve W_+=0$ cannot see the $\breve x_+$ channel; the guard is not needed for the forward pass (no division) and is needed in any normalisation that divides by the reduced norm.

## What the Article Does Not Claim

It does not claim the quaternion layer is cheaper in multiplications (it is the same $16mn$, $12mn$ bilinear); it does not claim a gain in expressivity over real networks with the same number of real parameters (a $4\times$ smaller parameter count is the claim's scope); it does not claim the reduced layer couples channels; and the numbers are counts, not trained accuracies.

## Summary

A quaternion dense layer $\tilde y_i=\sum_j W_{ij}\tilde x_j$ has $4mn$ real parameters against $16mn$ for the real dense layer ($n=m=1024$: $4{,}194{,}304$ against $16{,}777{,}216$), the same $16mn$ ($12mn$ bilinear) real multiplications per pass; the weights act on one side (the two-sided form has $8mn$ parameters and $32$ multiplications); the reduced-biquaternion layer is two independent complex layers with $4mn$ real parameters and zero divisors on $\breve x_\pm=0$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde x\in\mathbb H^n$, $\tilde y\in\mathbb H^m$ | Input and output records |
| $W\in\mathbb H^{m\times n}$ | Quaternion weights |
| $L_W$, $R_a$ | Left and right multiplication maps |
| $\breve W_\pm$, $\breve x_\pm$ | Idempotent coordinates of the reduced layer |

## Further Reading

- T. Parcollet, M. Ravanelli, M. Morchid, G. Linarès, C. Trabelsi, R. De Mori and Y. Bengio, "Quaternion recurrent neural networks", *ICLR* 2019, and "Quaternion convolutional neural networks", *ICML* 2018: the quaternion layers.
- C. Zhu, Q. Li, Y. Wang and J. Zhang, "Quaternion-valued neural networks", and the survey literature: the layer's expressivity.
- *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
