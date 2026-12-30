# __Tensor Completion in the Quaternion and Reduced-Biquaternion Frameworks (simplified)__

----> <a href="../articles_physics/tensor-completion-in-the-quaternion-and-reduced-biquaternion-frameworks.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->


**Claim.** The tubal-rank-$r$ completion of a slice of size $n_1\times n_2$ has $r(n_1+n_2-r)$ degrees of freedom; the reduced-biquaternion completion splits into two complex completions with a shared mask; the quaternion tensor's rank is a single integer against the reduced pair; the guard is the frequency zero divisor.

**Symbols:** $\Omega$, $P_\Omega$ the mask and its projection; $r$ the tubal rank; $\mathcal X_\pm$ the idempotent channels.

## The Load-Bearing Ideas

### 1. The sample law

$r(n_1+n_2-r)$: $7,12,15,16$ for $4\times4$ at $r=1,2,3,4$; $496,960,1792$ for $64\times64$ at $r=4,8,16$ against $4096$ entries.

### 2. The split

The observed reduced-biquaternion entries give $\mathcal X_+$, $\mathcal X_-$; the rank constraint is a pair; the completion is two complex completions on the shared mask.

### 3. The trap

A multiplicative parametrisation $\mathcal X=\mathcal A\ast\mathcal B$ admits zero-divisor factors; the guard is the additive (idempotent) parametrisation or the test of both coordinates at each frequency.

### 4. The quaternion contrast

$\mathbb H$ is a division algebra: the rank is one integer, the completion is one quaternion completion per frequency, at $16$ real multiplications per product.

## What the Article Does Not Claim

It does not claim a new algorithm for the reduced case (two complex ones), nor sufficiency of the count without incoherence, nor safety of the multiplicative form.

## Five-Sentence Summary

1. A rank-$r$ slice of size $n_1\times n_2$ has $r(n_1+n_2-r)$ degrees of freedom.
2. The numbers are $7,12,15,16$ for $4\times4$ and $496,960,1792$ for $64\times64$ at $r=4,8,16$.
3. The reduced-biquaternion completion is two complex completions on the shared mask.
4. The quaternion tensor's rank is one integer against the reduced pair.
5. The guard is the frequency zero divisor of a multiplicative parametrisation.

## One-Sentence Version

Tensor completion needs $r(n_1+n_2-r)$ samples per slice, the reduced case splits into two complex completions with a paired rank, the quaternion case has one rank, and the guard is the frequency zero divisor.

## What This Simplification Omits

- The proof of the degree count and of the split; the notation table; the further reading; the incoherence discussion.

Kept: the claim; the symbols; the count with numbers; the split; the trap; the quaternion contrast.
