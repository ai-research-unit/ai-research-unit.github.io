# __Quaternion Finite Element Methods for Electromagnetic Problems__

----> <a href="../articles_physics_simplified/quaternion-finite-element-methods-for-electromagnetic-problems_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

The finite element method discretises a variational form on a mesh: the stiffness and mass matrices assemble from the element matrices, and the eigenvalue problem $K\digamma_{\mathrm{tst}}=\eta M\digamma_{\mathrm{tst}}$ converges as $O(\ell_{\mathrm{e}}^2)$ for linear elements. For a quaternion-valued unknown (four real components) the bilinear form is componentwise: the assembled system is four copies of the real system (or one quaternion matrix with quaternion entries, whose entries are $4\times4$ real blocks of the form $a\,I+\vec b\cdot$). This article states the element matrices, the assembly, the quaternion-valued reading and the verified convergence numbers.

The arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*; the variational calculus is the standard finite element literature (further reading).

## The Element and the Assembly

**Definition.** On an interval of length $\ell_{\mathrm{e}}$ with linear elements the **stiffness** and **mass** matrices are

$$
K_e=\frac{1}{\ell_{\mathrm{e}}}\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad M_e=\frac{\ell_{\mathrm{e}}}{6}\begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$

**Proposition (the 1D Dirichlet eigenvalues).** On $[0,1]$ with $n$ elements and $\digamma_{\mathrm{tst}}(0)=\digamma_{\mathrm{tst}}(1)=0$, the smallest eigenvalue $\eta_1(n)$ satisfies $\eta_1(n)\to\pi^2$ with the error $O(\ell_{\mathrm{e}}^2)$.

*Proof.* The assembled $K$ is the standard second-difference matrix scaled by $1/\ell_{\mathrm{e}}$; the generalised eigenproblem $(K-\eta M)\digamma_{\mathrm{tst}}=0$ with the $3$-point recurrence $\digamma_{\mathrm{tst},i+1}-2\digamma_{\mathrm{tst},i}+\digamma_{\mathrm{tst},i-1}=-\eta \ell_{\mathrm{e}}^2(\digamma_{\mathrm{tst},i+1}+4\digamma_{\mathrm{tst},i}+\digamma_{\mathrm{tst},i-1})/6$; the exact discrete eigenvalue is $\eta_1=\frac{6(1-\cos(\pi \ell_{\mathrm{e}}))}{\ell_{\mathrm{e}}^2(2+\cos(\pi \ell_{\mathrm{e}}))}$, whose expansion is $\pi^2(1+O(\ell_{\mathrm{e}}^2))$.

**The numbers.** $n=1$ element: $\eta=12$; $n=2$: $12.000$ (1 interior node); $n=4$: $10.384$; $n=8$: $10.000$; $n=16$: $9.901$; exact $\pi^2=9.8696$. Errors: $2.130$ ($n=2$), $0.514$ ($n=4$), $0.130$ ($n=8$), $0.031$ ($n=16$): **ratio $4.0$ per halving, i.e. $O(\ell_{\mathrm{e}}^2)$.** The 1-element value $12$ on $[0,1]$ is the $\ell_{\mathrm{e}}=1$ case of the same formula.

## The Quaternion-Valued Reading

**Proposition (componentwise assembly).** The energy $\int|\nabla\digamma_{\mathrm{tst}}|^2$ of a quaternion-valued $\digamma_{\mathrm{tst}}$ is the sum over the four components, so the assembled quaternion matrix $K_{\mathbb H}$ has entries $K_{ij}\in\mathbb H$ whose real matrix is the $4\times4$ block representation of $K_{ij}$; the quaternion system is four real systems with the same matrix and the same eigenvalues, each multiplicity $4$. **The quaternion carrier makes the four components one object; the discretisation's spectrum is four identical copies.**

**The reduced carrier.** With quaternion multiplication replaced by the reduced-biquaternion product, the matrix acts by the commutative product: the system splits into two complex systems ($\breve Q_\pm$) with the complex mass and stiffness, and the zero divisors $\breve Q_\pm=0$ on the idempotent lines make the system's matrix singular at those directions. **The guard: the assembled $K$ remains invertible iff the mesh is non-degenerate; the zero divisors concern the solution's representation, not the stiffness.**

## The Arithmetic

Per element: $K_e$ and $M_e$ are $2\times2$ (4 entries, $2$ distinct values); the assembly $O(n)$; the quaternion-valued assembly multiplies by the $4\times4$ block cost ($16$ real multiplications per entry against $1$ for the real case, or the block $16$ reals stored). The eigenproblem: the banded matrix with bandwidth $1$; the linear solve $O(n)$ per step of the inverse iteration; the $n$ count: for $n=16$ interior nodes $15$: the tridiagonal solve $O(n)$.

## What the Article Does Not Claim

It does not claim the quaternion formulation converges faster (four identical copies); it does not claim the reduced carrier gives a new discretisation; it does not claim the zero divisors are absent in the assembly (they are on the representation); the numbers are the 1D linear-element ones.

## Summary

With $K_e=\frac{1}{\ell_{\mathrm{e}}}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ and $M_e=\frac{\ell_{\mathrm{e}}}{6}\begin{pmatrix}2&1\\1&2\end{pmatrix}$ on $[0,1]$, the first Dirichlet eigenvalue is $12$ ($n=1,2$), $10.384$ ($n=4$), $10.000$ ($n=8$), $9.901$ ($n=16$) against $\pi^2=9.8696$, errors $2.130$, $0.514$, $0.130$, $0.031$ ($O(\ell_{\mathrm{e}}^2)$, ratio $4$ per halving). The quaternion-valued assembly is four identical copies; the reduced carrier splits into two complex systems with the idempotent-line zero divisors.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $K_e$, $M_e$ | Element stiffness and mass |
| $\ell_{\mathrm{e}}$ | The element length |
| $\eta_1$ | The first Dirichlet eigenvalue |
| $K_{\mathbb H}$ | The quaternion-valued assembled matrix |

## Further Reading

- The standard finite element literature (the 1D eigenvalue convergence and the element matrices).
- *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
