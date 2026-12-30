# __Quaternion-Valued Neural Network Compression (simplified)__

----> <a href="../articles_physics/quaternion-valued-neural-network-compression.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->


**Claim.** A quaternion dense layer $y_i=\sum_jW_{ij} x_j$ has $4mn$ real parameters against $16mn$ for the real dense layer ($1024\times1024$: $4{,}194{,}304$ against $16{,}777{,}216$) at the same $16mn$ ($12mn$ bilinear) real multiplications; the weights act on one side; the reduced layer is two independent complex layers.

**Symbols:** $x\in\mathbb H^n$, $y\in\mathbb H^m$ the records; $W\in\mathbb H^{m\times n}$ the weights; $W_\pm$ the idempotent coordinates.

## The Load-Bearing Ideas

### 1. The ledger

Parameters: $mn$ quaternion weights $=4mn$ reals against $16mn$ real; multiplications per pass: $16mn$ ($12mn$ bilinear). Numbers: $n=m=1024$: $4{,}194{,}304$ against $16{,}777{,}216$ parameters, $16.8$M multiplications ($12.6$M bilinear); $n=m=256$: $262{,}144$ against $1{,}048{,}576$.

### 2. The side

$L_W$ is left-linear and commutes with right multiplication (associativity), but with another left multiplication $L_a$ only if $aW=Wa$; a composition of layers is one left multiplication $W_2W_1$; the two-sided layer $W_1xW_2$ has $8mn$ parameters and $32mn$ multiplications.

### 3. The reduced alternative

Over $\mathbb B_{\mathrm{red}}$ the layer is two complex dense layers $y_\pm=W_\pm x_\pm$ ($4mn$ real parameters, no cross-channel coupling); the zero divisors $x_\pm=0$ mean a weight with $W_+=0$ is blind to the $x_+$ channel; the division guard is the reduced norm.

## What the Article Does Not Claim

It does not claim cheaper multiplications; it does not claim more expressivity per real parameter beyond the count; it does not claim channel coupling in the reduced layer; the numbers are counts, not accuracies.

## Five-Sentence Summary

1. A quaternion dense layer has $mn$ quaternion weights, $4mn$ real parameters against $16mn$ for the real layer.
2. The multiplications per pass are $16mn$ ($12mn$ bilinear), the same.
3. At $1024\times1024$ the parameter counts are $4{,}194{,}304$ against $16{,}777{,}216$.
4. The weights act on one side; the two-sided layer costs $8mn$ parameters and $32mn$ multiplications.
5. The reduced layer is two independent complex layers with zero divisors on $x_\pm=0$.

## One-Sentence Version

A quaternion dense layer is four times smaller in parameters ($4mn$ against $16mn$) at the same multiplication count, acts on one side, and its reduced version is two independent complex layers.

## What This Simplification Omits

- The proofs of the parameter count and of the left-linearity statement; the notation table; the further reading; the discussion of equivariance.

Kept: the claim; the symbols; the ledger with numbers; the side constraint; the reduced alternative.
