# __Exercise: Quantum Channels and Dephasing in M+ (simplified)__

----> <a href="../articles_physics/exercise-quantum-channels-and-dephasing-in-m.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Six worked problems in $\mathbb{B}$ fix the channel formalism in place: dephasing is a Kraus sum scaling transverse coherence by $1-p$ while leaving populations fixed, its Choi matrix has spectrum $\{2-p,p,0,0\}$ so its minimal Kraus rank is two rather than three, the transpose is positive but not completely positive with Choi spectrum $\{1,1,1,-1\}$, amplitude damping is non-unital with a unique pure fixed state, composition multiplies Kraus ranks up to the qubit bound $4$, and dephasing contracts the Bloch ball and raises the entropy.

**Symbols:** $\tilde Ϛ_\Psi=\frac12(e_t+i\vec s_\Psi)$ a state with Bloch vector $\vec s_\Psi=(r_1,r_2,r_3)$; $\tilde\Pi_{\mathrm{id},1,2}(\vec u_x)=\frac12(e_t\pm i\vec u_x)$ the idempotents along $\vec u_x$; $\alpha=i\vec u_x$; $p\in[0,1]$ the dephasing strength; $\gamma\in[0,1]$ the damping parameter with $s=\sqrt{1-\gamma}$; $\tilde M_{\mathrm{kraus},l}$ Kraus operators; $J$ the Choi matrix with matrix units $E_{j\imath}$; $2\mathrm{Sc}(\cdot)$ the trace in the matrix model; $\log$ the natural logarithm, entropies in nats; $S$ the von Neumann entropy.

## The Load-Bearing Ideas

### 1. Dephasing is a trace-preserving Kraus sum

With $\alpha=i\vec u_x$, $\alpha^{2}=i^{2}\vec u_x^{2}=(-1)(-e_t)=e_t$ and $\alpha^{*}=-i\vec u_x^{*}=-i(-\vec u_x)=\alpha$, so $\alpha$ is Hermitian as the idempotent structure requires; the three operators $\tilde M_{\mathrm{kraus},0}=\sqrt{1-p}e_t$, $\tilde M_{\mathrm{kraus},1}=\sqrt p\,\tilde\Pi_{\mathrm{id},1}(\vec u_x)$, $\tilde M_{\mathrm{kraus},2}=\sqrt p\,\tilde\Pi_{\mathrm{id},2}(\vec u_x)$ satisfy $\tilde M_{\mathrm{kraus},0}^{*}\tilde M_{\mathrm{kraus},0}+\tilde M_{\mathrm{kraus},1}^{*}\tilde M_{\mathrm{kraus},1}+\tilde M_{\mathrm{kraus},2}^{*}\tilde M_{\mathrm{kraus},2}=(1-p)e_t+p(\tilde\Pi_{\mathrm{id},1}+\tilde\Pi_{\mathrm{id},2})=e_t$. On the general state the channel gives $\vec s_{\Psi,\mathrm{out}}=(1-p)\vec s_\Psi+p(\vec u_x\cdot\vec s_\Psi)\vec u_x$: the transverse coherence is scaled by $1-p$ and the populations are untouched.

### 2. The Choi matrix and the minimal rank two

Fixing $\vec u_x=\vec e_z$ by unitary equivalence and using $E_{00}=\frac12(e_t+i\vec e_z)$, $E_{11}=\frac12(e_t-i\vec e_z)$, $E_{01}=\frac12(i\vec e_x-\vec e_y)$, $E_{10}=\frac12(i\vec e_x+\vec e_y)$ with $2\mathrm{Sc}(E_{j\imath}E_{l n})=\delta_{\imath l}\delta_{jn}$, the channel acts as $\Xi(E_{00})=E_{00}$, $\Xi(E_{11})=E_{11}$, $\Xi(E_{01})=(1-p)E_{01}$, $\Xi(E_{10})=(1-p)E_{10}$, because $\tilde\Pi_{\mathrm{id},+}E_{01}\tilde\Pi_{\mathrm{id},+}=\tilde\Pi_{\mathrm{id},-}E_{01}\tilde\Pi_{\mathrm{id},-}=0$. The Choi matrix $J$ has the only nonzero block $\begin{pmatrix}1&1-p\\1-p&1\end{pmatrix}$ with eigenvalues $1\pm(1-p)$, so $\operatorname{spec}J=\{2-p,p,0,0\}$ and $J\succeq0$ for $0\le p\le2$, confirming complete positivity (the parent restricts to $0\le p\le1$, where the map is a convex mixture of the identity and the full-dephasing measurement channel). Hence the boxed rank statement: $\operatorname{rank}J=2$ for $0<p<2$, and rank $1$ at $p=0$ and $p=2$; the minimal Kraus rank is two, with $\tilde M_{\mathrm{kraus},0}=\sqrt{1-\frac p2}e_t$ and $\tilde M_{\mathrm{kraus},1}=\sqrt{\frac p2}i\vec u_x$. At $p=2$ the first operator vanishes and the pair collapses to the single $*$-unitary $i\vec u_x$, an endpoint outside the physical range. So the three-operator representation of Problem 1 is valid but not minimal: for $0<p<1$ its span is two-dimensional.

### 3. The transpose is positive but not completely positive

$\Xi_T(\tilde Q)=\tilde Q^{\mathsf T}$ acts on a state as $\frac12(e_t+i(r_1\vec e_x-r_2\vec e_y+r_3\vec e_z))$, because $\sigma_1$ and $\sigma_3$ are real while $\sigma_2$ is imaginary — the Bloch reflection $(r_1,r_2,r_3)\mapsto(r_1,-r_2,r_3)$, trace preserving and positive, an isometry of the ball onto itself. Transposition swaps the off-diagonal units, so $J_T=E_{00}\otimes E_{00}+E_{11}\otimes E_{11}+E_{01}\otimes E_{10}+E_{10}\otimes E_{01}$ is the swap operator, with $\operatorname{spec}J_T=\{1,1,1,-1\}$ — positive on the symmetric subspace and negative on the singlet direction. So the Choi matrix is not positive semidefinite and $\Xi_T$ is not completely positive; equivalently, transposing one qubit of a maximally entangled state can produce an operator with a negative eigenvalue. The conclusion is basis-independent, since transposes in two orthonormal bases differ by $*$-unitary conjugation.

### 4. Amplitude damping: Kraus operators, fixed state, purity

In the matrix representative the Kraus operators are $\begin{pmatrix}1&0\\0&\sqrt{1-\gamma}\end{pmatrix}$ and $\sqrt\gamma\lvert0\rangle\langle1\rvert$; with $s=\sqrt{1-\gamma}$, $\sigma_3=i\vec e_z$ and $\lvert0\rangle\langle1\rvert=\frac12(i\vec e_x-\vec e_y)$, these become the boxed $\tilde M_{\mathrm{kraus},0}=\frac{1+s}{2}e_t+i\frac{1-s}{2}\vec e_z\in\mathbb{B}_\Psi$ (Hermitian) and $\tilde M_{\mathrm{kraus},1}=\frac{\sqrt\gamma}{2}(i\vec e_x-\vec e_y)$ (not Hermitian). Trace preservation follows from $\tilde M_{\mathrm{kraus},0}^{*}\tilde M_{\mathrm{kraus},0}=\frac{1+s^{2}}{2}e_t+i\frac{1-s^{2}}{2}\vec e_z$ and $\tilde M_{\mathrm{kraus},1}^{*}\tilde M_{\mathrm{kraus},1}=\frac\gamma2(e_t-i\vec e_z)$, whose sum is $e_t$ since $1+s^{2}+\gamma=2$ and $1-s^{2}-\gamma=0$. Fixed states: setting $r_1=r_2=0$ and $z=\gamma+(1-\gamma)z$ gives $z=1$, so for every $\gamma>0$ the unique fixed state is the pure ground state $\tilde\Pi_{\mathrm{id},1}(\vec u_z)$; at $\gamma=0$ the channel is the identity. Non-unitality: $\Xi(\frac12e_t)=\frac12(e_t+i\gamma\vec e_z)\ne\frac12e_t$, the centre moving to $(0,0,\gamma)$ — the structural difference from dephasing. The excited state $(0,0,-1)$ maps to $(0,0,2\gamma-1)$: at $\gamma=\frac12$ to the maximally mixed state, at $\gamma=1$ to the ground state. Purity: $2\mathrm{Sc}(\tilde Ϛ_{\Psi,\mathrm{out}}^{2})=\frac12(1+(1-\gamma)(r_1^{2}+r_2^{2})+(\gamma+(1-\gamma)r_3)^{2})$, so for the maximally mixed input it rises from $\frac12$ to $\frac12(1+\gamma^{2})\ge\frac12$ — amplitude damping purifies the maximally mixed state by driving it toward the ground state.

### 5. Composition multiplies Kraus operators and grows the rank

If $\Xi_1$ has Kraus operators $\{A_n\}$ and $\Xi_2$ has $\{B_l\}$, then $\Xi_2(\Xi_1(\tilde Q))=\sum_{l,n}(B_lA_n)\tilde Q(B_lA_n)^{\dagger}$, so $\{B_lA_n\}$ is a Kraus set for the composite and the composite's rank is at most the product of the ranks. The Bloch map of dephasing is $D(\vec u_x,p)=(1-p)I+p\vec u_x\vec u_x^{\mathsf T}$; for parallel axes the projector identity collapses the composition to the boxed $D(\vec u_x,q)D(\vec u_x,p)=D(\vec u_x,p+q-pq)$, again a dephasing with $p_{\mathrm{out}}=p+q-pq$ and rank at most two. For orthogonal axes at full strength, $D(\vec e_x,1)D(\vec e_z,1)=\vec e_x(\vec e_x^{\mathsf T}\vec e_z)\vec e_z^{\mathsf T}=0$: the composite is the completely depolarizing channel $\tilde Ϛ_\Psi\mapsto\frac12e_t$, with boxed Choi matrix $J=\sum_\imath E_{\imath\imath}\otimes\frac12e_t=\frac12I_4$ of rank four — two rank-two channels producing a rank-four channel, saturating the qubit bound $4=2\times2$. For two distinct axes with $0<p,q<1$ the composite also saturates the bound.

### 6. Contraction of the ball and the rise of entropy

Decomposing $\vec s_\Psi=\vec s_{\Psi,\parallel}+\vec s_{\Psi,\perp}$ along $\vec u_x$ gives $\vec s_{\Psi,\mathrm{out}}=(1-p)\vec s_{\Psi,\perp}+\vec s_{\Psi,\parallel}$ and $\lvert\vec s_{\Psi,\mathrm{out}}\rvert^{2}=(1-p)^{2}s_\perp^{2}+s_\parallel^{2}\le\lvert\vec s_\Psi\rvert^{2}$, with equality only for $p=0$ or $s_\perp=0$. Hence the purity $2\mathrm{Sc}(\tilde Ϛ_\Psi^{2})=\frac12(1+\lvert\vec s_\Psi\rvert^{2})$ does not increase, and strictly decreases off-axis when $p>0$. With eigenvalues $\eta_\pm=\frac12(1\pm x)$, $x=\lvert\vec s_\Psi\rvert$, and $S(x)=-\frac{1+x}{2}\log\frac{1+x}{2}-\frac{1-x}{2}\log\frac{1-x}{2}$, the derivative $\frac{dS}{dx}=-\frac12(\log\frac{1+x}{2}+1)+\frac12(\log\frac{1-x}{2}+1)=\frac12\log\frac{1-x}{1+x}\le0$ for $0\le x<1$, so $S$ decreases in $x$ and $S(\tilde Ϛ_{\Psi,\mathrm{out}})\ge S(\tilde Ϛ_\Psi)$, with equality only for $p=0$ or an on-axis state; dephasing strictly raises the entropy of every off-axis state for every $0<p\le1$, consistent with unitality. Concrete case: the pure state $\tilde\Pi_{\mathrm{id},1}(\vec e_x)$ dephased along $\vec e_z$ with $p=\frac12$ gives $\vec s_{\Psi,\mathrm{out}}=(\frac12,0,0)$, eigenvalues $\frac34$ and $\frac14$, and boxed $S=-\frac34\log\frac34-\frac14\log\frac14=\frac34\log\frac43+\frac14\log4\approx0.562335$ nats, while the purity falls to $\frac12(1+\frac14)=\frac58=0.625$; at $p=1$ the vector collapses to the origin, the state is maximally mixed, and $S=\log2\approx0.693147$ nats, the entropy rising monotonically from $0$ to $\log2$ as $p$ runs from $0$ to $1$.

## What the Exercise Does Not Claim

The channel theory is the parent's, transcribed; the exercise proves no new theorem. The dephasing family is treated on the parent's physical range: the extension to $p$ up to $2$ is noted for the Choi spectrum but the endpoint $p=2$ lies outside it. The transpose map is not a channel; it is the standard example of positivity without complete positivity. Dephasing and damping are unital and non-unital respectively, and both are irreversible — neither is a reversible process.

## Five-Sentence Summary

1. Dephasing is trace-preserving with three Kraus operators and scales transverse coherence by $1-p$.
2. Its Choi spectrum is $\{2-p,p,0,0\}$, so the minimal rank is two, not three.
3. The transpose is positive but not completely positive, with Choi spectrum $\{1,1,1,-1\}$.
4. Amplitude damping has a unique pure fixed state, moves the centre, and purifies the maximally mixed state.
5. Composition multiplies Kraus operators, up to rank four for orthogonal full dephasings, and dephasing contracts the ball while raising the entropy.

## One-Sentence Version

The six problems establish dephasing as a rank-two unital channel, the transpose as positive but not completely positive, damping as its non-unital counterpart, and composition and contraction as the algebra of irreversibility.

## What This Simplification Omits

- The detailed matrix algebra of each solution; the verification that the rank conclusion is basis-independent; the notation table and further reading.

Kept: the claim; the symbol list; all six problems with their operators, spectra, ranks, fixed states and numerical values; the parent's range restriction; all conclusions.
