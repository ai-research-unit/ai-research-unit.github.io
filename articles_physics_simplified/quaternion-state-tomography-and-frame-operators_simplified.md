# __Quaternion-State Tomography and Frame Operators (simplified)__

----> <a href="../articles_physics/quaternion-state-tomography-and-frame-operators.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->


**Claim.** The frame operator $S=\sum_ja_ja_j^{\mathsf T}$ is invertible iff the measurement directions $a_j$ span $\mathbb R^4$; the $\pm e_i$ design gives $S=2I_4$, $x_{\mathrm{est},i}=(y_{+i}-y_{-i})/2$ and variance $\sigma^2/2$; the reduced carrier's idempotent-line directions give a rank-deficient $S$.

**Symbols:** $a_j$ the measurement vector; $S$ the frame operator; $x_{\mathrm{est}}$ the least-squares reconstruction.

## The Load-Bearing Ideas

### 1. The operator and the criterion

$S=\sum_j a_ja_j^{\mathsf T}$; invertible iff the $a_j$ span $\mathbb R^4$: eigenvalues $\sum_j(a_j\cdot u)^2>0$ for all $u\neq0$.

### 2. The numbers

$\pm e_1,\dots,\pm e_4$ ($K=8$): $S=2I_4$, $x_{\mathrm{est},i}=(y_{+i}-y_{-i})/2$, variance $\sigma^2/2$; $e_1,\dots,e_4$ ($K=4$): $S=I_4$, variance $\sigma^2$. Twice the settings for $\sqrt2$ in the error.

### 3. The reduced carrier

On the idempotent lines $a_+=0$ the operator is rank-deficient: the measurement is blind to the $x_+$ channel; the guard is the span condition, i.e. $S$ invertible.

### 4. The arithmetic

$K=8$ projections of $4$ components: $32$ real products; the diagonal solve is four divisions.

## What the Article Does Not Claim

It does not claim $S$ is the Fisher information; it does not claim optimality beyond the $\pm e_i$ comparison; the variances are the Gaussian ones.

## Five-Sentence Summary

1. $S=\sum_ja_ja_j^{\mathsf T}$ is invertible iff the directions $a_j$ span $\mathbb R^4$.
2. The $\pm e_i$ design gives $S=2I_4$, $x_{\mathrm{est},i}=(y_{+i}-y_{-i})/2$, variance $\sigma^2/2$.
3. The $e_i$ design gives $S=I_4$ and variance $\sigma^2$: $2\times$ settings for $\sqrt2$ in the error.
4. The reduced carrier's idempotent-line directions are rank-deficient: the guard is the span.
5. The full state costs $8\times4=32$ real products and a diagonal solve of four divisions.

## One-Sentence Version

The tomography is the linear inversion with the frame operator $\sum a_ja_j^{\mathsf T}$ ($2I_4$ for $\pm e_i$, $I_4$ for $e_i$), invertible iff the directions span $\mathbb R^4$, the reduced lines being rank-deficient.

## What This Simplification Omits

- The proof of the invertibility criterion and the error propagation; the notation table; the further reading.

Kept: the claim; the symbols; the operator; the numbers; the reduced guard; the arithmetic.
