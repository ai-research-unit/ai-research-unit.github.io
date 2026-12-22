# __The Promotion of the Traceless-Yukawa Case (simplified)__

----> <a href="../articles_physics/the-promotion-of-the-traceless-yukawa-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The promotion is the parent's at every step — the mode expansions, the gauge-fixed action, the fifteen ghosts, the Fock space — because none of those steps is built from a Yukawa row. The deletion touches exactly one object, the fermion two-point function, where one mass structure replaces two.

## The Load-Bearing Ideas

### 1. What the promotion is built from

| step | built from | changed |
|---|---|---|
| mode expansions | rows $1$, $2$, $3$ | no |
| gauge fixing | fifteen connections need a slice | no |
| Faddeev–Popov determinant | the gauge variation of the slice | no |
| ghosts | the adjoint, fifteen | no |
| Fock space | the free parts | no |

The Yukawa block is an interaction: it does not enter the promotion except in the two-point sector.

### 2. The one change

$$
S_{F}^{-1}(p)=i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}p_{\imath}+y\,\Xi_{0}
\quad\text{instead of}\quad
i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}p_{\imath}+y\,\Xi+y'\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1 .
$$

With one structure there is nothing to mix: the mass eigenvalues are the eigenvalues of $y\Xi_{0}$, which on $D$ are $-3yv$ and $+yv$ three times.

### 3. The projector's properties pass to the propagator

Tracelessness and invariance under $\Xi\to\Xi+\mathbb 1$ are properties of $\Xi_{0}$, so they hold for the mass term of the propagator at every momentum.

### 4. What does not change

The ghost count is fifteen; the Fock-space grading is the parent's; at $\Xi=0$ the fermions are massless in both theories. No step of the promotion contains $y'$.

### The propagator, in one line

$S_{F}(p)=(-i\sum_{\imath} p_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+y\Xi_{0})/(p^{2}+\mathbb M^{2})$ with $\mathbb M=y\Xi_{0}$; diagonal in flavour it is a sum of four free propagators, one at $3|y|v$ and three at $|y|v$. The residues are positive because $\mathbb M$ is Hermitian, and $t$ appears nowhere.

## At a Glance

| object | the parent | the case |
|---|---|---|
| ghosts | $15$ | $15$ |
| mass structures in $S_{F}^{-1}$ | $2$ | $1$ |
| mass term | $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$ | $y\Xi_{0}$ |
| mass at $\Xi=0$ | $0$ | $0$ |
| trace of the mass term | $4\bigl(y/4+y'\bigr)\operatorname{tr}\Xi$ | $0$ |

The promotion is otherwise untouched, and the article says so rather than re-deriving the parent's steps.
