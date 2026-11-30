# __Exercise: The Reduced State of an Entangled Subsystem (simplified)__

----> <a href="../articles_physics/exercise-the-reduced-state-of-an-entangled-subsystem.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For the singlet state of two spin-$\frac12$ particles the state of particle 1 alone is the maximally mixed state — $\rho_1=\frac12I$ in the standard formulation, $\tilde Ϛ_{\Psi,1}=\frac12e_t$ in the biquaternion one — with purity $\frac12$ and von Neumann entropy $\log2$, whereas a product state leaves particle 1 pure.

**Symbols:** $\lvert\tilde\Xi_-\rangle=\frac{1}{\sqrt2}(\lvert\uparrow\downarrow\rangle-\lvert\downarrow\uparrow\rangle)$ the singlet; $\rho$ the joint density operator; $\rho_1=\mathrm{Tr}_2(\rho)$ the reduced density matrix, with $\mathrm{Tr}_2(A\otimes B)=A\cdot2\mathrm{Sc}(B)$; $\tilde\Pi_{\mathrm{id}}(\vec u)=\frac12(e_t+i\vec u)$ a single-qubit pure state; $\tilde\Pi_{\mathrm{id,singlet}}=\frac14(e_t\otimes e_t+\vec e_x\otimes\vec e_x+\vec e_y\otimes\vec e_y+\vec e_z\otimes\vec e_z)$ the joint idempotent; $\mathrm{Sc}_2$ the scalar part in the second factor with $\mathrm{Sc}_2(a\otimes b)=a\mathrm{Sc}(b)$; $\tilde Ϛ_{\Psi,1}=2\mathrm{Sc}_2(\tilde\Pi_{\mathrm{id,singlet}})$ the reduced state; $\vec s_\Psi$ the Bloch vector; $\tilde Q$ a rotor with $\tilde Q\tilde Q^{*}=e_t$.

## The Load-Bearing Ideas

### 1. The exercise

Two spin-$\frac12$ particles are prepared in the singlet; particle 1 alone is measured, along any direction; the question is the state of particle 1, ignoring particle 2. The answer is that it is the maximally mixed state, not a pure state — the quantum-mechanical mark of entanglement, since the information about particle 1 is not contained in any pure state of particle 1.

### 2. Standard route: partial trace term by term

The joint state is $\rho=\lvert\tilde\Xi_-\rangle\langle\tilde\Xi_-\rvert=\frac12(\lvert\uparrow\downarrow\rangle\langle\uparrow\downarrow\rvert-\lvert\uparrow\downarrow\rangle\langle\downarrow\uparrow\rvert-\lvert\downarrow\uparrow\rangle\langle\uparrow\downarrow\rvert+\lvert\downarrow\uparrow\rangle\langle\downarrow\uparrow\rvert)$; the partial trace over particle 2 uses $\mathrm{Tr}_2(A\otimes B)=A\cdot2\mathrm{Sc}(B)$ extended by linearity. The two diagonal terms give $\frac12\lvert\uparrow\rangle\langle\uparrow\rvert$ and $\frac12\lvert\downarrow\rangle\langle\downarrow\rvert$, and the cross terms vanish because $\lvert\uparrow\rangle$ and $\lvert\downarrow\rangle$ are orthogonal. Result: $\rho_1=\frac12I$, with $2\mathrm{Sc}(\rho_1^{2})=\frac12$ and $S(\rho_1)=-2\mathrm{Sc}(\rho_1\log\rho_1)=\log2$ — a mixed state carrying the maximum entropy a qubit admits.

### 3. Biquaternion route: the partial scalar part

A single-qubit pure state is an idempotent of $\mathbb{B}_\Psi$; the two-qubit state space is $\mathbb{B}\otimes\mathbb{B}$, and the singlet corresponds to the idempotent $\tilde\Pi_{\mathrm{id,singlet}}=\frac14(e_t\otimes e_t+\vec e_x\otimes\vec e_x+\vec e_y\otimes\vec e_y+\vec e_z\otimes\vec e_z)$. The reduced state is the partial scalar part in the second factor, $\tilde Ϛ_{\Psi,1}=2\mathrm{Sc}_2(\tilde\Pi_{\mathrm{id,singlet}})$, with the factor $2$ being the trace of a single qubit, $2\mathrm{Sc}(e_t)=2$, paid once when the second factor is collapsed. Term by term: the first term contributes $\frac14e_t\cdot2=\frac12e_t$, and each $\frac14\vec e_\imath\otimes\vec e_\imath$ contributes $\frac14\vec e_\imath\cdot2\mathrm{Sc}(\vec e_\imath)=0$, since $\mathrm{Sc}(\vec e_\imath)=0$; the result is $\tilde Ϛ_{\Psi,1}=\frac12e_t$, with $2\mathrm{Sc}(\tilde Ϛ_{\Psi,1}^{2})=2\cdot\frac14=\frac12$ and $S(\tilde Ϛ_{\Psi,1})=-2\mathrm{Sc}(\frac12e_t\log\frac12e_t)=\log2$ — the same values as the standard formulation.

### 4. Three properties of the reduced state

It is mixed: a general state is $\frac12(e_t+i\vec s_\Psi)$ with $\lvert\vec s_\Psi\rvert\le1$, and the pure states are those with $\lvert\vec s_\Psi\rvert=1$, whereas here $\vec s_\Psi=0$. It is invariant under all $*$-unitary transformations, $\tilde Q(\frac12e_t)\tilde Q^{*}=\frac12\tilde Q\tilde Q^{*}=\frac12e_t$ — a specific property of the maximally mixed state. And it is the state of maximum ignorance, entropy $\log2$ in nats, reflecting that it contains no information about which pure state particle 1 is in.

### 5. Contrast with a product state

For the product state $\lvert\uparrow\uparrow\rangle$ the reduced state is $\lvert\uparrow\rangle\langle\uparrow\rvert$ (times $2\mathrm{Sc}(\lvert\uparrow\rangle\langle\uparrow\rvert)=1$); in the biquaternion form $\tilde\Pi_{\mathrm{id,prod}}=\tilde\Pi_{\mathrm{id},1}\otimes\tilde\Pi_{\mathrm{id},1}$ with $\tilde\Pi_{\mathrm{id},1}=\frac12(e_t+i\vec e_z)$, and $\tilde Ϛ_{\Psi,\mathrm{prod},1}=2\mathrm{Sc}_2(\tilde\Pi_{\mathrm{id,prod}})=\tilde\Pi_{\mathrm{id},1}\cdot2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},1})=\tilde\Pi_{\mathrm{id},1}$, using $2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},1})=1$.

| State | Reduced state $\tilde Ϛ_{\Psi,1}$ | Purity | Entropy |
| --- | --- | --- | --- |
| Singlet | $\frac{1}{2}e_t$, mixed | $\frac{1}{2}$ | $\log 2$ |
| Product | $\frac{1}{2}(e_t+i\vec e_z)$, pure | $1$ | $0$ |

The contrast is the operational mark of entanglement: product states have pure reduced states, entangled states have mixed ones, and the more entangled the joint state, the more mixed the reduced state.

### 6. What the construction shows

The reduction is a partial scalar part, linear from $\mathbb{B}\otimes\mathbb{B}$ to $\mathbb{B}$, with $2\mathrm{Sc}_2$ paying the single-qubit trace once; entanglement is carried by the tensor-product terms $\vec e_\imath\otimes\vec e_\imath$, which the reduction kills; and purity and entropy sit naturally on $\mathbb{B}_\Psi$ as $2\mathrm{Sc}(\tilde Ϛ^{2})$ and $-2\mathrm{Sc}(\tilde Ϛ\log\tilde Ϛ)$. The two formulations agree because they are the same mathematics in different notation.

## What the Article Does Not Claim

The exercise is pedagogical: the two presentations are not different physics, and the results agree as they must. The reduction is defined by the partial scalar part in the second factor with the factor $2$, and no claim is made that the reduced state is defined without choosing a factor.

## Five-Sentence Summary

1. The question is the state of particle 1 in the singlet, and the answer is the maximally mixed state.
2. In the standard formulation the partial trace kills the cross terms and leaves $\rho_1=\frac12I$, with purity $\frac12$ and entropy $\log2$.
3. In the biquaternion formulation the partial scalar part kills the vector–vector terms and leaves $\tilde Ϛ_{\Psi,1}=\frac12e_t$, with the same purity and entropy.
4. The result is mixed, invariant under all $*$-unitary transformations, and carries maximum ignorance.
5. A product state instead leaves a pure reduced state with purity $1$ and entropy $0$, which is the operational mark of entanglement.

## One-Sentence Version

Reducing the singlet over one factor gives the maximally mixed state with entropy $\log2$ in both formulations, while a product state gives a pure state with entropy $0$.

## What This Simplification Omits

- The term-by-term cross-term computation in full; the comparison table with the other exercises of the series; the notation table and further reading.

Kept: the claim; the symbol list; the exercise; both routes with all numbers; the three properties; the product-state contrast with its two-row table; the closing illustrations; the agreement statement.
