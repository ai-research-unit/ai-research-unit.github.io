# __The Element and the Conjugations in the Material Sector (simplified)__

----> <a href="../articles_physics/the-element-and-the-conjugations-in-the-material-sector.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The material slice is $\mathbb{B}_\Phi=\{\tilde Q:\tilde Q^{*}=-\tilde Q\}=\{ip_0e_t+\vec p\}$, with $p_0\in\mathbb{R}$ and $\vec p\in\mathbb{R}^{3}$, of real dimension four. All four conjugations preserve the slice and act faithfully as the four sign patterns of the scalar and vector blocks; only the origin is fixed by all four. The slice is closed under the commutator but not under the product, and contains no non-zero idempotent and no non-zero square-zero element.

**Symbols:** $\mathbb{B}_\Phi$ the anti-Hermitian slice; $\tilde P_\Phi=ip_0e_t+\vec p$; $\bar{\cdot}$, ${}^{\natural}$, ${}^{*}$ the coefficient, quaternion and Hermitian conjugations; $N=-p_0^{2}+\lvert\vec p\rvert^{2}$.

## The Load-Bearing Ideas

### 1. The slice and its blocks

Anti-Hermiticity says the scalar coefficient is purely imaginary and the vector coefficients are real:

$$
\mathbb{B}_\Phi=A_2\oplus B_1,\qquad A_2=i\mathbb{R}e_t,\quad B_1=\mathbb{R}^{3},\quad \dim_{\mathbb{R}}=4.
$$

Multiplication by $i$ exchanges the sectors, $i\mathbb{B}_\Phi=\mathbb{B}_\Psi$ and $\mathbb{B}_\Phi\cap\mathbb{B}_\Psi=\{0\}$: the slice is a real form of a complex algebra.

### 2. The four maps

| map | on $ip_0e_t+\vec p$ | fixed set | dim |
| --- | --- | --- | ---: |
| $\mathrm{id}$ | $ip_0e_t+\vec p$ | whole slice | 4 |
| ${}^{\natural}$ | $ip_0e_t-\vec p$ | $i\mathbb{R}e_t$ | 1 |
| $\bar{\cdot}$ | $-ip_0e_t+\vec p$ | $\mathbb{R}^{3}$ | 3 |
| ${}^{*}$ | $-\tilde P_\Phi$ | $\{0\}$ | 0 |

They are distinct and act as the independent sign changes $(+,+),(+,-),(-,+),(-,-)$ of the two blocks; the orbit of a generic element has four points. The line $\mathbb{R}e_t$ fixed by the full algebra meets the material slice only at the origin.

### 3. The two ledgers

The scalar ledger is $2\,\mathrm{Sc}(\tilde P_\Phi)=2ip_0$, additive and purely imaginary. The norm is

$$
N(\tilde P_\Phi)=-p_0^{2}+\lvert\vec p\rvert^{2},
$$

real, multiplicative and Lorentzian: $N(ie_t)=-1$, $N(\vec e_x)=+1$. In the $2\times2$ image the element is $i(p_0I_2-\vec p\cdot\vec\sigma)$, with trace $2ip_0$ and determinant $N$.

### 4. The product leaves the slice

For two material elements

$$
\tilde P_\Phi\tilde P'_\Phi=-(p_0q_0+\vec p\cdot\vec q)+i(p_0\vec q+q_0\vec p)+\vec p\times\vec q .
$$

The symmetric part is Hermitian and the commutator anti-Hermitian:

$$
\tfrac12\{\tilde P_\Phi,\tilde P'_\Phi\}\in\mathbb{B}_\Psi,\qquad
\tfrac12[\tilde P_\Phi,\tilde P'_\Phi]=\vec p\times\vec q\in\mathbb{R}^{3}.
$$

So $\mathbb{B}_\Phi$ is a Lie algebra, not a subalgebra: derived algebra $\mathbb{R}^{3}$, centre $i\mathbb{R}e_t$. It contains no non-zero idempotent (since ${}^{*}=-\mathrm{id}$) and no non-zero square-zero element (since $\lvert\vec p\rvert^{2}$ is definite). The N-null cone of the slice does carry scaled idempotents, $2ip_0\tilde\Pi_{\mathrm{id}}(\vec n)$ with $\tilde\Pi_{\mathrm{id}}\in\mathbb B_\Psi$: purely imaginary multiples of Hermitian projections, not projections; and the spectral projectors of a material element are Hermitian, hence borrowed from $\mathbb B_\Psi$.

### 5. Why this slice

Only the two Hermitian four-dimensional subspaces carry an indefinite norm: $N$ has signature $(3,1)$ on $\mathbb{B}_\Phi$ and $(1,3)$ on $\mathbb{B}_\Psi$, while the quaternion halves have $(4,0)$ and $(0,4)$. An interval needs the indefinite reading.

## What This Simplification Omits

The source table, the orbit-size count, the verification of the sign table and the parallel tables on $\mathbb{B}_\Psi$ are in the [full article](../articles_physics/the-element-and-the-conjugations-in-the-material-sector.html).
