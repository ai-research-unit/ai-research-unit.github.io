# __Exercise: Measuring Spin Along an Arbitrary Direction (simplified)__

----> <a href="../articles_physics/exercise-measuring-spin-along-an-arbitrary-direction.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A spin-$\frac12$ particle prepared spin-up along $z$ and measured along a direction $\vec u_x$ at angle $\theta$ in the $xz$-plane is found up with probability $p_+=\cos^{2}(\theta/2)=(1+\cos\theta)/2$, and the biquaternion solution obtains the same number with idempotents in place of kets: the probability is the normalised Hermitian form $\operatorname{Sc}(\tilde\Pi_{\mathrm{id},n}\tilde\Pi_{\mathrm{id},z}^{*})/\operatorname{Sc}(\tilde\Pi_{\mathrm{id},z})$, which evaluates to $2\cdot\frac14(1+\cos\theta)$.

**Symbols:** $\lvert+z\rangle=(1,0)$ the spin-up-$z$ ket; $\vec u_x=(\sin\theta,0,\cos\theta)=\sin\theta\,\vec e_x+\cos\theta\,\vec e_z$ the measurement direction; $\vec S=\frac{h}{4\pi}\boldsymbol\sigma$ the spin; $\sigma_1,\sigma_2,\sigma_3$ the Pauli matrices; $\tilde\Pi_{\mathrm{id}}(\vec u)=\frac12(e_t+i\vec u)$ an idempotent; $\tilde H_\Psi=\frac{h}{4\pi}i\vec u_x$ the measurement operator; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The exercise in the standard formulation

Step 1, the state: $\lvert+z\rangle=\begin{pmatrix}1\\0\end{pmatrix}$, the $+1$ eigenvector of $\sigma_3$. Step 2, the measurement operator: $\vec u_x\cdot\vec S=\frac{h}{4\pi}\vec u_x\cdot\boldsymbol\sigma=\frac{h}{4\pi}\begin{pmatrix}\cos\theta&\sin\theta\\\sin\theta&-\cos\theta\end{pmatrix}$. Step 3, the eigenstate for the $+\frac{h}{4\pi}$ outcome: $\lvert+n\rangle=\begin{pmatrix}\cos(\theta/2)\\\sin(\theta/2)\end{pmatrix}$. Step 4, the probability: $p_+=\lvert\langle+n\mid+z\rangle\rvert^{2}=\lvert\cos(\theta/2)\rvert^{2}=\cos^{2}(\theta/2)=\frac{1+\cos\theta}{2}$.

### 2. The exercise in the biquaternion formulation

Step 1, the state: the pure state is the idempotent $\tilde\Pi_{\mathrm{id},z}=\frac12(e_t+i\vec e_z)$ of $\mathbb B_\Psi$. Step 2, the measurement operator: $\tilde H_\Psi=\frac{h}{4\pi}i\vec u_x$, the Hermitian element for the spin projection along $\vec u_x$. Step 3, the outcome idempotent: $\tilde\Pi_{\mathrm{id},n}=\frac12(e_t+i\vec u_x)$. Step 4, the probability: $p_+=\langle\tilde\Pi_{\mathrm{id},n},\tilde\Pi_{\mathrm{id},z}\rangle_*/\langle\tilde\Pi_{\mathrm{id},z},e_t\rangle_*$, and with the product $\tilde\Pi_{\mathrm{id},n}\circ\tilde\Pi_{\mathrm{id},z}=\frac14[e_t+i\vec e_z+i\vec u_x-\vec u_x\vec e_z]$ and $\vec u_x\vec e_z=-\sin\theta\,\vec e_y-\cos\theta\,e_t$, this is $\frac14[e_t+i\vec e_z+i\vec u_x+\sin\theta\,\vec e_y+\cos\theta\,e_t]$: the scalar part is $\frac14(1+\cos\theta)$, and the trace reading gives $p_+=2\cdot\frac14(1+\cos\theta)=\cos^{2}(\theta/2)=\frac{1+\cos\theta}{2}$.

### 3. The limits agree, and so does the expectation value

Both formulations give the same limits:

| $\theta$ | Measurement along | $p_+$ |
| --- | --- | --- |
| $0$ | $z$ | $\cos^{2}(0)=1$ |
| $\pi/2$ | $x$ | $\cos^{2}(\pi/4)=1/2$ |
| $\pi$ | $-z$ | $\cos^{2}(\pi/2)=0$ |

The expectation value follows the same pattern: $\langle\vec u_x\cdot\vec S\rangle_{+z}=\frac{h}{4\pi}\cos\theta$ in the standard formulation, and in the algebra $\langle\tilde H_\Psi\rangle_{\tilde\Pi_{\mathrm{id},z}}=2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},z}\circ\tilde H_\Psi)$ with $\tilde\Pi_{\mathrm{id},z}\circ\tilde H_\Psi=\frac{h}{8\pi}(i\vec u_x-\vec e_z\vec u_x)=\frac{h}{8\pi}(i\vec u_x-\sin\theta\,\vec e_y+\cos\theta\,e_t)$ and scalar part $\frac{h}{8\pi}\cos\theta$, giving $\frac{h}{4\pi}\cos\theta$.

### 4. What the two routes show, and what is not new

States and observables are elements of the same subspace $\mathbb B_\Psi$: both $\tilde\Pi_{\mathrm{id},z}$ and $\tilde\Pi_{\mathrm{id},n}$ are idempotents, and the whole calculation uses only the quaternion product rules and extraction of the scalar part, with no complex column vectors and no inner product. The geometry enters through the single scalar product $\vec u_x\cdot\vec e_z=\cos\theta$, which is where the $\cos\theta$ in the result originates. The agreement is not surprising, since the formulations are the same mathematics in different notation: $\mathbb B\cong M_2(\mathbb C)$, and $\tilde\Pi_{\mathrm{id}}(\vec u_x)=\frac12(e_t+i\vec u_x)$ corresponds exactly to the projector onto $\lvert+n\rangle$. Not claimed: this is a worked exercise, not new physics — there is no dynamics and no interaction in it.

## Five-Sentence Summary

1. Prepare spin-up along $z$ and measure along a direction at angle $\theta$ in the $xz$-plane.
2. In the standard formulation the probability is $\lvert\langle+n\mid+z\rangle\rvert^{2}=\cos^{2}(\theta/2)=(1+\cos\theta)/2$.
3. In the biquaternion formulation it is the normalised Hermitian form of two idempotents, whose scalar part $\frac14(1+\cos\theta)$ doubles to the same answer.
4. The limits $1$, $1/2$ and $0$ at $\theta=0,\pi/2,\pi$ agree, as does the expectation value $\frac{h}{4\pi}\cos\theta$.
5. Both routes compute the same mathematics, the algebra replacing kets and inner products with idempotents and the scalar part.

## One-Sentence Version

The spin measurement probability $\cos^{2}(\theta/2)$ comes out identically from kets and from the biquaternion pairing of two idempotents, because the two formulations are one mathematics in two notations.

## What This Simplification Omits

- The introduction's rationale for parallel presentations; the pedagogical commentary in full; the notation table and further reading.

Kept: the claim; the symbol list; the four standard steps; the four biquaternion steps with the product computation; the limiting-case table; the expectation-value calculation; and the structural observations with the no-new-physics caveat.
