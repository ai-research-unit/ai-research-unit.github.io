# __Quaternion Finite Element Methods for Electromagnetic Problems (simplified)__

----> <a href="../articles_physics/quaternion-finite-element-methods-for-electromagnetic-problems.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->


**Claim.** With $K_e=\frac{1}{\ell_{\mathrm{e}}}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$, $M_e=\frac{\ell_{\mathrm{e}}}{6}\begin{pmatrix}2&1\\1&2\end{pmatrix}$ on $[0,1]$ the first Dirichlet eigenvalue is $12$, $10.384$, $10.000$, $9.901$ for $n=2,4,8,16$ against $\pi^2=9.8696$ (errors $2.130,0.514,0.130,0.031$, $O(\ell_{\mathrm{e}}^2)$); the quaternion assembly is four identical copies; the reduced carrier splits into two complex systems.

**Symbols:** $K_e$, $M_e$ element matrices; $\ell_{\mathrm{e}}$ element length; $\eta_1$ first eigenvalue; $K_{\mathbb H}$ the quaternion-valued matrix.

## The Load-Bearing Ideas

### 1. The element matrices

$K_e=\frac{1}{\ell_{\mathrm{e}}}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$, $M_e=\frac{\ell_{\mathrm{e}}}{6}\begin{pmatrix}2&1\\1&2\end{pmatrix}$.

### 2. The convergence numbers

$\eta_1=12$ ($n=1$: $\ell_{\mathrm{e}}=1$; $n=2$: one interior node), $10.384$ ($n=4$), $10.000$ ($n=8$), $9.901$ ($n=16$); exact $\pi^2=9.8696$; errors $2.130$, $0.514$, $0.130$, $0.031$: ratio $4$ per halving, $O(\ell_{\mathrm{e}}^2)$.

### 3. The quaternion reading

The energy is the sum of the four components: $K_{\mathbb H}$ is four identical real systems; the reduced carrier splits into two complex systems with the idempotent-line zero divisors (guard: the mesh, not the algebra).

### 4. The arithmetic

Per element $2\times2$ matrices, assembly $O(n)$; quaternion-valued entries cost $16$ real multiplications per entry; the tridiagonal solve is $O(n)$.

## What the Article Does Not Claim

It does not claim faster convergence (four copies), nor a new discretisation in the reduced carrier, nor that the zero divisors are absent (they are in the representation).

## Five-Sentence Summary

1. The 1D linear elements give $K_e=\frac{1}{\ell_{\mathrm{e}}}[[1,-1],[-1,1]]$ and $M_e=\frac{\ell_{\mathrm{e}}}{6}[[2,1],[1,2]]$.
2. On $[0,1]$ the first Dirichlet eigenvalue is $12,10.384,10.000,9.901$ for $n=2,4,8,16$.
3. Against $\pi^2=9.8696$ the errors are $2.130,0.514,0.130,0.031$, ratio $4$ per halving ($O(\ell_{\mathrm{e}}^2)$).
4. The quaternion-valued assembly is four identical copies of the real system.
5. The reduced carrier splits into two complex systems with the idempotent-line zero divisors.

## One-Sentence Version

The 1D linear-element eigenvalue is $12,10.384,10.000,9.901$ ($n=2,4,8,16$) against $\pi^2=9.8696$ ($O(\ell_{\mathrm{e}}^2)$), the quaternion assembly is four copies, the reduced carrier two complex systems.

## What This Simplification Omits

- The proof of the discrete eigenvalue formula; the notation table; the further reading; the arithmetic discussion.

Kept: the claim; the symbols; the element matrices; the numbers; the quaternion reading; the arithmetic.
