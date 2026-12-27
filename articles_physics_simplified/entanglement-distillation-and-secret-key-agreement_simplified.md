# __Entanglement Distillation and Secret-Key Agreement (simplified)__

----> <a href="../articles_physics/entanglement-distillation-and-secret-key-agreement.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Local operations and classical communication cannot create entanglement; distillation asks for the rate at which maximally entangled states are extracted, and the PPT criterion (partial transpose non-negative) is necessary for separability and sufficient only in $2\times2$ and $2\times3$. Bound-entangled states are entangled and non-distillable. The secret-key rate has the relative-entropy form.

**Symbols:** $\rho$ bipartite state; $\rho^{T_B}$ its partial transpose; $E_D$ distillable entanglement; $\mathcal N$ a channel.

## The Load-Bearing Ideas

### 1. LOCC is the free operation

Local channels and classical messages cannot increase entanglement, so the rate of conversion to maximally entangled states is a well-defined resource.

### 2. The PPT criterion

$\rho$ separable implies $\rho^{T_B}\ge0$; the converse holds in $2\times2$ and $2\times3$ only. Beyond it, PPT-entangled states exist.

### 3. Bound entanglement

A bound-entangled state is entangled and no maximally entangled state can be distilled from any number of copies.

### 4. Secret-key rate

The rate is given by the relative entropy of the conditioned state under the attack; the corpus's relative-entropy article supplies the $D(\rho\|\sigma)$.

## What the Article Does Not Claim

It does not settle the distillation questions in dimensions above $2\times3$, does not claim the converse of the PPT criterion, and does not give a general secret-key formula beyond the quoted standard one.

## One-Sentence Version

LOCC cannot create entanglement; PPT detects it in low dimensions, bound entanglement is the gap, and the secret-key rate is a relative entropy.
