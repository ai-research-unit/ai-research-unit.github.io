# __Exercise: Successive Measurements of Spin (simplified)__

----> <a href="../articles_physics/exercise-successive-measurements-of-spin.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A spin-$\frac12$ particle prepared spin-up along $z$, then measured along $\vec u_x$ at angle $\theta_1$ and then along $\vec u_y$ at angle $\theta_2$ (all in the $xz$-plane), is found up twice with joint probability $p(+,+)=\cos^{2}(\theta_1/2)\cos^{2}((\theta_2-\theta_1)/2)$ — a product of two normalised Hermitian forms, because the first measurement replaces the state idempotent with a new one.

**Symbols:** $\lvert+z\rangle=(1,0)$; $\lvert+n(\theta)\rangle=(\cos(\theta/2),\sin(\theta/2))$ the spin-up state along a direction at angle $\theta$; $\vec u_x=\sin\theta_1\vec e_x+\cos\theta_1\vec e_z$ and $\vec u_y=\sin\theta_2\vec e_x+\cos\theta_2\vec e_z$ the measurement directions; $\tilde\Pi_{\mathrm{id}}(\vec u)=\frac12(e_t+i\vec u)$ an idempotent; $\operatorname{Sc}$ the scalar part; $\circ$ the biquaternion product.

## The Load-Bearing Ideas

### 1. The standard solution: two factors

The initial state is $\lvert+z\rangle$; the two outcome states are $\lvert+\vec u_x\rangle=(\cos(\theta_1/2),\sin(\theta_1/2))$ and $\lvert+\vec u_y\rangle=(\cos(\theta_2/2),\sin(\theta_2/2))$. The joint probability is the product $p(+,+)=\lvert\langle+\vec u_x\mid+z\rangle\rvert^{2}\cdot\lvert\langle+\vec u_y\mid+\vec u_x\rangle\rvert^{2}$: the first factor is $\cos^{2}(\theta_1/2)$, and because the angle between the directions is $\theta_2-\theta_1$, the second is $\cos^{2}((\theta_2-\theta_1)/2)$. So $p(+,+)=\cos^{2}(\theta_1/2)\cos^{2}((\theta_2-\theta_1)/2)$, each factor being a Born probability, the second conditional on the first outcome.

### 2. The biquaternion solution: two pairings and the state update

The states are $\tilde\Pi_{\mathrm{id},z}=\frac12(e_t+i\vec e_z)$, $\tilde\Pi_{\mathrm{id},\vec u_x}=\frac12(e_t+i\vec u_x)$ and $\tilde\Pi_{\mathrm{id},\vec u_y}=\frac12(e_t+i\vec u_y)$, and the joint probability is the product of two normalised Hermitian forms, $\frac{\langle\tilde\Pi_{\mathrm{id},\vec u_x},\tilde\Pi_{\mathrm{id},z}\rangle_*}{\langle\tilde\Pi_{\mathrm{id},z},e_t\rangle_*}\cdot\frac{\langle\tilde\Pi_{\mathrm{id},\vec u_y},\tilde\Pi_{\mathrm{id},\vec u_x}\rangle_*}{\langle\tilde\Pi_{\mathrm{id},\vec u_x},e_t\rangle_*}$. The first factor is $2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},\vec u_x}\circ\tilde\Pi_{\mathrm{id},z})=\cos^{2}(\theta_1/2)$; the second uses $\tilde\Pi_{\mathrm{id},\vec u_y}\circ\tilde\Pi_{\mathrm{id},\vec u_x}=\frac14[(1+\vec u_y\cdot\vec u_x)e_t+i\vec u_x+i\vec u_y-\vec u_y\times\vec u_x]$, whose scalar part gives $2\operatorname{Sc}=\frac12(1+\vec u_y\cdot\vec u_x)=\frac12(1+\cos(\theta_2-\theta_1))=\cos^{2}((\theta_2-\theta_1)/2)$, since both directions lie in the $xz$-plane. Crucially, after the first measurement the state is not $\tilde\Pi_{\mathrm{id},z}$ but the new idempotent $\tilde\Pi_{\mathrm{id},\vec u_x}$: this is the algebraic content of the state update, and it is what makes the second factor a conditional probability rather than an overlap with the original state.

### 3. The geometry enters through one scalar product

The angle between the measurement directions appears only through $\vec u_y\cdot\vec u_x=\cos(\theta_2-\theta_1)$, which enters the pairing through the product $\vec u_y\vec u_x=-\vec u_y\cdot\vec u_x\,e_t+\vec u_y\times\vec u_x$; the Bloch-sphere geometry is thus encoded in the algebra of the quaternion product. The two factors use the same Hermitian form on $\mathbb B_\Psi$, read through the trace last.

### 4. The limits

Both formulations give the same limits:

| $\theta_1$ | $\theta_2$ | $p(+,+)$ | Reading |
| --- | --- | --- | --- |
| $0$ | $0$ | $1$ | $z$ twice gives the same result with certainty |
| $\pi/2$ | $0$ | $1/4$ | $x$ then $z$: the $z$ information is scrambled |
| $\pi/2$ | $\pi/2$ | $1/2$ | $x$ twice: first outcome $1/2$, second certain |
| $0$ | $\pi/2$ | $1/2$ | $z$ then $x$: first leaves the state unchanged |

The pattern is that a measurement along $\vec u$ destroys previous information about any non-parallel direction and preserves it for parallel directions. Not claimed: this is a worked exercise, not new physics — the two formulations are the same mathematics in different notation, $\mathbb B\cong M_2(\mathbb C)$, with $2\operatorname{Sc}(P_{\vec u_y}P_{\vec u_x})$ for rank-one projectors as the matrix reading.

## Five-Sentence Summary

1. Two successive measurements along directions at angles $\theta_1$ and $\theta_2$ have joint probability $\cos^{2}(\theta_1/2)\cos^{2}((\theta_2-\theta_1)/2)$.
2. Each factor is a Born probability, the second conditional on the first outcome.
3. In the biquaternion formulation each factor is a normalised Hermitian form of two idempotents, the second pairing the new state with the second outcome.
4. The angle enters only through the scalar product of the two unit quaternions.
5. The limits $1$, $1/4$, $1/2$, $1/2$ show that measurement destroys non-parallel spin information and preserves parallel information.

## One-Sentence Version

Successive spin measurements multiply two Hermitian-form probabilities, with the first measurement's idempotent replacing the initial state — the algebraic statement of state update.

## What This Simplification Omits

- The introduction's series framing; the full commentary; the three-exercise comparison table; the notation table and further reading.

Kept: the claim; the symbol list; both solutions with the conditional structure; the product computation; the scalar-product origin of the geometry; and the four limiting cases.
