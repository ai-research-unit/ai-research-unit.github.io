# __Compiling Quaternion Rotations to Fault-Tolerant Quantum Gates (simplified)__

----> <a href="../articles_physics/compiling-quaternion-rotations-to-fault-tolerant-quantum-gates.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->


**Claim.** A quaternion rotation compiles to $U(q)=q_0I-i\vec q\cdot\vec\sigma$ with the Euler angles $\cos\frac\beta2=\sqrt{q_0^2+q_3^2}$, $\alpha+\gamma=2\operatorname{atan2}(q_3,q_0)$, $\alpha-\gamma=2\operatorname{atan2}(q_2,q_1)$; the $T$-count is $3\log_2(1/\varepsilon)$ per axis ($30,60,90$ for $\varepsilon=10^{-3},10^{-6},10^{-9}$) and $90$ per quaternion rotation, $90{,}000$ for $K=1000$; the reduced gate's guard is $q_\pm\neq0$.

**Symbols:** $q$ the unit quaternion; $U(q)\in SU(2)$ the gate; $\alpha,\beta,\gamma$ the Euler angles; $\varepsilon$ the synthesis error.

## The Load-Bearing Ideas

### 1. The Euler angles

$\cos\frac\beta2=\sqrt{q_0^2+q_3^2}$, $\alpha\pm\gamma=2\operatorname{atan2}(q_3,q_0)$, $2\operatorname{atan2}(q_2,q_1)$: e.g. $q=\cos45^\circ+\sin45^\circ k$ gives $\beta=0$, $\alpha=\gamma=45^\circ$; $q=\cos30^\circ+0.5\sin30^\circ(i+j)$ gives $\beta=41.41^\circ$, $\alpha=61.10^\circ$, $\gamma=-28.90^\circ$.

### 2. The T-count

$3\log_2(1/\varepsilon)$ per axis rotation: $\varepsilon=10^{-3}\to29.9\approx30$, $10^{-6}\to59.8$, $10^{-9}\to89.7$; per quaternion rotation (3 axes): $90$, $179$, $269$; $K=1000$ at $\varepsilon=10^{-3}$: $90{,}000$.

### 3. The arithmetic

Angles: $2$ arctangents, $2$ square roots, $4$ multiplications; merging adjacent rotations by a quaternion product ($16$, or $12$ bilinear) reduces $90{,}000\to30{,}000$ $T$ gates.

### 4. The guard

$\mathbb H$: unit $q$, no guard. Reduced: unitary iff $|q_+|=|q_-|=1$; the zero divisors $q_\pm=0$ are singular, not gates.

## What the Article Does Not Claim

It does not claim fewer $T$ gates than the Euler decomposition, nor the $3\log_2(1/\varepsilon)$ counts without synthesis, nor a unitary gate on the zero divisors.

## Five-Sentence Summary

1. $U(q)=q_0I-i\vec q\cdot\vec\sigma$ decomposes as $R_z(\alpha)R_y(\beta)R_z(\gamma)$ with $\cos\frac\beta2=\sqrt{q_0^2+q_3^2}$.
2. For $q=\cos30^\circ+0.5\sin30^\circ(i+j)$: $\beta=41.41^\circ$, $\alpha=61.10^\circ$, $\gamma=-28.90^\circ$.
3. The $T$-count is $3\log_2(1/\varepsilon)$ per axis: $30$, $60$, $90$ at $\varepsilon=10^{-3},10^{-6},10^{-9}$; $90$ per quaternion rotation.
4. $K=1000$ rotations at $\varepsilon=10^{-3}$ cost $90{,}000$ $T$ gates, $30{,}000$ after merging.
5. The reduced gate is unitary iff $|q_+|=|q_-|=1$ (guard $q_\pm\neq0$).

## One-Sentence Version

A quaternion rotation is the $SU(2)$ gate $U(q)$ with Euler angles $\cos\frac\beta2=\sqrt{q_0^2+q_3^2}$, $\alpha\pm\gamma=2\operatorname{atan2}(\dots)$, $T$-count $3\log_2(1/\varepsilon)$ per axis ($30$ at $\varepsilon=10^{-3}$), and its reduced version is guarded by $q_\pm\neq0$.

## What This Simplification Omits

- The proofs of the Euler formulas and of the synthesis count; the notation table; the further reading.

Kept: the claim; the symbols; the Euler angles with examples; the $T$-count; the merge; the guard.
