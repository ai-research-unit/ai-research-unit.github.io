# __Exercise: The CHSH Inequality and Tsirelson's Bound (simplified)__

----> <a href="../articles_physics/exercise-the-chsh-inequality-and-tsirelsons-bound.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The CHSH combination of two-qubit correlations obeys $\lvert S\rvert\le2$ in every local hidden-variable model, reaches $\lvert S\rvert=2\sqrt2$ on every Bell state for an optimal choice of directions, and cannot exceed $2\sqrt2$ for any state — an identity about one Hermitian element $\mathcal S$ of $\mathbb{B}_\Psi\otimes\mathbb{B}_\Psi$ whose square is $4(e_t\otimes e_t+(\vec a_1\times\vec a_2)\otimes(\vec b_1\times\vec b_2))$.

**Symbols:** $\vec a_1,\vec a_2$ Alice's unit directions and $\vec b_1,\vec b_2$ Bob's, with components $a_{1j},b_{1j}$; $A(\vec a_1)=\vec a_1\cdot\boldsymbol\sigma$ and $B(\vec b_1)=\vec b_1\cdot\boldsymbol\sigma$ the single-qubit observables; $\boldsymbol\sigma_1=\boldsymbol\sigma\otimes I$, $\boldsymbol\sigma_2=I\otimes\boldsymbol\sigma$; $E$ the correlation; $S$ the CHSH combination; $\epsilon=(\epsilon_1,\epsilon_2,\epsilon_3)$ the Bell sign pattern with $\epsilon_1\epsilon_2\epsilon_3=+1$; $T=-\mathrm{diag}(\epsilon)$ the correlation matrix; $\tilde\Pi_{\mathrm{id},\epsilon}$ the Bell idempotent; $H_{ab}=(i\vec a_1)\otimes(i\vec b_1)$; $\mathcal S$ the CHSH element; $c=\vec b_1\cdot\vec b_2$; $u=\vec a_1\times\vec a_2$, $v=\vec b_1\times\vec b_2$.

## The Load-Bearing Ideas

### 1. The classical bound

Each measurement returns $\pm1$, so in a local hidden-variable model one of $\lvert B_1-B_2\rvert$, $\lvert B_1+B_2\rvert$ vanishes and $\lvert S\rvert\le2$. The bound is attained by deterministic local models.

### 2. The quantum correlators of the four Bell states

The parent exercise gives $E(\vec a_1,\vec b_1)=-\sum_j\epsilon_ja_{1j}b_{1j}=\vec a_1^{T}T\vec b_1$ with $T=-\mathrm{diag}(\epsilon)$; only the singlet has $T=-I$ and hence $E=-\vec a_1\cdot\vec b_1$, while the other three have one diagonal entry of the opposite sign. Substituting, $S_\epsilon=-\sum_j\epsilon_j(a_{1j}b_{1j}-a_{1j}b_{2j}+a_{2j}b_{1j}+a_{2j}b_{2j})$, and for the singlet $S_{\mathrm{sp}^-}=-\vec a_1\cdot(\vec b_1-\vec b_2)-\vec a_2\cdot(\vec b_1+\vec b_2)$.

### 3. The optimal configuration gives $2\sqrt2$ for every Bell state

With Bob's directions fixed, each term is maximized independently, giving $\max S_{\mathrm{sp}^-}=\lvert\vec b_1-\vec b_2\rvert+\lvert\vec b_1+\vec b_2\rvert=\sqrt2(\sqrt{1-c}+\sqrt{1+c})$ with $c=\vec b_1\cdot\vec b_2$, which is largest at $c=0$ — orthogonal Bob directions — with value $2\sqrt2$; realized by $\vec a_1=\vec u_x$, $\vec a_2=\vec u_z$, $\vec b_1=(\vec u_x+\vec u_z)/\sqrt2$, $\vec b_2=(-\vec u_x+\vec u_z)/\sqrt2$, which gives $S_{\mathrm{sp}^-}=-2\sqrt2$, and $+2\sqrt2$ on reversing the signs of $\vec a_1,\vec a_2$. The other three Bell states lie in the same local $*$-unitary orbit as the singlet, so the value transfers; explicitly, $\vec a_1=\vec u_j$, $\vec a_2=\vec u_\imath$, $\vec b_1=(\vec u_j+\vec u_\imath)/\sqrt2$, $\vec b_2=(-\vec u_j+\vec u_\imath)/\sqrt2$ gives $S_\epsilon=\sqrt2(T_{jj}+T_{\imath\imath})=-\sqrt2(\epsilon_j+\epsilon_\imath)=\mp2\sqrt2$, so $\lvert S_\epsilon\rvert=2\sqrt2$.

### 4. Tsirelson's bound is one operator identity

Grouping $S=A_1\otimes(B_1-B_2)+A_2\otimes(B_1+B_2)$ and squaring, with $A_1^{2}=A_2^{2}=I$, $(B_1-B_2)^{2}=2I-\{B_1,B_2\}$ and $(B_1+B_2)^{2}=2I+\{B_1,B_2\}$ summing to $4I\otimes I$, the cross terms collapsing to $[A_1,A_2]\otimes[B_1,B_2]$, gives the exact identity $S^{2}=4I\otimes I+[A_1,A_2]\otimes[B_1,B_2]$. With $[A_1,A_2]=2i(u\cdot\boldsymbol\sigma)$ and $[B_1,B_2]=2i(v\cdot\boldsymbol\sigma)$, $S^{2}=4I\otimes I-4(u\cdot\boldsymbol\sigma)\otimes(v\cdot\boldsymbol\sigma)$, whose eigenvalues are $4(1\mp\lvert u\rvert\lvert v\rvert)$; since $\lvert u\rvert=\lvert\sin\theta_{a_1a_2}\rvert\le1$ and $\lvert v\rvert\le1$, $\lVert S\rVert\le2\sqrt2$, and any state's expectation is a convex combination of eigenvalues, so $\lvert S\rvert\le2\sqrt2$ — Tsirelson's bound (Cirel'son, 1980), saturated by the Bell states.

### 5. The biquaternion form, and the gap in the framework's own norm

The CHSH combination is the single Hermitian element $\mathcal S=(i\vec a_1)\otimes(i\vec b_1)-(i\vec a_1)\otimes(i\vec b_2)+(i\vec a_2)\otimes(i\vec b_1)+(i\vec a_2)\otimes(i\vec b_2)\in\mathbb{B}_\Psi\otimes\mathbb{B}_\Psi$, with $S=4\mathrm{Sc}(\tilde\Pi_{\mathrm{id},\epsilon}\mathcal S)$, so every statement about $S$ is one about $\mathcal S$; $\mathcal S$ also collects as $-\vec a_1\otimes(\vec b_1-\vec b_2)-\vec a_2\otimes(\vec b_1+\vec b_2)$. Its square is $\mathcal S^{2}=4(e_t\otimes e_t+(\vec a_1\times\vec a_2)\otimes(\vec b_1\times\vec b_2))$ — the identity plus one cross term — and under the isomorphism a pure quaternion $u$ maps to $-i(u\cdot\boldsymbol\sigma)$, so the image has eigenvalues $4(1\mp\lvert u\rvert\lvert v\rvert)$ and the largest eigenvalue of the image of $\mathcal S$ is $2\sqrt{1+\lvert u\rvert\lvert v\rvert}\le2\sqrt2$. The joint probabilities are readings of the same form, $p_\epsilon(\pm,\pm\mid\vec a_1,\vec b_1)=4\mathrm{Sc}(\tilde\Pi_{\mathrm{id},\epsilon}(\tilde\Pi_{\mathrm{id}}(\pm\vec a_1)\otimes\tilde\Pi_{\mathrm{id}}(\pm\vec b_1)))$, giving $p(+,+)=p(-,-)=\frac14(1+E)$ and $p(+,-)=p(-,+)=\frac14(1-E)$, so $S$ is a signed sum of them. But the bound comes from the spectral norm of the matrix image: the framework's own Euclidean form gives $4\mathrm{Sc}(\mathcal S^{2})=16+0=16$, a Frobenius norm of $4$ for every configuration, hence the Cauchy–Schwarz bound $\lvert S\rvert\le4$ on the Born pairing — the trivial no-signaling bound, not $2\sqrt2$, because the Euclidean form does not distinguish the singlet's alignment of the four settings.

### 6. The three bounds

| Bound | Value of $\lvert S\rvert$ | Assumption |
| --- | --- | --- |
| Classical (CHSH) | $2$ | pre-existing local outcomes, shared hidden variable |
| Quantum (Tsirelson) | $2\sqrt2$ | states in $\mathbb{B}_\Psi\otimes\mathbb{B}_\Psi$, observables with spectrum $\{\pm1\}$ |
| No-signaling (algebraic) | $4$ | each $E\in[-1,1]$, marginals well defined |

The no-signaling value $4$ is attained by the Popescu–Rohrlich box with $E=+1,-1,+1,+1$, giving $S=1-(-1)+1+1=4$, whose single-party outcomes are unbiased; quantum physics permits $2\sqrt2$ and forbids $4$.

## What the Article Does Not Claim

The framework reproduces both bounds; it does not explain why nature stops at $2\sqrt2$ — the derivation is the standard operator-norm argument translated into the algebra. The sharp bound is obtained only after the identification $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$, by the spectral norm of that matrix algebra, not from the framework's own positive-definite quadratic form. No Bell idempotent or parent result is re-derived here; the exercise applies them.

## Five-Sentence Summary

1. Local hidden variables give $\lvert S\rvert\le2$, attained by deterministic models.
2. The Bell-state correlators give $S_\epsilon$ with sign pattern $\epsilon$, the singlet having the rotationally invariant $-\vec a_1\cdot\vec b_1$.
3. Orthogonal Bob directions maximize the singlet case at $2\sqrt2$, and local $*$-unitary equivalence transfers the value to all four Bell states.
4. Squaring the Bell operator gives $S^{2}=4I+[A_1,A_2]\otimes[B_1,B_2]$, whose spectrum caps $\lvert S\rvert$ at $2\sqrt2$ for every state.
5. In the algebra $\mathcal S^{2}=4(e_t\otimes e_t+(\vec a_1\times\vec a_2)\otimes(\vec b_1\times\vec b_2))$, but the framework's Euclidean norm yields only the trivial bound $\lvert S\rvert\le4$.

## One-Sentence Version

CHSH rises from the classical $2$ to Tsirelson's $2\sqrt2$ for all Bell states and no further, an operator identity whose biquaternion transcription exposes that the framework's own Euclidean norm gives only the trivial bound $4$.

## What This Simplification Omits

- The step-by-step derivation of the joint probabilities and the further problems; the summary of notation and further reading.

Kept: the claim; the symbol list; the classical bound; the four correlators and $S_\epsilon$; the optimal configuration with both explicit direction sets; Tsirelson's proof in full; the CHSH element, its square, the probability reading and the Frobenius-norm gap with its numbers; the three-bounds table with the Popescu–Rohrlich value; all three disclaimers.
