# __Exercise: Entanglement Entropy and the Partial Trace (simplified)__

----> <a href="../articles_physics/exercise-entanglement-entropy-and-the-partial-trace.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For a pure two-qubit state the two reduced states have the same spectrum, so the entanglement entropy $S=-\mathrm{Tr}(\rho_1\log\rho_1)$ depends on one invariant — the larger Schmidt coefficient squared, equivalently $\lvert\vec s_{\Psi,1}\rvert$ — and the biquaternion candidate $-2\mathrm{Sc}(\tilde Ϛ_\Psi\log\tilde Ϛ_\Psi)$ is correct, for states in the interior of the Bloch ball and on the principal branch; for mixed joint states the reduced entropy measures the marginal's mixedness, not entanglement.

**Symbols:** $M=(M_{ij})$ the coefficient matrix of $\lvert\tilde\Xi\rangle=\sum_{ij}M_{ij}\lvert i\rangle\lvert j\rangle$, $M^\dagger$ its adjoint; $\rho_1=MM^\dagger$ and $\rho_2=M^\dagger M$ the reduced states; $s_1\ge s_2\ge0$ the Schmidt coefficients; $h(p)=-p\log p-(1-p)\log(1-p)$ the binary entropy with $0\log0=0$; $\tilde\Pi_{\mathrm{id},\theta}$ the idempotent of $\lvert\tilde\Xi_\theta\rangle$; $\mathrm{Ric}_{\imath\jmath}=\langle\sigma_\imath\otimes\sigma_\jmath\rangle$ the Pauli-string coefficients; $\tilde Ϛ_{\Psi,1}=2\mathrm{Sc}_2(\tilde\Pi_{\mathrm{id}})$ and $\tilde Ϛ_{\Psi,2}=2\mathrm{Sc}_1(\tilde\Pi_{\mathrm{id}})$ the two reductions; $\vec s_\Psi$ a Bloch vector; $\tilde\Pi_{\mathrm{id},1,2}(\vec u)$ the idempotents of a direction.

## The Load-Bearing Ideas

### 1. The exercise, in four parts

For a pure two-qubit state $\rho=\lvert\tilde\Xi\rangle\langle\tilde\Xi\rvert$ with reductions over each factor, show $S(\rho_1)=S(\rho_2)$ and name the invariant; compute the worked family $\lvert\tilde\Xi_\theta\rangle=\cos\theta\lvert\uparrow\uparrow\rangle+\sin\theta\lvert\downarrow\downarrow\rangle$ with $\theta\in[0,\frac{\pi}{4}]$ both ways; check the limits; and decide the candidate $S(\tilde Ϛ_\Psi)=-2\mathrm{Sc}(\tilde Ϛ_\Psi\log\tilde Ϛ_\Psi)$. A fifth part is a warning: the entropy of the reduced state is an entanglement measure for pure joint states only.

### 2. Schmidt route: the reductions are $MM^\dagger$ and $M^\dagger M$

With normalisation $2\mathrm{Sc}(MM^\dagger)=1$, the matrix elements give $\rho_1=MM^\dagger$ and $\rho_2=M^\dagger M$; for the worked family $M_\theta=\mathrm{diag}(\cos\theta,\sin\theta)$, so $\rho_1=\rho_2=\mathrm{diag}(\cos^{2}\theta,\sin^{2}\theta)$ immediately. The singular value decomposition $M=U\Sigma V^\dagger$ with $\Sigma=\mathrm{diag}(s_1,s_2)$ and $s_1^{2}+s_2^{2}=1$ gives the Schmidt decomposition $\lvert\tilde\Xi\rangle=s_1\lvert u_1\rangle\lvert v_1\rangle+s_2\lvert u_2\rangle\lvert v_2\rangle$, so the two reductions are not equal in general but have the same eigenvalues $s_1^{2},s_2^{2}$, hence $S(\rho_1)=S(\rho_2)=-\sum_\imath s_\imath^{2}\log s_\imath^{2}=h(s_1^{2})$. The invariant is the larger Schmidt coefficient squared, $s_1^{2}\in[\frac12,1]$, or equivalently the pair.

### 3. Limits: product states and the continuum of maximal entanglement

$S=0$ exactly when one Schmidt coefficient vanishes, i.e. for a product state; $S=\log2$ exactly when $s_1=s_2=1/\sqrt2$, i.e. maximal entanglement — the four Bell states are canonical examples but not the only ones, since any local rotor applied to a Bell state qualifies, so the maximally entangled states form a continuum of three real dimensions among the six of the pure-state rays, and no finite catalogue exhausts them. Since $h$ is strictly concave, its maximum over $s_1^{2}\in[\frac12,1]$ is $\log2$ at $s_1^{2}=\frac12$ and its minimum is $0$ at $s_1^{2}=1$; there is no other case for two qubits.

### 4. Biquaternion route: reduce the idempotent, then read the qubit formula

The pure state corresponds to a unit-weight Hermitian idempotent; for the worked family the Pauli-string coefficients are $R_{tt}=1$, $R_{tz}=R_{zt}=\cos2\theta$, $R_{zz}=1$, $R_{xx}=\sin2\theta$, $R_{yy}=-\sin2\theta$, all others zero, giving $\tilde\Pi_{\mathrm{id},\theta}=\frac14(e_t\otimes e_t-\vec e_z\otimes\vec e_z+\sin2\theta(\vec e_y\otimes\vec e_y-\vec e_x\otimes\vec e_x)+i\cos2\theta(\vec e_z\otimes e_t+e_t\otimes\vec e_z))$, which is a product idempotent at $\theta=0$ and the Bell idempotent $\tilde\Pi_{\mathrm{id},\Xi^{+}}$ at $\theta=\frac{\pi}{4}$. The partial scalar part uses $2\mathrm{Sc}_2(e_\imath\otimes e_\jmath)=2\delta_{\jmath t}e_\imath$; only the terms with $e_t$ in the second factor survive, so $\tilde Ϛ_{\Psi,1}=\frac12(e_t+i\cos2\theta\,\vec e_z)$, a state with Bloch vector $\vec s_\Psi=\cos2\theta\,\vec e_z$ of length $\lvert\cos2\theta\rvert$. Then $\eta_\pm=\frac12(1\pm\lvert\vec s_\Psi\rvert)$ gives $\eta_+=\cos^{2}\theta$ and $\eta_-=\sin^{2}\theta$ for $\theta\in[0,\frac{\pi}{4}]$, hence $S(\tilde Ϛ_{\Psi,1})=-\cos^{2}\theta\log\cos^{2}\theta-\sin^{2}\theta\log\sin^{2}\theta=h(\cos^{2}\theta)$, agreeing with the Schmidt route because the Schmidt coefficients are $(\cos\theta,\sin\theta)$. Endpoints: at $\theta=0$, $\tilde Ϛ_{\Psi,1}=\tilde\Pi_{\mathrm{id},1}$, $\vec s_\Psi=\vec e_z$, $S=0$; at $\theta=\frac{\pi}{4}$, $\tilde Ϛ_{\Psi,1}=\frac12e_t$, $\vec s_\Psi=0$, $S=\log2$.

### 5. The general statement, and the entropy functional verdict

For a general pure idempotent the two reductions are states of $\mathbb{B}_\Psi$ with spectra $(1\pm\lvert\vec s_{\Psi,1}\rvert)/2$ and $(1\pm\lvert\vec s_{\Psi,2}\rvert)/2$, and the Schmidt theorem reads $\lvert\vec s_{\Psi,1}\rvert=\lvert\vec s_{\Psi,2}\rvert$ with $S(\tilde Ϛ_{\Psi,1})=S(\tilde Ϛ_{\Psi,2})=h(\frac{1+\lvert\vec s_{\Psi,1}\rvert}{2})$: the entropy is a function of the length of either reduced Bloch vector, maximal entanglement being $\lvert\vec s_{\Psi,1}\rvert=0$ and a product state $\lvert\vec s_{\Psi,1}\rvert=1$. For the candidate functional, with $0<\lvert\vec s_\Psi\rvert<1$ and the spectral decomposition in $\tilde\Pi_{\mathrm{id},1,2}(\vec u_s)$, the principal logarithm is $\log\tilde Ϛ_\Psi=\log\eta_+\tilde\Pi_{\mathrm{id},1}(\vec u_s)+\log\eta_-\tilde\Pi_{\mathrm{id},2}(\vec u_s)$; multiplying and using $\mathrm{Sc}(\tilde\Pi_{\mathrm{id},1,2})=\frac12$ gives $2\mathrm{Sc}(\tilde Ϛ_\Psi\log\tilde Ϛ_\Psi)=\sum_{i=\pm}\eta_i\log\eta_i$, so $-2\mathrm{Sc}(\tilde Ϛ_\Psi\log\tilde Ϛ_\Psi)=S$ — the candidate is correct. Two qualifications: the branch is load-bearing, since the extra branches (an added $2\pi in\,e_t$, or a shift $\Theta\mapsto\Theta+2\pi k$) change the value; and the domain ends at the pure states, since the logarithm exists exactly on the invertibles $\langle\tilde Q\rangle_{\natural}\ne0$.

### 6. A case the partial trace does not decide

The equal mixture $\tilde Ϛ_{\Psi,\mathrm{mix}}=\frac12\tilde\Pi_{\mathrm{id},\Xi^{+}}+\frac12\tilde\Pi_{\mathrm{id},\Xi^{-}}$ reduces to $\frac12e_t$ on each factor, since every Bell idempotent has $2\mathrm{Sc}_1=2\mathrm{Sc}_2=\frac12e_t$ and the reduction is linear, so $\lvert\vec s_{\Psi,1}\rvert=0$ and $S=\log2$ — maximal. But the mixture is $\frac14(e_t\otimes e_t-\vec e_z\otimes\vec e_z)=\frac12\tilde\Pi_{\mathrm{id},1}\otimes\tilde\Pi_{\mathrm{id},1}+\frac12\tilde\Pi_{\mathrm{id},2}\otimes\tilde\Pi_{\mathrm{id},2}$, a classical mixture of $\lvert\uparrow\uparrow\rangle$ and $\lvert\downarrow\downarrow\rangle$, separable, with zero entanglement by any measure. So $\log2$ measures the mixedness of the marginal, not the entanglement: for a pure joint state the reduced entropy is the entanglement entropy, for a mixed one it is not.

## What the Article Does Not Claim

The reductions and the two partial scalar parts are the parent articles' results, assumed without rederivation. The exercise does not claim that the reduced entropy is an entanglement measure for mixed states; it states the opposite. And the entropy-functional verdict is qualified: correct in the interior of the Bloch ball on the principal branch, with the maximally mixed case being the scalar case.

## Five-Sentence Summary

1. The reductions $\rho_1=MM^\dagger$ and $\rho_2=M^\dagger M$ share the spectrum $s_1^{2},s_2^{2}$, so the entropy depends on the larger Schmidt coefficient squared.
2. It vanishes on product states, is $\log2$ on the continuum of maximally entangled states, and is maximized only at $s_1^{2}=\frac12$.
3. The biquaternion route reduces the idempotent to $\frac12(e_t+i\cos2\theta\vec e_z)$ and gives $h(\cos^{2}\theta)$, agreeing with the Schmidt answer.
4. In general the entropy is $h(\frac{1+\lvert\vec s_{\Psi,1}\rvert}{2})$, and the candidate $-2\mathrm{Sc}(\tilde Ϛ_\Psi\log\tilde Ϛ_\Psi)$ is verified on the principal branch in the Bloch interior.
5. For a separable mixture of two Bell states the reduced entropy is maximal while the entanglement is zero, so the measure is only for pure joint states.

## One-Sentence Version

The entanglement entropy of a pure two-qubit state is the binary entropy of the larger Schmidt coefficient squared, matched by the biquaternion formula and by the reduced Bloch-vector length, and it ceases to measure entanglement for mixed joint states.

## What This Simplification Omits

- The further problems P1–P6; the relation to the other exercises; the detailed Riccati-coefficient recomputation; the notation table and further reading.

Kept: the claim; the symbol list; the four parts and the warning; the Schmidt route with both reductions and the invariant; the limits and the continuum; the biquaternion route with the full idempotent and both endpoints; the general statement and the functional verdict with both qualifications; the separable-mixture counterexample.
