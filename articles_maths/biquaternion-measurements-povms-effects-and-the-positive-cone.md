# __Biquaternion Measurements: POVMs, Effects and the Positive Cone__

## Introduction

A measurement on a biquaternion state is fixed by a finite family of **effects** in the Hermitian slice $\mathbb B_\Psi$, with the Born probability given by the trace pairing. This article defines effects and POVMs, proves the rank obstruction for sharp measurements in $\mathbb B\cong M_2(\mathbb C)$, constructs the Naimark dilation with an ancilla of dimension equal to the number of outcomes, and records the associated measurement channels and instruments.

The element-level scalar convention is $2\,\mathrm{Sc}$ (the matrix trace is the trace of the named matrix image, and an element is read in $\mathrm{Sc}$ on its own), and the positive cone is $C=\{\tilde Q\in\mathbb B_\Psi:\tilde Q\ge0\}$, as in *Informational Theory on Biquaternions: States, Entropy and Relative Entropy*. An element $E\in\mathbb B_\Psi$ satisfies $0\le E\le e_t$ exactly when both $E$ and $e_t-E$ lie in $C$. The Hermitian slice $\mathbb B_\Psi$ is also named the **informational sector**; the definition is in *Informational Theory on Biquaternions: States, Entropy and Relative Entropy*.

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

**Corollary.** There is no sharp three-outcome measurement in the single-factor biquaternion algebra. A three-outcome POVM exists, but it is necessarily unsharp. This is a dimension obstruction, not a statement about the positive cone.

**Example (Peirce-basis projective measurement).** Let $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ be the two orthogonal rank-one Hermitian idempotents of a Peirce basis, for instance
$$
\tilde\Pi_{\mathrm{id},++}=\frac12\bigl(e_t+ i\vec e_z\bigr).
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\frac12\bigl(e_t- i\vec e_z\bigr).
$$
Then $\{\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}\}$ is a sharp measurement. On a state $\tilde\rho=\frac12(e_t+i\vec r\cdot\mathbf e)$,
$$
p_+(\tilde\rho)=\frac{1+r_z}{2},\qquad p_-(\tilde\rho)=\frac{1-r_z}{2}.
$$
Indeed $2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde\rho)=(1+ r_z)/2,\quad 2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}\tilde\rho)=(1- r_z)/2$.

## Naimark Dilation

**Theorem.** Let $\{E_i\}_{i=1}^m$ be a finite POVM on $\mathbb B_\Psi$ with $E_i\ge0$ and $\sum_iE_i=e_t$. Choose a basis $(g_i)$ of the ancilla space $\mathbb C^m$ and define
$$
V:S\longrightarrow S\otimes\mathbb C^m,
\qquad
V\psi=\sum_{i=1}^m E_i^{1/2}\psi\otimes g_i,
$$
where $E_i^{1/2}$ is the positive square root in $\mathbb B_\Psi$ and $S=\mathbb C^2$ is only the underlying module. Then:

1. $V$ is an isometry;
2. the orthogonal elements $P_i=e_t\otimes|g_i\rangle\langle g_i|$ of the dilated matrix algebra $\mathbb B\otimes M_m(\mathbb C)$ form a sharp measurement;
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
so the trace is preserved. It is unital for every POVM, since
$$
\mathcal M(e_t)=\sum_i E_i^{1/2}e_tE_i^{1/2}=\sum_iE_i=e_t.
$$
When the measurement is projective, $E_i^{1/2}=E_i$ and the Lüders channel is the pinching onto the measured projectors, $\mathcal M(\tilde Q)=\sum_iE_i\tilde QE_i$.

**Definition.** An **instrument** is a finite family $\{\mathcal I_i\}$ of completely positive maps $\mathbb B\to\mathbb B$ such that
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

## The Polar Form of a Kraus Operator

**Proposition (polar form).** For every $\tilde M\in\mathbb B$ there are a positive Hermitian factor $\tilde M_H$ and a partial isometry $\tilde M_0$ such that
$$
\tilde M=\tilde M_H\tilde M_0,\qquad
\tilde M_H=\sqrt{\tilde M\tilde M^*},\qquad
\tilde M_0=\tilde M_H^{+}\tilde M,
$$
where $\tilde M_H^{+}$ is the Moore–Penrose inverse. The factor $\tilde M_H$ is the **strength** and $\tilde M_0$ the **backaction**. For an effect written as $\tilde E=\tilde M^*\tilde M$,
$$
\tilde E=\tilde M_0^*\tilde M_H^2\tilde M_0.
$$
This is the generalized polar decomposition of the biquaternion algebra; existence, uniqueness and the projection conditions are proved in *The Polar Decomposition of a Biquaternion* and *The Cartan Hermitian Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion*.

The Born probability sees only the effect, hence the squares of the strengths. The post-measurement state sees the backaction as well: two amplitudes with the same singular values but different $\tilde M_0$ have the same probability and different aftermath. For a one-Kraus trace-preserving channel $\tilde M^*\tilde M=e_t$, one has $\tilde M\tilde M^*=e_t$ and $\tilde M_H=e_t$, so $\tilde M$ is $*$-unitary. A sharp rank-one outcome has a rank-one amplitude on the null cone, with $\tilde M=\tilde Q_{\mathrm{id}}$ and $\tilde M_H=\tilde M_0=\tilde Q_{\mathrm{id}}$. The reversibility of a channel is its Kraus rank, not the strength or backaction of any single term; a sum of scalar strengths with unitary backactions can still be irreversible.

## Contextuality and the Kochen–Specker Obstruction

A **context** is a maximal set of pairwise commuting Hermitian elements, together with its joint spectral resolution. A **noncontextual value assignment** is a map $v$ on the Hermitian elements such that
$$
v(e_t)=1,\qquad
v(\tilde A+\tilde B)=v(\tilde A)+v(\tilde B),\qquad
v(\tilde A\tilde B)=v(\tilde A)v(\tilde B)
$$
whenever $\tilde A,\tilde B$ commute, and $v(\tilde Q_{\mathrm{id}})\in\{0,1\}$ on idempotents.

In $\mathbb B\cong M_2(\mathbb C)$ the defining module has complex dimension two, and the obstruction is empty. A rank-one idempotent has a unique orthogonal complement, so the rank-one idempotents split into orthogonal pairs; choosing one member of each pair with value $1$ and the other with value $0$ gives a consistent noncontextual assignment.

The smallest arena for the obstruction inside the biquaternion framework is the two-factor algebra $\mathbb B\otimes_{\mathbb C}\mathbb B\cong M_4(\mathbb C)$. Put
$$
\tilde Q_x=i\vec e_x,\qquad \tilde Q_y=i\vec e_y,\qquad \tilde Q_z=i\vec e_z,
$$
so $\tilde Q_x^2=\tilde Q_y^2=\tilde Q_z^2=e_t$ and $\tilde Q_x\tilde Q_y=i\tilde Q_z$, $\tilde Q_x\tilde Q_z=-i\tilde Q_y$. Consider the square of nine observables
$$
\begin{array}{ccc}
\tilde Q_x\otimes e_t & e_t\otimes \tilde Q_x & \tilde Q_x\otimes \tilde Q_x\\
e_t\otimes \tilde Q_z & \tilde Q_z\otimes e_t & \tilde Q_z\otimes \tilde Q_z\\
\tilde Q_x\otimes \tilde Q_z & \tilde Q_z\otimes \tilde Q_x & \tilde Q_y\otimes \tilde Q_y
\end{array}
$$
with the tensor product over $\mathbb C$. Each row and each column is a context of three pairwise commuting observables. Direct multiplication gives
$$
\text{row products}=(e_t\otimes e_t,e_t\otimes e_t,e_t\otimes e_t),
$$
$$
\text{column products}=(e_t\otimes e_t,e_t\otimes e_t,-e_t\otimes e_t).
$$
A noncontextual $\pm1$ assignment would multiply the three row products to $+1$ and the three column products to $-1$, while both products are the product of the same nine values. This is impossible. The square is the Mermin–Peres contradiction in biquaternion form.

## Mutually Unbiased Bases

Two orthonormal idempotent bases $\{\tilde Q_i\}$ and $\{\tilde Q_{1j}\}$ of a module of dimension $d$ are **mutually unbiased** when
$$
\operatorname{tr}(\tilde Q_i\tilde Q_{1j})=\frac1d\qquad\text{for all }i,j.
$$
In $\mathbb B$ the trace is $2\,\mathrm{Sc}$ and $d=2$. For the three coordinate axes $\vec u\in\{\vec e_x,\vec e_y,\vec e_z\}$, the pairs
$$
\left\{\frac12(e_t+i\vec u),\ \frac12(e_t-i\vec u)\right\}
$$
are idempotent bases. For two orthogonal unit vectors $\vec u,\vec v$,
$$
2\,\mathrm{Sc}\!\left(\frac12(e_t+i\vec u)\frac12(e_t+i\vec v)\right)
 =\frac{1+\vec u\cdot\vec v}{2}=\frac12,
$$
so the three bases are pairwise mutually unbiased. The probabilities in the three bases are $p_{\pm}(\vec e_k)=\frac12(1\pm r_k)$ for a state $\tilde\rho=\frac12(e_t+i\vec r\cdot\mathbf e)$, hence $r_k=p_+(\vec e_k)-p_-(\vec e_k)$: the three coordinate measurements determine the state.

For two factors the register algebra is $\mathbb B^{\otimes2}\cong M_4(\mathbb C)$, whose module has $d=4$. A complete set has $d+1=5$ mutually unbiased bases. The tensor products of the three single-factor bases give three mutually unbiased product bases, with overlaps $\frac12\cdot\frac12=\frac14$, but not five. The four Bell idempotents form another idempotent basis. The overlap of a Bell idempotent with a product idempotent is not fixed: it can be $0$, $\tfrac14$, or $\tfrac12$. In particular, the Bell basis is not mutually unbiased with the product bases, so it cannot be added to the three product bases to complete a MUB set. The general finite-dimensional facts are: at most $d+1$ mutually unbiased bases exist, and a complete set of $d+1$ exists when $d$ is a prime power; for $d=4$ the complete set has $5$ bases. The theorem belongs to finite-dimensional linear algebra and is not reproved here.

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

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The trace pairing and the state cone.
- [The Biquaternion Algebra as a JB-Algebra](the-plain-bilinear-product.html#the-biquaternion-algebra-as-a-jb-algebra). Positive cone, projections and the spectral resolution.
- [Effect Algebras and Orthomodular Lattices](effect-algebras-and-orthomodular-lattices.html). The abstract effect structure.
- [Completely Positive Maps of a Hermitian Algebra with Hermitian Adjoint](completely-positive-maps-of-a-hermitian-algebra-with-hermitian-adjoint.html). Instruments and CP maps in general.
- [The Polar Decomposition of a Biquaternion](the-polar-decomposition-of-a-biquaternion.html). Existence and uniqueness of the generalized polar factors.
- [The Cartan Hermitian Pairing of the Complete Polar Decomposition of an N-Regular Biquaternion](the-cartan-hermitian-pairing-of-the-complete-polar-decomposition-of-an-n-regular-biquaternion.html). The pairing used in the polar form.
- [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html). The general finite-dimensional upstream.
