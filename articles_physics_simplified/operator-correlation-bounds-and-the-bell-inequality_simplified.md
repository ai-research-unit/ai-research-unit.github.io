# __Operator Correlation Bounds and the Bell Inequality (simplified)__

----> <a href="../articles_physics/operator-correlation-bounds-and-the-bell-inequality.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For the CHSH operator $S=A_0\otimes(B_0+B_1)+A_1\otimes(B_0-B_1)$, a state on a commutative unital $C^*$-algebra gives $\lvert\omega(S)\rvert\le2$, while arbitrary self-adjoint unitaries $A_i,B_j$ satisfy $\lVert S\rVert\le2\sqrt2$; both bounds are attained, the second by Pauli matrices on a two-qubit maximally entangled vector, and the same operator proof applies to bounded functions of canonical position and momentum.

## Symbols

- $H_A,H_B$: complex Hilbert spaces (finite-dimensional or not); $B(H_A),B(H_B)$: bounded operators; $I$: identity.
- $\omega$: state on $B(H_A\otimes H_B)$, linear with $\omega(I)=1$ and $\omega(X^*X)\ge0$; $\omega(A\otimes B)$ is the correlation.
- $A_0,A_1\in B(H_A)$, $B_0,B_1\in B(H_B)$: self-adjoint operators, initially contractions ($\|A_i\|\le1$, $\|B_j\|\le1$), then self-adjoint unitaries ($A_i^2=I$, $B_j^2=I$).
- $S=A_0\otimes(B_0+B_1)+A_1\otimes(B_0-B_1)$: the CHSH operator.
- $\sigma_x,\sigma_y,\sigma_z$: Pauli matrices; $Q_k,P_k$: position and momentum operators on $L^2(\mathbb R^2)$.

## The Load-Bearing Ideas

### 1. The CHSH expression and the commutative bound

For self-adjoint contractions $A_0,A_1$ on $H_A$ and $B_0,B_1$ on $H_B$, the CHSH value in a state $\omega$ is $\omega(S)$ with

$$
S=A_0\otimes(B_0+B_1)+A_1\otimes(B_0-B_1)\in B(H_A\otimes H_B).
$$

**Theorem (commutative bound).** If the four operators lie in a commutative unital $C^*$-algebra, then

$$
\lvert\omega\bigl(A_0(B_0+B_1)+A_1(B_0-B_1)\bigr)\rvert\le2.
$$

By the Gelfand representation it suffices to check real numbers $a_0,a_1,b_0,b_1\in[-1,1]$. For fixed $b_0,b_1$,

$$
\lvert a_0(b_0+b_1)+a_1(b_0-b_1)\rvert
\le\lvert b_0+b_1\rvert+\lvert b_0-b_1\rvert
=2\max\{\lvert b_0\rvert,\lvert b_1\rvert\}\le2,
$$

using $\lvert x+y\rvert+\lvert x-y\rvert=2\max\{\lvert x\rvert,\lvert y\rvert\}$; integration preserves the inequality. The bound is attained at $a_0=b_0=1$, $a_1=b_1=1$: the expression is $2+0=2$.

### 2. The operator bound

**Theorem (Tsirelson).** Let $A_0,A_1\in B(H_A)$ and $B_0,B_1\in B(H_B)$ be self-adjoint unitaries. Then

$$
\|S\|\le2\sqrt2,
$$

and consequently $\lvert\omega(S)\rvert\le2\sqrt2$ for every state $\omega$.

Put $C=B_0+B_1$ and $D=B_0-B_1$. Then

$$
C^2+D^2=2(B_0^2+B_1^2)=4I_{H_B},
$$

and $CD=B_1B_0-B_0B_1=-[B_0,B_1]$, $DC=[B_0,B_1]$. Using $A_i^2=I_{H_A}$ and $A_i=A_i^*$,

$$
S^2=I_{H_A}\otimes(C^2+D^2)-[A_0,A_1]\otimes[B_0,B_1]
=4I_{H_A}\otimes I_{H_B}-[A_0,A_1]\otimes[B_0,B_1].
$$

For self-adjoint contractions the commutator norm is at most $2$:
$\|[A_0,A_1]\|\le\|A_0A_1\|+\|A_1A_0\|\le2$, and similarly for $B$. Since the tensor-product norm satisfies $\|X\otimes Y\|=\|X\|\|Y\|$,

$$
\|S^2\|\le4+\|[A_0,A_1]\|\,\|[B_0,B_1]\|\le4+2\cdot2=8.
$$

Because $S$ is self-adjoint, $\|S\|^2=\|S^*S\|=\|S^2\|\le8$, hence $\|S\|\le2\sqrt2$, and $\lvert\omega(S)\rvert\le\|S\|$.

In finite dimension the same bound $\|S\|\le2\sqrt2$ holds for self-adjoint contractions: the maximum of the convex function $A_0\mapsto\|S(A_0)\|$ over the compact convex set of self-adjoint contractions is attained at an extreme point, which is a self-adjoint unitary; the same argument applies to $A_1,B_0,B_1$ in turn.

### 3. Attainment of $2\sqrt2$

Let $H_A=H_B=\mathbb C^2$ and $\Phi=(\lvert00\rangle+\lvert11\rangle)/\sqrt2$. Take

$$
A_0=\sigma_z,\qquad A_1=\sigma_x,\qquad
B_0=\frac{\sigma_z+\sigma_x}{\sqrt2},\qquad
B_1=\frac{\sigma_z-\sigma_x}{\sqrt2}.
$$

For real symmetric $2\times2$ matrices, $\langle\Phi,A\otimes B\Phi\rangle=\frac12\operatorname{tr}(AB)$, so the four correlations are

$$
\langle A_0\otimes B_0\rangle=\frac1{\sqrt2},\qquad
\langle A_0\otimes B_1\rangle=\frac1{\sqrt2},
$$

$$
\langle A_1\otimes B_0\rangle=\frac1{\sqrt2},\qquad
\langle A_1\otimes B_1\rangle=-\frac1{\sqrt2},
$$

and therefore

$$
\omega(S)=\frac1{\sqrt2}+\frac1{\sqrt2}+\frac1{\sqrt2}-\left(-\frac1{\sqrt2}\right)
=\frac4{\sqrt2}=2\sqrt2.
$$

### 4. Continuous-variable operators and dimension independence

The operator bound used no finite-dimensional assumption. It applies to bounded self-adjoint unitaries on any Hilbert space, including $H=L^2(\mathbb R^2)$ with position and momentum operators

$$
(Q_kf)(x)=x_kf(x),\qquad (P_kf)(x)=-i\frac{\partial f}{\partial x_k},
$$

which satisfy $[Q_k,P_\ell]=i\delta_{k\ell}I$ on their common domain. These operators are unbounded, so the theorem does not apply to them directly, but for a bounded Borel function $f:\mathbb R\to[-1,1]$ the spectral theorem gives a self-adjoint contraction $f(Q_k)$ or $f(P_k)$, and if $\lvert f\rvert=1$ almost everywhere with respect to the spectral measure it is a self-adjoint unitary. Thus the continuous-variable dichotomic CHSH expression is the same operator $S$ built from bounded self-adjoint unitaries in the algebra generated by the canonical pair and evaluated in a state on the tensor product. The bound $2\sqrt2$ is an upper bound for dichotomic observables (two outcomes); it is not a bound for arbitrary many-outcome continuous-variable Bell functionals. The proof uses only $A_i^2=B_j^2=I$, the $C^*$-identity and the tensor-product norm, so it holds for finite matrices, bounded operators on separable Hilbert spaces, and bounded functions of the canonical pair.

## Five-Sentence Summary

1. For the CHSH operator $S=A_0\otimes(B_0+B_1)+A_1\otimes(B_0-B_1)$, a state on a commutative unital $C^*$-algebra gives $\lvert\omega(S)\rvert\le2$, attained at the pointwise values $a_0=b_0=a_1=b_1=1$.
2. For self-adjoint unitaries on arbitrary Hilbert spaces, $\|S\|\le2\sqrt2$, because $S^2=4I-[A_0,A_1]\otimes[B_0,B_1]$ and each commutator has norm at most $2$.
3. In finite dimension the same bound holds for self-adjoint contractions by an extreme-point reduction to self-adjoint unitaries.
4. The bound $2\sqrt2$ is attained by the Pauli matrices $A_0=\sigma_z$, $A_1=\sigma_x$, $B_0=(\sigma_z+\sigma_x)/\sqrt2$, $B_1=(\sigma_z-\sigma_x)/\sqrt2$ on the two-qubit vector $\Phi=(\lvert00\rangle+\lvert11\rangle)/\sqrt2$.
5. The proof is dimension-independent and applies to bounded functions of the canonical pair on $L^2(\mathbb R^2)$; no physical interpretation, model of an experiment or hidden-variable theory is assumed.

## One-Sentence Version

The CHSH operator obeys the commutative bound $2$ and the dimension-independent operator bound $2\sqrt2$, both attained, with the second proof applying unchanged to bounded functions of continuous-variable canonical operators.

## What This Simplification Omits

- The introductory framing of the article as an operator-algebra exercise and its statement that no physical interpretation, model of an experiment or hidden-variable theory is assumed; the detailed Gelfand-representation argument; the extreme-point argument details for contractions; the calculation of $\langle\Phi,A\otimes B\Phi\rangle$ for real symmetric matrices; the discussion of many-outcome continuous-variable Bell functionals; the summary of notation and further reading. Kept: both bounds with their displayed proofs, the attainment example and all four correlation values, the Pauli values, the continuous-variable qualification and the dimension-independence statement.
