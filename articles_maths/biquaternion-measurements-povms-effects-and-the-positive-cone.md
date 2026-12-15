# __Biquaternion Measurements: POVMs, Effects and the Positive Cone__

## Introduction

A measurement on a biquaternion state is fixed by a finite family of **effects** in the Hermitian slice $\mathbb B_\Psi$, with the Born probability given by the trace pairing. This article defines effects and POVMs, proves the rank obstruction for sharp measurements in $\mathbb B\cong M_2(\mathbb C)$, constructs the Naimark dilation with an ancilla of dimension equal to the number of outcomes, and records the associated measurement channels and instruments.

The element-level scalar convention is $2\,\mathrm{Sc}$ (the matrix trace belongs to the named matrix image, not to an element on its own), and the positive cone is $C=\{Q\in\mathbb B_\Psi:Q\ge0\}$, as in *Biquaternion Information Theory: States, Entropy and Relative Entropy*. An element $E\in\mathbb B_\Psi$ satisfies $0\le E\le e_t$ exactly when both $E$ and $e_t-E$ lie in $C$.

## Effects and POVMs

**Definition.** An **effect** is an element $E\in\mathbb B_\Psi$ with
$$
0\le E\le e_t.
$$
For a state $\tilde\rho$, the **Born probability** of the effect is
$$
p_E(\tilde\rho)=2\,\mathrm{Sc}(E\tilde\rho).
$$

**Proposition.** For every state $\tilde\rho$ and every effect $E$,
$$
0\le p_E(\tilde\rho)\le1.
$$

*Proof.* Both $E$ and $e_t-E$ are positive, so $2\,\mathrm{Sc}(E\tilde\rho)\ge0$ and $2\,\mathrm{Sc}((e_t-E)\tilde\rho)=2\,\mathrm{Sc}(\tilde\rho)-2\,\mathrm{Sc}(E\tilde\rho)=1-p_E(\tilde\rho)\ge0$.

**Definition.** A finite **POVM** is a finite family $\{E_i\}_{i=1}^m\subset\mathbb B_\Psi$ such that
$$
E_i\ge0\quad(1\le i\le m),\qquad \sum_{i=1}^{m}E_i=e_t.
$$
The outcome probabilities of the POVM on $\tilde\rho$ are
$$
p_i(\tilde\rho)=2\,\mathrm{Sc}(E_i\tilde\rho).
$$

**Proposition.** The probabilities satisfy $p_i\ge0$ and $\sum_ip_i=1$.

*Proof.* Positivity is the previous proposition. Summation gives
$$
\sum_i p_i(\tilde\rho)=2\,\mathrm{Sc}\!\left(\Bigl(\sum_iE_i\Bigr)\tilde\rho\right)
 =2\,\mathrm{Sc}(\tilde\rho)=1.
$$

## Sharp Measurements and the Rank Obstruction

**Definition.** A POVM is **sharp** or **projective** if its effects are mutually orthogonal projections:
$$
E_i^2=E_i,\qquad E_iE_j=0\quad(i\ne j),\qquad \sum_iE_i=e_t.
$$
In that case the $E_i$ are called the spectral projections of the measurement.

**Theorem (rank obstruction).** In $\mathbb B\cong M_2(\mathbb C)$ a sharp measurement has at most two nonzero outcomes. More precisely, if $E_1,\dots,E_m$ are nonzero mutually orthogonal projections summing to $e_t$, then
$$
m\le2.
$$

*Proof.* In the declared matrix display $\mathbb B\cong M_2(\mathbb C)$ the matrix rank is additive for orthogonal projections: if $E_iE_j=0$ and $E_i^2=E_i$, then $\operatorname{rank}E_i+\operatorname{rank}E_j=\operatorname{rank}(E_i+E_j)$. Summing,
$$
\sum_{i=1}^m\operatorname{rank}E_i=\operatorname{rank}(e_t)=2.
$$
Each nonzero projection has rank at least one, so $m\le2$.

**Corollary.** There is no sharp three-outcome measurement in the single-qubit biquaternion algebra. A three-outcome POVM exists, but it is necessarily unsharp. This is a dimension obstruction, not a statement about the positive cone.

**Example (Peirce-basis projective measurement).** Let $\widetilde\Pi_{\mathrm{id},+},\widetilde\Pi_{\mathrm{id},-}$ be the two orthogonal rank-one Hermitian idempotents of a Peirce basis, for instance
$$
\widetilde\Pi_{\mathrm{id},\pm}=\frac12\bigl(e_t\pm i\vec e_z\bigr).
$$
Then $\{\widetilde\Pi_{\mathrm{id},+},\widetilde\Pi_{\mathrm{id},-}\}$ is a sharp measurement. On a state $\tilde\rho=\frac12(e_t+i\vec r\cdot\mathbf e)$,
$$
p_+(\tilde\rho)=\frac{1+r_z}{2},\qquad p_-(\tilde\rho)=\frac{1-r_z}{2}.
$$
Indeed $2\mathrm{Sc}(\widetilde\Pi_{\mathrm{id},\pm}\tilde\rho)=(1\pm r_z)/2$.

## Naimark Dilation

**Theorem.** Let $\{E_i\}_{i=1}^m$ be a finite POVM on $\mathbb B_\Psi$ with $E_i\ge0$ and $\sum_iE_i=e_t$. Choose a basis $(g_i)$ of the ancilla space $\mathbb C^m$ and define
$$
V:S\longrightarrow S\otimes\mathbb C^m,
\qquad
V\psi=\sum_{i=1}^m E_i^{1/2}\psi\otimes g_i,
$$
where $E_i^{1/2}$ is the positive square root in $\mathbb B_\Psi$ and $S=\mathbb C^2$ is only the underlying module. Then:

1. $V$ is an isometry;
2. the orthogonal elements $P_i=e_t\otimes E^{\mathrm{(anc)}}_{ii}$ of the dilated matrix algebra $\mathbb B\otimes M_m(\mathbb C)$ form a sharp measurement;
3. for every state $\tilde\rho$,
$$
V^*P_iV=E_i,
\qquad
\operatorname{tr}_{S\otimes\mathbb C^m}\bigl(V\tilde\rho V^*P_i\bigr)=2\,\mathrm{Sc}(E_i\tilde\rho).
$$

*Proof.* With $\langle g_i,g_j\rangle=\delta_{ij}$,
$$
V^*V=\sum_{i,j}E_i^{1/2}E_j^{1/2}\,\langle g_i,g_j\rangle
 =\sum_iE_i=e_t,
$$
so $V$ is an isometry. The $P_i$ are pairwise orthogonal idempotents in the declared matrix display of the dilated algebra and sum to $e_t\otimes I_m$. Pulling them back,
$$
V^*P_iV=\sum_{j,k}E_j^{1/2}E_k^{1/2}\,\delta_{ji}\delta_{ik}
 =E_i^{1/2}E_i^{1/2}=E_i.
$$
The trace identity follows by inserting $V^*V=e_t$ on the module $S$.

**Dimension of the dilation.** The ancilla has dimension $m$, and the dilated algebra is
$$
\mathbb B\otimes M_m(\mathbb C)\cong M_{2m}(\mathbb C).
$$
For $m=2$ this is $\mathbb B\otimes\mathbb B\cong M_4(\mathbb C)$. For $m=3$ it is $M_6(\mathbb C)=\mathbb B\otimes M_3(\mathbb C)$, not a tensor power of $\mathbb B$; a finite direct sum is not the Naimark dilation. If $m=2^{k-1}$, the dilated algebra is the tensor power $\mathbb B^{\otimes k}=(M_2(\mathbb C))^{\otimes k}$ after grouping factors.

**Example (trine POVM).** In the plane spanned by $\vec e_x,\vec e_y$ take three unit vectors
$$
\vec n_1=(1,0,0),\quad
\vec n_2=\left(-\frac12,\frac{\sqrt3}{2},0\right),\quad
\vec n_3=\left(-\frac12,-\frac{\sqrt3}{2},0\right),
$$
which satisfy $\sum_k\vec n_k=0$. Put
$$
E_k=\frac13\bigl(e_t+i\vec n_k\cdot\mathbf e\bigr).
$$
Each $E_k$ is positive because its spectral values are $2/3$ and $0$, and
$$
\sum_{k=1}^3E_k=\frac13\cdot3e_t=e_t.
$$
Thus $\{E_1,E_2,E_3\}$ is a three-outcome POVM. It is not projective: $E_k^2\ne E_k$ because the spectral values are $0$ and $2/3$. Its Naimark dilation lives in $\mathbb B\otimes M_3(\mathbb C)\cong M_6(\mathbb C)$.

For the state $\tilde\rho=\frac12(e_t+i\vec r\cdot\mathbf e)$ with $\vec r$ along $\vec e_z$, all three probabilities are $1/3$: since $\vec n_k\cdot\vec r=0$,
$$
p_k(\tilde\rho)=\frac13(1+\vec n_k\cdot\vec r)=\frac13.
$$
This is the explicit check that three unsharp outcomes exist while a sharp three-outcome measurement does not.

## Measurement Channels and Instruments

**Definition.** Let $\{E_i\}$ be a POVM. Its **Lüders channel** is
$$
\mathcal M(\tilde Q)=\sum_i E_i^{1/2}\tilde QE_i^{1/2}.
$$
It is a channel: each term is completely positive, and
$$
\sum_iE_i^{1/2}\bigl(E_i^{1/2}\bigr)^*=\sum_iE_i=e_t,
$$
so the trace is preserved. It is unital exactly when all the effects commute with $e_t$ and $\sum_iE_i^2=e_t$, which for a projective measurement means $\sum_iE_i=e_t$ and each $E_i^2=E_i$. The last condition says that a projective measurement's Lüders channel is the pinching onto the measured projectors.

**Definition.** A **quantum instrument** is a finite family $\{\mathcal I_i\}$ of completely positive maps $\mathbb B\to\mathbb B$ such that
$$
\sum_i\mathcal I_i
$$
is trace preserving. Its associated POVM is $E_i=\mathcal I_i^*(e_t)$, where $\mathcal I_i^*$ is the adjoint with respect to $2\,\mathrm{Sc}(\tilde Q\tilde R)$. The **outcome-conditioned state** after outcome $i$ is
$$
\tilde\rho_i=\frac{\mathcal I_i(\tilde\rho)}{p_i(\tilde\rho)},
\qquad
p_i(\tilde\rho)=2\,\mathrm{Sc}\bigl(E_i\tilde\rho\bigr),
$$
whenever the denominator is nonzero.

The Lüders instrument is $\mathcal I_i(\tilde Q)=E_i^{1/2}\tilde QE_i^{1/2}$; its POVM is $E_i$. More general instruments differ by the post-measurement operation applied after outcome $i$.

**Proposition.** The probability of an outcome computed from an instrument equals the Born probability of its POVM effect:
$$
2\,\mathrm{Sc}\bigl(\mathcal I_i(\tilde\rho)\bigr)=2\,\mathrm{Sc}\bigl(E_i\tilde\rho\bigr).
$$

*Proof.* By the defining adjoint relation,
$$
2\,\mathrm{Sc}(\mathcal I_i(\tilde\rho))=2\,\mathrm{Sc}\bigl(\mathcal I_i^* (e_t)\,\tilde\rho\bigr)=2\,\mathrm{Sc}(E_i\tilde\rho).
$$

## The Effect Structure

Effects are partially ordered by $E\le F$ iff $F-E$ is positive. They form the [0,1] interval of the ordered vector space $\mathbb B_\Psi$. The **orthogonality** relation is $E\perp F$ when $E+F\le e_t$ and $EF=FE=0$. For projections this is the usual orthogonality. A POVM that is commutative, $E_iE_j=E_jE_i$ for all $i,j$, generates a commutative subalgebra and hence a classical Boolean outcome algebra. A general POVM is noncommutative and its effects form an orthomodular effect algebra rather than a Boolean algebra. The finite effect structure is treated in *Effect Algebras and Orthomodular Lattices*; here only the finite POVM formulas are used.

## Summary

| object | definition | key property |
| --- | --- | --- |
| effect | $0\le E\le e_t$ | $0\le2\,\mathrm{Sc}(E\tilde\rho)\le1$ |
| POVM | $E_i\ge0$, $\sum_iE_i=e_t$ | probabilities sum to $1$ |
| sharp measurement | orthogonal projections summing to $e_t$ | at most $2$ outcomes in $\mathbb B$ |
| Naimark dilation | $V\psi=\sum_iE_i^{1/2}\psi\otimes g_i$ | dilated algebra $\mathbb B\otimes M_m(\mathbb C)$ |
| Lüders channel | $\mathcal M(\tilde Q)=\sum_iE_i^{1/2}\tilde QE_i^{1/2}$ | CPTP |
| instrument | CP maps summing to TP | POVM $E_i=\mathcal I_i^*(e_t)$ |

## Further Reading

- [Biquaternion Information Theory: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The trace pairing and the state cone.
- [The Biquaternion Algebra as a JB-Algebra](the-biquaternion-algebra-as-a-jb-algebra.html). Positive cone, projections and the spectral resolution.
- [Effect Algebras and Orthomodular Lattices](effect-algebras-and-orthomodular-lattices.html). The abstract effect structure.
- [Completely Positive Maps of a Hermitian Algebra with Hermitian Adjoint](completely-positive-maps-of-a-hermitian-algebra-with-hermitian-adjoint.html). Instruments and CP maps in general.
- [POVMs and the Positive Cone in Biquaternionic Form](../articles_physics/povms-and-the-positive-cone-in-biquaternionic-form.html). Effects, POVMs and the positive cone in the physical adaptation.
- [Contextuality and the Kochen–Specker Theorem in Biquaternionic Form](../articles_physics/contextuality-and-the-kochen-specker-theorem-in-biquaternionic-form.html). Contexts, value assignments and the two-qubit Mermin–Peres square.
- [Mutually Unbiased Bases and the Biquaternion Algebra](../articles_physics/mutually-unbiased-bases-and-the-biquaternion-algebra.html). The three qubit MUBs and the two-qubit tensor-product obstruction.
