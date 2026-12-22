# __Biquaternion Thermality: KMS States and the Modular Flow__

## Introduction

The Gibbs state of the preceding article is characterised by an analytic boundary condition on its correlation functions: the **KMS condition**. In the finite-dimensional biquaternion algebra the condition is an exact identity, not an asymptotic statement, because every matrix element of $e^{itH}$ is an entire function of $t$. This article states the condition, proves that the Gibbs state satisfies it and is the unique state that does, constructs the modular flow attached to a faithful state, and verifies the boundary condition on the two-level example.

The convention is the finite-dimensional one of *Thermality: The KMS Condition and the Modular Flow*. The algebra is $\mathbb B\cong M_2(\mathbb C)$ or a tensor power $\mathbb B^{\otimes n}\cong M_{2^n}(\mathbb C)$; the state functional is
$$
\omega_{\tilde\rho}(a)=2\,\mathrm{Sc}(\tilde\rho a),
$$
with the normalisation $2\,\mathrm{Sc}(a e_t)=2\,\mathrm{Sc}(a)$; the matrix trace belongs to the named matrix image.

## The KMS Condition

**Definition.** Let $H\in\mathbb B_\Psi$ be a self-adjoint Hamiltonian and let $\beta>0$. Define the automorphism group
$$
\sigma_t(a)=e^{itH}a e^{-itH},\qquad t\in\mathbb R.
$$
A state $\omega$ satisfies the **KMS condition at $\beta$** for $\sigma_t$ if for all $a,b\in\mathbb B$, the function
$$
F_{a,b}(t)=\omega\bigl(a\sigma_t(b)\bigr)
$$
extends to the strip $0<\operatorname{Im}z<\beta$ and satisfies the boundary relation
$$
F_{a,b}(t+i\beta)=\omega\bigl(\sigma_t(b)a\bigr)
\qquad(t\in\mathbb R).
$$
In finite dimension $F_{a,b}(z)$ is entire, so the analyticity hypothesis is automatic and only the boundary identity is imposed.

**Theorem (Gibbs is KMS).** Let
$$
\tilde\rho_\beta=\frac{e^{-\beta H}}{Z(\beta)},\qquad Z(\beta)=2\,\mathrm{Sc}(e^{-\beta H}),
$$
and let $\omega_\beta(a)=2\,\mathrm{Sc}(\tilde\rho_\beta a)$. Then $\omega_\beta$ satisfies the KMS condition at $\beta$ for $\sigma_t(a)=e^{itH}ae^{-itH}$.

*Proof.* For $z\in\mathbb C$ put
$$
F_{a,b}(z)=Z^{-1}2\,\mathrm{Sc}\bigl(e^{-\beta H}a e^{izH}b e^{-izH}\bigr).
$$
This is entire and agrees with $\omega_\beta(a\sigma_t(b))$ for real $t$. At $z=t+i\beta$,
$$
e^{izH}=e^{itH}e^{-\beta H},
\qquad
e^{-izH}=e^{\beta H}e^{-itH}.
$$
Inserting and using the cyclicity of the trace,
$$
\begin{aligned}
F_{a,b}(t+i\beta)
 &=Z^{-1}2\,\mathrm{Sc}\bigl(e^{-\beta H}a e^{itH}e^{-\beta H}b e^{\beta H}e^{-itH}\bigr)\\
 &=Z^{-1}2\,\mathrm{Sc}\bigl(e^{-\beta H}e^{itH}b e^{-itH}a\bigr)\\
 &=2\,\mathrm{Sc}\bigl(\tilde\rho_\beta\sigma_t(b)a\bigr)
 =\omega_\beta\bigl(\sigma_t(b)a\bigr).
\end{aligned}
$$
The third line is the cyclic move of the factor $e^{-\beta H}e^{itH}$ past $a,b$; since $e^{-\beta H}$ and $e^{itH}$ commute, the spectral projectors give the displayed rearrangement.

**Theorem (uniqueness in finite dimension).** For $M_n(\mathbb C)$ with self-adjoint $H$ and $\beta>0$, the unique state satisfying the KMS condition at $\beta$ for $\sigma_t(a)=e^{itH}ae^{-itH}$ is $\tilde\rho_\beta$.

*Proof sketch.* Choose an orthogonal eigen-idempotent family $\{\widetilde\Pi_{\mathrm{id},m}\}$ of $H$ with $H$ diagonal on these idempotents with eigenvalues $E_m$, and choose corner units $E_{mn}\in\widetilde\Pi_{\mathrm{id},m}\mathbb B\widetilde\Pi_{\mathrm{id},n}$ (so $E_{mn}E_{nm}=\widetilde\Pi_{\mathrm{id},m}$ and $E_{nm}E_{mn}=\widetilde\Pi_{\mathrm{id},n}$, not the product $\widetilde\Pi_{\mathrm{id},m}\widetilde\Pi_{\mathrm{id},n}=0$). Write $p_m=\omega(\widetilde\Pi_{\mathrm{id},m})$. Applying the boundary relation at $t=0$ to $a=E_{mn}$ and $b=E_{nm}$ gives
$$
e^{-\beta(E_n-E_m)}\,\omega(E_{mn}E_{nm})=e^{-\beta(E_n-E_m)}p_m=p_n=\omega(E_{nm}E_{mn}),
$$
so $p_n/p_m=e^{-\beta(E_n-E_m)}$ and the diagonal is proportional to $e^{-\beta E_m}$. Applying the boundary relation to $a=E_{mn}$ and the same corner unit in the opposite ordering, or equivalently reading the $mn$ matrix element of the state from $\omega(E_{nm}E_{mn})$, gives $\tilde\rho_{mn}=0$ whenever $m\ne n$. Thus $\tilde\rho$ is diagonal in the energy idempotent family with Gibbs weights, and normalization gives $\tilde\rho=\tilde\rho_\beta$.

## The Modular Flow

**Definition.** Let $\tilde\rho>0$ be a faithful state. Its **modular Hamiltonian** is
$$
K=-\log\tilde\rho,
\qquad
\tilde\rho=e^{-K}.
$$
The **modular flow** of $\tilde\rho$ is the automorphism group
$$
\sigma_t^{\tilde\rho}(a)=e^{itK}a e^{-itK}
 =\tilde\rho^{-it}a\tilde\rho^{it}.
$$

**Proposition.** The modular flow satisfies the KMS condition at $\beta=1$ for the state $\omega_{\tilde\rho}(a)=2\,\mathrm{Sc}(\tilde\rho a)$.

*Proof.* With $\tilde\rho=e^{-K}$, the same computation as the Gibbs theorem at $\beta=1$ gives
$$
\omega_{\tilde\rho}\bigl(a\sigma_t^{\tilde\rho}(b)\bigr)
 =2\,\mathrm{Sc}\bigl(\tilde\rho a \tilde\rho^{-it}b\tilde\rho^{it}\bigr),
$$
and at $t+i$,
$$
\sigma_{i}^{\tilde\rho}(b)=\tilde\rho^{1}b\tilde\rho^{-1}=\tilde\rho b\tilde\rho^{-1}.
$$
Then
$$
\omega_{\tilde\rho}\bigl(a\sigma_i^{\tilde\rho}(b)\bigr)
 =2\,\mathrm{Sc}(\tilde\rho a\tilde\rho b\tilde\rho^{-1})
 =2\,\mathrm{Sc}(a\tilde\rho b)
 =2\,\mathrm{Sc}(\tilde\rho b a)
 =\omega_{\tilde\rho}(ba).
$$

**Rescaling to inverse temperature $\beta$.** The modular flow $\sigma_s^{\tilde\rho}$ satisfies KMS at parameter $1$. Its rescaling
$$
\sigma_t^{\tilde\rho,\beta}(a)=\sigma_{t/\beta}^{\tilde\rho}(a)
 =\tilde\rho^{-it/\beta}a\tilde\rho^{it/\beta}
$$
satisfies the KMS condition at $\beta$: the substitution $s=t/\beta$ stretches the analytic strip in $t$ by $\beta$. For the Gibbs state $\tilde\rho_\beta=e^{-\beta H}/Z$, the constant $\log Z$ in $K=\beta H+\log Z\,e_t$ is central, so
$$
\sigma_t^{\tilde\rho_\beta,\beta}(a)
 =\sigma_{t/\beta}^{\tilde\rho_\beta}(a)
 =e^{itH}ae^{-itH},
$$
which is the flow of the Gibbs theorem. Thus the modular flow of a Gibbs state is the thermal flow after rescaling by $1/\beta$, and its KMS parameter is the inverse-temperature parameter $\beta$.

**Proposition (twisted periodicity and reflection).** For the Gibbs state, the analytically continued two-point function
$$
G_{a,b}(\tau)=2\,\mathrm{Sc}\bigl(\tilde\rho_\beta\,a(\tau)b\bigr),
\qquad a(\tau)=e^{\tau H}ae^{-\tau H},
$$
obeys the twisted periodicity
$$
G_{a,b}(\tau+\beta)=2\,\mathrm{Sc}\bigl(\tilde\rho_\beta\,b\,a(\tau)\bigr),
$$
which exchanges the order of the two insertions rather than leaving the fixed-order function unchanged. The equivalent boundary form is the reflection law
$$
G_{a,b}(\tau)=G_{b,a}(\beta-\tau)
\qquad(0\le\tau\le\beta).
$$

*Proof.* Insert $\tilde\rho_\beta=e^{-\beta H}/Z$ and use the commutation of $e^{\tau H}$ with $H$: cyclicity gives
$$
G_{a,b}(\tau+\beta)=\frac{2}{Z}\,\mathrm{Sc}\bigl(e^{-\beta H}e^{(\tau+\beta)H}ae^{-(\tau+\beta)H}b\bigr)
=2\,\mathrm{Sc}\bigl(\tilde\rho_\beta\,b\,a(\tau)\bigr).
$$
The reflection law follows by reinserting the trace and changing variables.

## The Two-Level Example

Take
$$
H=\omega\widetilde\Pi_{\mathrm{id},--},\qquad \widetilde\Pi_{\mathrm{id},--}=\frac12(e_t-i\vec e_z),\qquad \omega>0,
$$
and let $x=e^{-\beta\omega}$. The Gibbs state is
$$
\tilde\rho_\beta=\frac{\widetilde\Pi_{\mathrm{id},++} +x\widetilde\Pi_{\mathrm{id},--}}{1+x},
\qquad
p_0=\frac1{1+x},\quad p_1=\frac{x}{1+x}.
$$
The flow is
$$
\sigma_t(a)=e^{it\omega\widetilde\Pi_{\mathrm{id},--}}ae^{-it\omega\widetilde\Pi_{\mathrm{id},--}}
 =\widetilde\Pi_{\mathrm{id},++}a\widetilde\Pi_{\mathrm{id},++} +\widetilde\Pi_{\mathrm{id},--}a\widetilde\Pi_{\mathrm{id},--} +e^{it\omega}\widetilde\Pi_{\mathrm{id},--}a\widetilde\Pi_{\mathrm{id},++} +e^{-it\omega}\widetilde\Pi_{\mathrm{id},++}a\widetilde\Pi_{\mathrm{id},--}.
$$
The only time-dependent terms multiply the off-diagonal Peirce blocks by $e^{\pm it\omega}$.

**Boundary check, $a=b=\widetilde\Pi_{\mathrm{id},--}$.** Since $\sigma_{i\beta}(\widetilde\Pi_{\mathrm{id},--})=e^{-\beta\omega\widetilde\Pi_{\mathrm{id},--}}\widetilde\Pi_{\mathrm{id},--}e^{\beta\omega\widetilde\Pi_{\mathrm{id},--}}=\widetilde\Pi_{\mathrm{id},--}$ (because $\widetilde\Pi_{\mathrm{id},--}$ commutes with $H$),
$$
\omega_\beta(\widetilde\Pi_{\mathrm{id},--}\sigma_{i\beta}(\widetilde\Pi_{\mathrm{id},--}))=\omega_\beta(\widetilde\Pi_{\mathrm{id},--})=p_1
 =\omega_\beta(\widetilde\Pi_{\mathrm{id},--}\widetilde\Pi_{\mathrm{id},--}). \qquad\checkmark
$$

**Boundary check, off-diagonal.** In the Peirce-basis matrix units, let $L$ be a nonzero corner unit; thus $L\in\widetilde\Pi_{\mathrm{id},++}\mathbb B\widetilde\Pi_{\mathrm{id},--}$, and $L^*$ belongs to the opposite corner, with
$$
L^*L=\widetilde\Pi_{\mathrm{id},--},\qquad LL^*=\widetilde\Pi_{\mathrm{id},++}.
$$
Because $E_+=0$ and $E_-=\omega$,
$$
\sigma_{i\beta}(L)=e^{-\beta H}Le^{\beta H}=e^{\beta\omega}L.
$$
The boundary relation at $t=0$ for $a=L^*$, $b=L$ reads
$$
\omega_\beta\bigl(L^*\sigma_{i\beta}(L)\bigr)
 =e^{\beta\omega}\omega_\beta(L^*L)
 =e^{\beta\omega}p_1,
$$
while the opposite ordering is
$$
\omega_\beta\bigl(LL^*\bigr)=\omega_\beta(\widetilde\Pi_{\mathrm{id},++})=p_0.
$$
Since $p_1/p_0=e^{-\beta\omega}$, the two sides agree. This is the off-diagonal content of the KMS condition.

## Summary

| object | definition | property |
| --- | --- | --- |
| flow | $\sigma_t(a)=e^{itH}ae^{-itH}$ | automorphism group |
| KMS condition | $F_{a,b}(t+i\beta)=\omega(\sigma_t(b)a)$ | characterizes Gibbs state |
| Gibbs state | $\tilde\rho_\beta=e^{-\beta H}/Z$ | KMS at $\beta$ |
| modular Hamiltonian | $K=-\log\tilde\rho$ | $\tilde\rho=e^{-K}$ |
| modular flow | $\sigma_t^{\tilde\rho}(a)=\tilde\rho^{-it}a\tilde\rho^{it}$ | KMS at $1$ |
| rescaled flow | $\sigma_{t/\beta}^{\tilde\rho}$ | KMS at $\beta$ |
| Euclidean shift | $G_{a,b}(\tau+\beta)=2\,\mathrm{Sc}(\tilde\rho_\beta\,b\,a(\tau))$ | twisted shift, not fixed-order periodic |

## Further Reading

- [Biquaternion Gibbs States and the Modular Hamiltonian](biquaternion-gibbs-states-and-the-modular-hamiltonian.html). The variational principle and the explicit Gibbs state.
- [Biquaternion Temperature as a Period and Thermal Time](biquaternion-temperature-as-a-period-and-thermal-time.html). The period $\beta$ and the Matsubara frequencies.
- [Thermality: The KMS Condition and the Modular Flow](thermality-the-kms-condition-and-the-modular-flow.html). The general Part III article.
- [The Tomita Operator and the J-Modular Pair for the Biquaternion Algebra](the-tomita-operator-and-the-j-modular-pair-for-the-biquaternion-algebra.html). The operator origin of the modular flow.
- [Information Thermodynamics: Erasure, Work and the Demon](information-thermodynamics-erasure-work-and-the-demon.html). The finite-dimensional thermodynamics upstream.
