# __Compiling Quaternion Rotations to Fault-Tolerant Quantum Gates__

----> <a href="../articles_physics_simplified/compiling-quaternion-rotations-to-fault-tolerant-quantum-gates_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

A quaternion rotation $R(\tilde q)$ compiled to a fault-tolerant quantum computer is a single-qubit gate $U(\tilde q)=\cos\frac\theta2\,I-i\sin\frac\theta2\,\vec u_{\mathrm{rot}}\cdot\vec\sigma$ in $SU(2)$; the compiler's cost is the number of Clifford+$T$ gates. The Euler decomposition writes $U(\tilde q)$ as three axis rotations ($ZYZ$), and each rotation with error $\digamma_{\mathrm{err}}$ costs $T$-count $3\log_2(1/\digamma_{\mathrm{err}})$ (the Solovay–Kitaev-type synthesis); the quaternion $\tilde q$ supplies the rotation and the compiler supplies the gates.

This article states the gate, the Euler decomposition, the $T$-count ledger and the worked numbers; the rotation theory is *Biquaternion Rotations and Lorentz Transformations*; the arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*.

## The Gate and the Decomposition

**Definition.** A quaternion $\tilde q=q_0e_t+q_1\vec e_x+q_2\vec e_y+q_3\vec e_z$ (unit) compiles to $U(\tilde q)=q_0I-i(q_1\sigma_x+q_2\sigma_y+q_3\sigma_z)$; the **Euler decomposition** is $U(\tilde q)=R_z(\theta_{\mathrm{eul},1})R_y(\theta_{\mathrm{eul},2})R_z(\theta_{\mathrm{eul},3})$ with $\tan\frac{\theta_{\mathrm{eul},1}}2=\frac{q_3}{q_0}$-type formulas, $\cos\frac{\theta_{\mathrm{eul},2}}2=|q_0+iq_3|=\sqrt{q_0^2+q_3^2}$.

**Proposition (the Euler angles).** Every $U(\tilde q)\in SU(2)$ is $R_z(\theta_{\mathrm{eul},1})R_y(\theta_{\mathrm{eul},2})R_z(\theta_{\mathrm{eul},3})$ with $\cos\frac{\theta_{\mathrm{eul},2}}2=\sqrt{q_0^2+q_3^2}$, $\theta_{\mathrm{eul},1}=2\arg(q_0+iq_3)$, $\theta_{\mathrm{eul},3}=2\arg(q_0-iq_3)$... more precisely $\theta_{\mathrm{eul},1}+\theta_{\mathrm{eul},3}=2\operatorname{atan2}(q_3,q_0)$ and $\theta_{\mathrm{eul},1}-\theta_{\mathrm{eul},3}=2\operatorname{atan2}(q_2,q_1)$.

*Proof.* Multiplying $R_zR_yR_z$ gives $q_0=\cos\frac{\theta_{\mathrm{eul},2}}2\cos\frac{\theta_{\mathrm{eul},1}+\theta_{\mathrm{eul},3}}2$, $q_3=\cos\frac{\theta_{\mathrm{eul},2}}2\sin\frac{\theta_{\mathrm{eul},1}+\theta_{\mathrm{eul},3}}2$, $q_2=\sin\frac{\theta_{\mathrm{eul},2}}2\sin\frac{\theta_{\mathrm{eul},1}-\theta_{\mathrm{eul},3}}2$, $q_1=\sin\frac{\theta_{\mathrm{eul},2}}2\cos\frac{\theta_{\mathrm{eul},1}-\theta_{\mathrm{eul},3}}2$: the displayed inversions.

**The numbers.** For $\tilde q=\cos45^\circ e_t+\sin45^\circ\vec e_z$ (a $90^\circ$ rotation about $z$): $\cos\frac{\theta_{\mathrm{eul},2}}2=1$, $\theta_{\mathrm{eul},2}=0$, $\theta_{\mathrm{eul},1}+\theta_{\mathrm{eul},3}=90^\circ$, $\theta_{\mathrm{eul},1}-\theta_{\mathrm{eul},3}=0$: $\theta_{\mathrm{eul},1}=\theta_{\mathrm{eul},3}=45^\circ$: one $R_z$ gate and two trivial ones. For $\tilde q=\cos30^\circ e_t+0.5\sin30^\circ(\vec e_x+\vec e_y)$ (a $60^\circ$ rotation about $(1,1,0)/\sqrt2$): $\cos\frac{\theta_{\mathrm{eul},2}}2=\sqrt{\cos^230^\circ+\sin^230^\circ/2}=\sqrt{0.75+0.125}=0.9354$, $\theta_{\mathrm{eul},2}=2\arccos0.9354=41.41^\circ$, $\theta_{\mathrm{eul},1}+\theta_{\mathrm{eul},3}=2\operatorname{atan2}(0.25,0.866)=32.20^\circ$, $\theta_{\mathrm{eul},1}-\theta_{\mathrm{eul},3}=2\operatorname{atan2}(0.25,0.25)=90^\circ$: $\theta_{\mathrm{eul},1}=61.10^\circ$, $\theta_{\mathrm{eul},3}=-28.90^\circ$.

## The T-Count

**Proposition (the synthesis count).** A rotation $R_{\vec u_{\mathrm{rot}}}(\theta)$ to error $\digamma_{\mathrm{err}}$ costs $T$-count $3\log_2(1/\digamma_{\mathrm{err}})$ (the standard Clifford+$T$ synthesis, up to constants); a quaternion rotation needs three axis rotations, hence $9\log_2(1/\digamma_{\mathrm{err}})$; a sequence of $K$ quaternion rotations shares the synthesis if the circuit is compiled jointly.

**The numbers.** $\digamma_{\mathrm{err}}=10^{-3}$: $3\log_2(10^3)=29.9\approx30$ per axis rotation, $90$ per quaternion rotation; $\digamma_{\mathrm{err}}=10^{-6}$: $59.8$ and $179$; $\digamma_{\mathrm{err}}=10^{-9}$: $89.7$ and $269$. For $K=1000$ rotations at $\digamma_{\mathrm{err}}=10^{-3}$: $90{,}000$ $T$ gates.

## The Arithmetic

The compilation is done classically: the Euler angles cost $2$ arctangents, $2$ square roots, $4$ multiplications; the quaternion product of a merged pair of rotations ($16$, or $12$ bilinear multiplications) is cheaper than recompiling both: $K=1000$ adjacent rotations merge into one quaternion before the count, saving a factor near $3$ in the $T$-count ($90{,}000\to 30{,}000$).

## The Zero-Divisor Guard

$\mathbb H$ is a division algebra: the unit quaternion is never zero, no guard. A reduced-biquaternion "rotation" $\breve Q$ has the idempotent coordinates $\breve Q_\pm$; the gate $U(\breve Q)$ is unitary iff $|\breve Q_+|=|\breve Q_-|=1$; the zero divisors $\breve Q_\pm=0$ are not gates ($U$ would be singular) and the guard is the same: $\breve Q_+\neq0$, $\breve Q_-\neq0$.

## What the Article Does Not Claim

It does not claim the quaternion formal languages a quantum gate with fewer $T$ gates than the Euler decomposition; it does not claim the $3\log_2(1/\digamma_{\mathrm{err}})$ counts are achieved without the Clifford+$T$ synthesis; it does not claim the reduced carrier gives a unitary gate on the zero divisors.

## Summary

$U(\tilde q)=q_0I-i\vec q\cdot\vec\sigma$ decomposes as $R_z(\theta_{\mathrm{eul},1})R_y(\theta_{\mathrm{eul},2})R_z(\theta_{\mathrm{eul},3})$ with $\cos\frac{\theta_{\mathrm{eul},2}}2=\sqrt{q_0^2+q_3^2}$, $\theta_{\mathrm{eul},1}\pm\theta_{\mathrm{eul},3}=2\operatorname{atan2}(q_3,q_0)$, $2\operatorname{atan2}(q_2,q_1)$; the $T$-count is $3\log_2(1/\digamma_{\mathrm{err}})$ per axis rotation ($30$ at $\digamma_{\mathrm{err}}=10^{-3}$, $60$ at $10^{-6}$, $90$ at $10^{-9}$) and $90$ per quaternion rotation, $90{,}000$ for $K=1000$; merging adjacent rotations saves near $3\times$; the reduced gate's guard is $\breve Q_\pm\neq0$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde q$ | The unit quaternion |
| $U(\tilde q)\in SU(2)$ | The single-qubit gate |
| $\theta_{\mathrm{eul},1},\theta_{\mathrm{eul},2},\theta_{\mathrm{eul},3}$ | The Euler angles |
| $\digamma_{\mathrm{err}}$ | The synthesis error |

## Further Reading

- The Clifford+$T$ synthesis literature (the Solovay–Kitaev theorem and the $T$-count); the quantum compiling reviews.
- *Biquaternion Rotations and Lorentz Transformations*, *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
