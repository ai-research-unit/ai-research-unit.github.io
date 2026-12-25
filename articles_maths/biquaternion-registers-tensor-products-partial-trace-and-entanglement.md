# __Biquaternion Registers: Tensor Products, Partial Trace and Entanglement__

## Introduction

Two biquaternion systems compose over the complex scalars, not as another biquaternion algebra. This article fixes the register algebra, the auxiliary module on which its matrix image acts, the four Bell idempotents and the sign condition that selects them, the partial trace, and the pure-state entanglement measures. States are elements of the Hermitian slice of the register algebra (in the single-factor algebra $\mathbb B_\Psi$ is also named the informational sector); module vectors are used only as auxiliary amplitude representatives. It is the algebraic source of the two-factor calculations used in the later articles on entropy inequalities, protocols and channels.

The convention is that of *Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts*. The complex tensor product is written
$$
\mathbb B^{\otimes_{\mathbb C}2}=\mathbb B\otimes_{\mathbb C}\mathbb B\cong M_4(\mathbb C),
$$
with complex dimension sixteen and real dimension thirty-two. The article *Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners* supplies the corner form of the reduction, and *The Three Forms on the Square* supplies the concurrence.

## The Register Algebra and Its Module

**Definition.** The $n$-fold complex tensor power of the biquaternion algebra is
$$
\mathbb B^{\otimes_{\mathbb C}n}
 =\underbrace{\mathbb B\otimes_{\mathbb C}\cdots\otimes_{\mathbb C}\mathbb B}_{n\ \text{factors}}
 \cong M_{2^n}(\mathbb C),
\qquad \dim_{\mathbb C}=4^n.
$$
It is the algebra of linear operators on the register module
$$
S^{\otimes n}=(\mathbb C^2)^{\otimes n}\cong\mathbb C^{2^n}.
$$
The algebra is simple, so it has no non-trivial two-sided ideal and no decomposition into sector summands. It is not a biquaternion algebra for $n\ge2$ because its degree is $2^n$, not $2$.

**The Hermitian slice of the register algebra.** On $\mathbb B^{\otimes_{\mathbb C}n}$ the total star has fixed space
$$
\bigl(\mathbb B^{\otimes_{\mathbb C}n}\bigr)_\Psi
 =\mathrm{Herm}\bigl(M_{2^n}(\mathbb C)\bigr),
$$
the Hermitian $2^n\times2^n$ matrices. Since $\mathbb B_\Psi=\mathrm{Herm}(M_2(\mathbb C))$, the real tensor power embeds in this fixed space, and the two real dimensions agree:
$$
\bigl(\mathbb B^{\otimes_{\mathbb C}n}\bigr)_\Psi
 =\mathbb B_\Psi^{\otimes_{\mathbb R}n},
\qquad
\dim_{\mathbb R}=4^n=\dim_{\mathbb R}\mathrm{Herm}\bigl(M_{2^n}(\mathbb C)\bigr).
$$
Thus the state space of $n$ registers is exactly the $n$-fold real tensor power of the single-factor Hermitian slice. The algebra $M_{2^n}(\mathbb C)$ is its complexification; it carries one global star and no per-factor sector label.

**The total and partial stars.** The **total star** is
$$
\sigma_{\mathrm{tot}}={}^{*}\otimes\cdots\otimes{}^{*}.
$$
It descends to the complex tensor product and is the Hermitian adjoint of the matrix model. A **partial star**, for example ${}^{*}\otimes\mathrm{id}\otimes\cdots\otimes\mathrm{id}$, does not descend: the quotient relation $i\otimes e_t-e_t\otimes i=0$ is sent to $-2i\otimes e_t\ne0$. Hence there is no per-factor sector label on the complex tensor product; only the global Hermitian/anti-Hermitian grading survives.

**Factors, subsystems and copy index.** The algebra tensor product $\mathbb B\otimes_{\mathbb C}\mathbb B\cong M_4(\mathbb C)$ acts on the register module $S\otimes_{\mathbb C}S\cong\mathbb C^4$; its two tensor factors are the two subsystems of the register. The phrase *copy index* names this factor label on the module, not a decomposition of $\mathbb B$ into two algebras and not a surviving central sector label. The complex quotient has no per-factor sector label; the real tensor product below has two summands carrying the central bit.

**What the sector product does not supply.** The tensor product here is a construction of the two **associative** algebras and of the two modules, not of the two Jordan algebras. The naive bilinear extension $(x\otimes y)\circ(x'\otimes y')=(x\circ x')\otimes(y\circ y')$ of the sector product fails the Jordan identity; the composite sector product is the symmetrisation of the tensor product of the envelopes, equal to the naive product plus $\tfrac12[x,x']\otimes\tfrac12[y,y']$, and the composite informational sector is the Hermitian slice $H_4(\mathbb C)$, not a tensor product of the two cones. The three objects — the naive tensor product of the sectors, the tensor product of the envelopes, and the Hermitian slice — are separated in [Jordan Algebras and Tensor Products](jordan-algebras-and-tensor-products.html), and the cone statement is in that article's §*Remark (the cone)*.

**The real tensor product and the central bit.** Over the real numbers,
$$
\mathbb B\otimes_{\mathbb R}\mathbb B\cong M_4(\mathbb C)\oplus M_4(\mathbb C).
$$
The central involution
$$
\mathsf J=i\otimes i
$$
satisfies $\mathsf J^2=e_t\otimes e_t$. Its idempotents
$$
u=\frac12(e_t\otimes e_t+\mathsf J),\qquad
v=\frac12(e_t\otimes e_t-\mathsf J)
$$
cut the real algebra into two summands. On the complex tensor product $\mathsf J=-e_t\otimes e_t$, because $i\otimes e_t=e_t\otimes i$ makes $i\otimes i=(i\otimes e_t)(e_t\otimes i)=i^2=-1$. Thus the complex quotient freezes the central bit at the value $-1$.

### The Qutrit Obstruction

The algebra $\mathbb B\cong M_2(\mathbb C)$ is simple and has a unique irreducible module, the two-dimensional complex module $S\cong\mathbb C^2$. Every finite-dimensional $\mathbb B$-module is a direct sum of copies of $S$, so its complex dimension is even. Hence no three-dimensional complex module exists: a qutrit cannot be the defining carrier of a single biquaternion algebra.

A three-level system can appear only inside a larger matrix algebra or as a subalgebra or projected sector of a tensor power, such as $\mathbb B\otimes_{\mathbb C}\mathbb B\cong M_4(\mathbb C)$, and not as a fundamental module of $\mathbb B$ itself. This is the finite-dimensional boundary of the framework, and it is why the finite-dimensional information theory of $\mathbb B$ is a two-level theory with multi-factor registers rather than a theory of arbitrary $d$-level carriers.

## Two-Factor States and Bell Idempotents

**Definition.** A **two-factor state** is an element $\tilde\rho\in(\mathbb B\otimes_{\mathbb C}\mathbb B)_\Psi=\mathbb B_\Psi\otimes_{\mathbb R}\mathbb B_\Psi$ that is positive and satisfies
$$
4\,\mathrm{Sc}(\tilde\rho)=1.
$$
The factor four is forced by the matrix model: the embedding of a single $\mathbb B$ has the scalar convention $2\,\mathrm{Sc}$, and on the tensor square the scalar convention is $4\,\mathrm{Sc}$, which is the trace of the named $M_4(\mathbb C)$ matrix image.

**Definition.** For a sign triple $\epsilon=(\epsilon_1,\epsilon_2,\epsilon_3)\in\{\pm1\}^3$, put
$$
\widetilde\Pi_{\mathrm{id},\epsilon}
 =\frac14\bigl(e_t\otimes e_t
 +\epsilon_1\vec e_x\otimes\vec e_x
 +\epsilon_2\vec e_y\otimes\vec e_y
 +\epsilon_3\vec e_z\otimes\vec e_z\bigr).
$$

**Theorem (sign condition).** The element $\widetilde\Pi_{\mathrm{id},\epsilon}$ is a state if and only if
$$
\epsilon_1\epsilon_2\epsilon_3=+1.
$$
In that case it is a rank-one Hermitian idempotent with spectrum $(1,0,0,0)$. If the product is $-1$, its spectrum is $(-1/2,1/2,1/2,1/2)$ and it is not positive.

*Proof.* The three elements $A_k=\vec e_k\otimes\vec e_k$ commute pairwise and satisfy
$$
A_k^2=e_t\otimes e_t,\qquad A_xA_y=A_z,\qquad A_yA_z=A_x,\qquad A_zA_x=A_y.
$$
On a common eigenvector with eigenvalues $(s_1,s_2,s_3)\in\{\pm1\}^3$, one has $s_1s_2s_3=1$. Writing $t_k=\epsilon_ks_k$, also $t_1t_2t_3=\epsilon_1\epsilon_2\epsilon_3$. The eigenvalue of $\widetilde\Pi_{\mathrm{id},\epsilon}$ is
$$
\frac14\bigl(1+t_1+t_2+t_3\bigr).
$$
If $\epsilon_1\epsilon_2\epsilon_3=+1$, the four possible $(t_1,t_2,t_3)$ are $(1,1,1)$ and the three permutations of $(1,-1,-1)$; the four eigenvalues are $1,0,0,0$. If $\epsilon_1\epsilon_2\epsilon_3=-1$, they are the three permutations of $(-1,1,1)$ and $(-1,-1,-1)$; the eigenvalues are $-1/2,1/2,1/2,1/2$.

**Corollary (the four Bell idempotents).** The four positive sign triples
$$
(+,+,+),\quad (+,-,-),\quad (-,+,-),\quad (-,-,+)
$$
give four mutually orthogonal rank-one Hermitian idempotents summing to $e_t\otimes e_t$. They form a complete orthogonal idempotent basis of $\mathbb B\otimes_{\mathbb C}\mathbb B$.

**Their partial traces.** With the partial trace over the second factor denoted $\operatorname{tr}_B$,
$$
\operatorname{tr}_B\bigl(\widetilde\Pi_{\mathrm{id},\epsilon}\bigr)
 =\frac12 e_t
$$
for every $\epsilon$. Indeed only the term $e_t\otimes e_t$ survives the partial trace, because the scalar convention $2\,\mathrm{Sc}(\vec e_k)=0$; hence $\frac14\cdot 2e_t=\frac12e_t$.

**Sign blindness.** All four Bell idempotents reduce to the same maximally mixed single-factor state $e_t/2$. The sign $\epsilon$ lives entirely in the correlated terms and is invisible to the partial trace.

## Partial Trace and Its Conventions

**Definition.** For $\tilde Q\in\mathbb B\otimes\mathbb B$, write
$$
\tilde Q=\sum_{\mu,\nu\in\{t,x,y,z\}}\tilde Q_{\mu\nu}\,e_\mu\otimes e_\nu.
$$
The **partial trace over the second factor** is the linear map
$$
\operatorname{tr}_B:\mathbb B\otimes\mathbb B\longrightarrow\mathbb B,
\qquad
\operatorname{tr}_B(\tilde Q)
 =\sum_\mu\Bigl(\sum_\nu \tilde Q_{\mu\nu}\,2\,\mathrm{Sc}(e_\nu)\Bigr)e_\mu
 =2\sum_\mu \tilde Q_{\mu t}\,e_\mu,
$$
where at the element level the second factor is tested by $2\,\mathrm{Sc}$, with $2\,\mathrm{Sc}(e_t)=2$. Equivalently,
$$
\operatorname{tr}_B=(\mathrm{id}\otimes 2\,\mathrm{Sc})\circ(\text{embedding}).
$$
For a product $A\otimes B$,
$$
\operatorname{tr}_B(A\otimes B)=A\,2\,\mathrm{Sc}(B).
$$
The partial trace over $A$ is defined symmetrically.

**Proposition (reduction of a state).** If $\tilde\rho$ is a two-factor state, then $\tilde\rho_A=\operatorname{tr}_B\tilde\rho$ is a single-factor state:
$$
\tilde\rho_A\ge0,\qquad 2\,\mathrm{Sc}(\tilde\rho_A)=1.
$$

*Proof.* Complete positivity of the partial trace follows from its Kraus form; applying it to the rank-one idempotents of a complete family shows positivity. The normalization is
$$
2\,\mathrm{Sc}(\tilde\rho_A)=4\,\mathrm{Sc}(\tilde\rho)=1.
$$

**Corner form.** Let $\{\widetilde\Pi_{\mathrm{id},k}\}$ and $\{\widetilde\Pi_{\mathrm{id},l}\}$ be complete rank-one idempotent families on the two factors, and let $\{\widetilde E_{km}\}$ and $\{\widetilde F_{ln}\}$ be the corresponding corner matrix units, with
$\widetilde\Pi_{\mathrm{id},k}\widetilde E_{km}\widetilde\Pi_{\mathrm{id},m}=\widetilde E_{km}$ and $\widetilde\Pi_{\mathrm{id},l}\widetilde F_{ln}\widetilde\Pi_{\mathrm{id},n}=\widetilde F_{ln}$. Expand
$$
\tilde\rho=\sum_{k,m,l,n}\rho_{kl,mn}\,\widetilde E_{km}\otimes\widetilde F_{ln}.
$$
The reduction sums the diagonal corner coefficients in the second index and forgets that index:
$$
\operatorname{tr}_B(\tilde\rho)=\sum_{k,m}\Bigl(\sum_l\rho_{kl,ml}\Bigr)\,\widetilde E_{km}.
$$
Equivalently, the pinch $\sum_l(e_t\otimes\widetilde\Pi_{\mathrm{id},l})\tilde\rho(e_t\otimes\widetilde\Pi_{\mathrm{id},l})$ retains the diagonal second-index corners on the tensor square; applying $2\,\mathrm{Sc}$ to the second factor then gives the reduction in the first factor. This is the finite-dimensional form of *Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners*.

## Pure States, Concurrence and Entanglement Entropy

Let a pure state of the register be a rank-one Hermitian idempotent $\tilde\rho_{AB}$ in the two-factor Hermitian slice. In the declared computational matrix display, represent it by a coefficient matrix $c=(c_{ab})$ of unit Frobenius norm; the idempotent and its reductions depend only on the associated rank-one element, not on the phase of an amplitude representative.

**Definition.** The **concurrence** of the pure two-factor state is
$$
C=2\,|\det c|.
$$
It satisfies $0\le C\le1$. The state is a product state exactly when $C=0$, and it is maximally entangled exactly when $C=1$.

**Theorem (reduced spectrum from the concurrence).** The two eigenvalues of $\tilde\rho_A$ are
$$
\lambda_\pm=\frac{1\pm\sqrt{1-C^2}}{2},
$$
and
$$
S(\tilde\rho_A)=h_{\mathrm{nat}}\!\left(\frac{1+\sqrt{1-C^2}}{2}\right).
$$
The same formula holds for $\tilde\rho_B$.

*Proof.* The reduced density matrices have the same nonzero eigenvalues, and the two eigenvalues sum to $1$ with product $\det\tilde\rho_A=|\det c|^2=C^2/4$. Thus $\lambda_\pm$ are the roots of $\lambda^2-\lambda+C^2/4=0$, giving the display.

**Proposition (entanglement is correlation).** For a pure two-factor state $\tilde\rho_{AB}$,
$$
S(\tilde\rho_A)=S(\tilde\rho_B)=\frac12 I(A:B),
\qquad
S(\tilde\rho_{AB})=0.
$$
The mutual information is therefore twice the entropic entanglement.

*Proof.* The total state is pure, so $S(AB)=0$; hence $I(A:B)=S(A)+S(B)=2S(A)$.

## Worked Checks

1. **Bell idempotent.** For $\widetilde\Pi_{\mathrm{id},\epsilon}$ with $\epsilon_1\epsilon_2\epsilon_3=1$, the coefficient matrix in the computational basis is unitary up to scale, so $|\det c|=1/2$ and $C=1$. The reductions are $e_t/2$, with $S(\tilde\rho_A)=\ln2$ nats. Hence $S(AB)=0$, $I(A:B)=2\ln2$ nats, and $S(A|B)=-\ln2$ nats.
2. **Product state.** The rank-one idempotent with $c=\operatorname{diag}(1,0)$ has $\det c=0$, $C=0$, and reduction $\tilde\rho_A=\widetilde\Pi_{\mathrm{id},++}$ of entropy $S(\tilde\rho_A)=0$.
3. **Family with $c=\operatorname{diag}(\cos\theta,\sin\theta)$.** Here $C=2|\sin\theta\cos\theta|=|\sin2\theta|$. The reduced state has eigenvalues $\cos^2\theta$ and $\sin^2\theta$, and
   $$
   S(\tilde\rho_A)=h_{\mathrm{nat}}(\cos^2\theta).
   $$
   At $\theta=\pi/4$ this is $\ln2$ and $C=1$; at $\theta=0$ it is $0$ and $C=0$.
4. **A diagonal sign check.** At $\epsilon=(+,+,+)$ the idempotent $\widetilde\Pi_{\mathrm{id},\epsilon}$ has the maximally correlated coefficient matrix of determinant magnitude $1/2$. At $\epsilon=(+,-,-)$ it is the orthogonal partner, and at $(-,+,-)$ and $(-,-,+)$ are the other two Bell idempotents. At $(+,-,+)$, whose product is $-1$, the same display has spectrum $(-1/2,1/2,1/2,1/2)$ and is not a state.

## Further Reading

- [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html). The algebra, the stars, the corners and the central involution.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The reduction and its blindness.
- [The Three Forms on the Square](the-three-forms-on-the-square-of-two-qubits.html). Concurrence and the alternating form.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). Entropy and relative entropy for the reductions.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The inequalities that use the mutual information defined here.
- [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). The general finite-dimensional upstream.
