# __Exercise: Two Spins in the Singlet State (simplified)__

----> <a href="../articles_physics/exercise-two-spins-in-the-singlet-state.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For two spin-$\frac12$ particles in the singlet state, measured along directions $\vec u_a$ and $\vec u_b$ at angle $\theta$ in the $xz$-plane, the probability of both outcomes up is $p(+,+)=\frac14(1-\vec u_a\cdot\vec u_b)=\frac14(1-\cos\theta)=\frac12\sin^{2}(\theta/2)$, and the biquaternion derivation obtains it as $4\operatorname{Sc}(\tilde\Pi_{\mathrm{id,singlet}}\circ\tilde\Pi_{\mathrm{id},++})$ from a singlet idempotent that is not a product of one-qubit idempotents.

**Symbols:** $\lvert\tilde\Xi_-\rangle=\frac{1}{\sqrt2}(\lvert\uparrow\downarrow\rangle-\lvert\downarrow\uparrow\rangle)$ the singlet; $\boldsymbol\sigma_1=\boldsymbol\sigma\otimes I$ and $\boldsymbol\sigma_2=I\otimes\boldsymbol\sigma$; $\tilde\Pi_{\mathrm{id}}(\vec u)=\frac12(I+\vec u\cdot\boldsymbol\sigma)$ the spin-up projector; $P_{++}=\tilde\Pi_{\mathrm{id}}(\vec u_a)\otimes\tilde\Pi_{\mathrm{id}}(\vec u_b)$; $\tilde\Pi_{\mathrm{id,singlet}}=\frac14(e_t\otimes e_t+\vec e_x\otimes\vec e_x+\vec e_y\otimes\vec e_y+\vec e_z\otimes\vec e_z)$; $\operatorname{Sc}$ the scalar part; $\theta$ the angle between the two directions.

## The Load-Bearing Ideas

### 1. The standard solution

The singlet is maximally entangled: it cannot be written as a product $\lvert\tilde\Xi_1\rangle\otimes\lvert\tilde\Xi_2\rangle$. Expanding $p(+,+)=\langle\tilde\Xi_-\lvert P_{++}\rvert\tilde\Xi_-\rangle$ gives $\frac14[\langle I\rangle+\langle\vec u_a\cdot\boldsymbol\sigma_1\rangle+\langle\vec u_b\cdot\boldsymbol\sigma_2\rangle+\langle(\vec u_a\cdot\boldsymbol\sigma_1)(\vec u_b\cdot\boldsymbol\sigma_2)\rangle]$; the single-particle terms vanish by rotational invariance, $\langle\sigma_{1j}\rangle=\langle\sigma_{2j}\rangle=0$, and the correlation term is $\sum_{j,k}a_jb_k(-\delta_{jk})=-\vec u_a\cdot\vec u_b$ from the singlet correlation $\langle\sigma_{1j}\sigma_{2k}\rangle=-\delta_{jk}$. So $p(+,+)=\frac14(1-\vec u_a\cdot\vec u_b)=\frac14(1-\cos\theta)=\frac12\sin^{2}(\theta/2)$.

### 2. The singlet idempotent and its properties

In $\mathbb B\otimes\mathbb B$ the singlet is the idempotent $\tilde\Pi_{\mathrm{id,singlet}}=\frac14(e_t\otimes e_t+\vec e_x\otimes\vec e_x+\vec e_y\otimes\vec e_y+\vec e_z\otimes\vec e_z)$. Idempotency follows from $(x\otimes y)\circ(z\otimes w)=(x\circ z)\otimes(y\circ w)$: the four diagonal terms each contribute $e_t\otimes e_t$ and the twelve off-diagonal terms group into six pairs, four of which sum to $4(\vec e_x\otimes\vec e_x+\vec e_y\otimes\vec e_y+\vec e_z\otimes\vec e_z)$, so the square returns $\frac{1}{16}\cdot4(e_t\otimes e_t+\dots)=\tilde\Pi_{\mathrm{id,singlet}}$. Its contraction is $4\operatorname{Sc}(\tilde\Pi_{\mathrm{id,singlet}})=\frac14\sum_{\imath}(2\operatorname{Sc}e_\imath)^{2}=1$, since $2\operatorname{Sc}e_t=2$ and $2\operatorname{Sc}\vec e_\imath=0$. Entanglement is visible as the fact that this element is not of the form $\tilde\Pi_{\mathrm{id},1}\otimes\tilde\Pi_{\mathrm{id},2}$ for any one-qubit idempotents.

### 3. The contraction formula for two qubits

The joint probability is $p(+,+)=4\operatorname{Sc}(\tilde\Pi_{\mathrm{id,singlet}}\circ\tilde\Pi_{\mathrm{id},++})$ with $\tilde\Pi_{\mathrm{id},++}=\frac14(e_t+i\vec u_a)\otimes(e_t+i\vec u_b)$, and the contraction factorises, $4\operatorname{Sc}(x\otimes y)=2\operatorname{Sc}(x)\cdot2\operatorname{Sc}(y)$. Evaluating term by term, the $e_t$ term contributes $2\cdot2=4$; for $\vec e_\imath$ the products give $2\operatorname{Sc}[e_\imath(e_t+i\vec u_a)]=-2i\vec u_{a,\imath}$ and likewise for $\vec u_b$, so the three vector terms sum to $-4\vec u_a\cdot\vec u_b$. The total is $p(+,+)=\frac{1}{16}(4-4\vec u_a\cdot\vec u_b)=\frac14(1-\vec u_a\cdot\vec u_b)$: the correlation enters through the products $\vec e_\jmath\vec u_a$ and $\vec e_\jmath\vec u_b$, which is how the two Bloch-sphere geometries combine.

### 4. The limits

Both formulations give the same limits:

| $\theta$ | $p(+,+)$ | Reading |
| --- | --- | --- |
| $0$ (same direction) | $0$ | same-sign outcomes impossible; perfect anti-correlation |
| $\pi/2$ (perpendicular) | $1/4$ | all four outcomes equally likely |
| $\pi$ (opposite) | $1/2$ | different-sign outcomes impossible |

At $\theta=0$ the different-sign outcomes have probability $1/2$ each; at $\theta=\pi$ the same-sign outcomes have $1/2$ each — the exact opposite, following from perfect anti-correlation along any common axis. In general the joint probabilities depend only on the angle between the two measurement directions. Not claimed: this is a worked exercise, not new physics — the formulations are the same mathematics, $\mathbb B\otimes\mathbb B\cong M_4(\mathbb C)$, with the singlet idempotent corresponding to the rank-one projector $\lvert\tilde\Xi_-\rangle\langle\tilde\Xi_-\rvert$.

## Five-Sentence Summary

1. The singlet is maximally entangled and cannot be written as a product of one-qubit states.
2. The joint up-up probability is $\frac14(1-\vec u_a\cdot\vec u_b)=\frac12\sin^{2}(\theta/2)$.
3. The biquaternion state is an idempotent in $\mathbb B\otimes\mathbb B$ built from the four unit pairs, normalised to contraction $1$ and not a product.
4. The probability is the tensor-product contraction $4\operatorname{Sc}(\tilde\Pi_{\mathrm{id,singlet}}\circ\tilde\Pi_{\mathrm{id},++})$, whose expansion gives $4-4\vec u_a\cdot\vec u_b$.
5. The limits $0$, $1/4$ and $1/2$ at $\theta=0,\pi/2,\pi$ express perfect anti-correlation along any common axis.

## One-Sentence Version

The singlet's up-up probability $\frac14(1-\vec u_a\cdot\vec u_b)$ follows from an entangled idempotent in the tensor square whose contraction with the joint measurement idempotent reproduces the standard anti-correlation.

## What This Simplification Omits

- The introduction's series framing; the full idempotency algebra in prose; the commentary in full; the four-exercise comparison table; the notation table and further reading.

Kept: the claim; the symbol list; the standard solution with the correlation identity; the singlet idempotent and its normalisation; the contraction computation; and the limit table with readings.
