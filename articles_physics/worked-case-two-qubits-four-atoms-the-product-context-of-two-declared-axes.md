# __Worked Case: Two Qubits, Four Atoms — the Product Context of Two Declared Axes__

## Introduction

**The question.** Two qubits, an entangled state, one axis declared per factor. What is the record? How many atoms does the context have? What does the dephasing delete, and what is invisible to the marginal?

**The numbers.** The state is the Bell idempotent of the sign pattern $\epsilon=(+,-,-)$,

$$
\tilde\Pi_\epsilon=\tfrac14\left(e_t\otimes e_t+\vec e_x\otimes\vec e_x-\vec e_y\otimes\vec e_y-\vec e_z\otimes\vec e_z\right),
$$

a pick of the four Bell projectors of [The Informational Sector: Multi-Qubit Composition](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The axes are declared factor by factor: first case $\vec u_1=\vec u_2=\vec e_z$; then $\vec u_1=\vec u_2=\vec e_x$; then crossed axes $\vec e_z,\vec e_x$; finally the tilted axis $\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z$ on both factors.

**The answers.** With $\vec e_z$ on both factors: $p_{++}=p_{--}=0.5$, $p_{+-}=p_{-+}=0$; the dephased state is $\tfrac14(e_t\otimes e_t-\vec e_z\otimes\vec e_z)$, of purity $0.5$; both marginals are $\tfrac12e_t$ before and after; along $\vec e_x$ on both factors the record is the opposite correlation; along the crossed axes it is uniform; along $\vec u$ on both factors it is $(0.32,0.18,0.18,0.32)$.

**The conventions.** The algebra is $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}\cong M_4(\mathbb{C})$, $e_t\otimes e_t=\mathrm I_4$, $\vec e_{\imath}\otimes\vec e_{\jmath}$ with $(\vec e_{\imath}\otimes\vec e_{\jmath})^{2}=e_t\otimes e_t$; the involutions act factor by factor. The four atoms of the product context are

$$
\tilde\Pi_{\varsigma_1\varsigma_2}=\tilde\Pi_{\varsigma_1}(\vec u_1)\otimes\tilde\Pi_{\varsigma_2}(\vec u_2),\qquad
\tilde\Pi_{\varsigma}(\vec v)=\tfrac12(e_t+\varsigma\,i\vec v),\qquad \varsigma=\pm .
$$

The weights are $p_{\varsigma_1\varsigma_2}=\operatorname{tr}\bigl[\tilde\Pi_{\varsigma_1\varsigma_2}\,\tilde\varpi\bigr]$ with the trace normalised by $\operatorname{tr}\tilde\varpi=1$. **A normalisation remark.** In the $n$-factor algebra the trace is $2^{n}$ times the coefficient of $e_t\otimes\cdots\otimes e_t$: for one factor $\operatorname{tr}=2\,\mathrm{Sc}$, for two $\operatorname{tr}=4\,\mathrm{Sc}$. The Boolean article writes $2\,\mathrm{Sc}(\cdots)$ in its weight formula for every $n$; that is the one-factor normalisation. The weights below are the trace ones, which reduce to $2\,\mathrm{Sc}$ at one factor and agree with the dictionary there.

## 1. The Joint State

$$
\tilde\Pi_\epsilon=\tfrac14\Bigl(\mathrm I_4+\vec e_x\otimes\vec e_x-\vec e_y\otimes\vec e_y-\vec e_z\otimes\vec e_z\Bigr).
$$

**It is a state.** $\tilde\Pi_\epsilon^{2}=\tilde\Pi_\epsilon$, $\tilde\Pi_\epsilon^{*}=\tilde\Pi_\epsilon$, $\operatorname{tr}\tilde\Pi_\epsilon=\tfrac14\cdot4=1$, and its eigenvalues are $(0,0,0,1)$: a pure state, rank one. The three products $\vec e_{\imath}\otimes\vec e_{\imath}$ commute pairwise (they square to $\mathrm I_4$ and commute), so the four sign patterns are four simultaneous eigenspaces; $\epsilon=(+,-,-)$ is one of the four characters, $\epsilon_x\epsilon_y\epsilon_z=+1$.

**The marginal.** Reducing over the second factor, $\operatorname{tr}_2\tilde\Pi_\epsilon=\tfrac12e_t$: the maximally mixed state.

## 2. The Product Context

For $\vec u_1=\vec u_2=\vec e_z$ the four atoms are

| atom | element | weight |
| --- | --- | --- |
| $(++)$ | $\tilde\Pi_+(\vec e_z)\otimes\tilde\Pi_+(\vec e_z)$ | $0.5$ |
| $(+-)$ | $\tilde\Pi_+(\vec e_z)\otimes\tilde\Pi_-(\vec e_z)$ | $0$ |
| $(-+)$ | $\tilde\Pi_-(\vec e_z)\otimes\tilde\Pi_+(\vec e_z)$ | $0$ |
| $(--)$ | $\tilde\Pi_-(\vec e_z)\otimes\tilde\Pi_-(\vec e_z)$ | $0.5$ |

**The four atoms are a Boolean algebra.** Each is an idempotent, $\tilde\Pi_{\varsigma}^{2}=\tilde\Pi_{\varsigma}$ (a tensor product of two idempotents is idempotent), any two distinct atoms multiply to zero, and the four sum to $\mathrm I_4$:

$$
\sum_{\varsigma_1,\varsigma_2}\tilde\Pi_{\varsigma_1}\otimes\tilde\Pi_{\varsigma_2}
=\Bigl(\sum_{\varsigma}\tilde\Pi_\varsigma\Bigr)\otimes\Bigl(\sum_{\varsigma}\tilde\Pi_\varsigma\Bigr)=e_t\otimes e_t .
$$

The context is $\mathbb{A}_{\vec e_z}\otimes\mathbb{A}_{\vec e_z}$, of complex dimension $4$; the $2^{2}=4$ atoms are its minimal projections.

## 3. The Four Weights

**The product rule.** The trace of a tensor product is the product of the traces, and each factor is multiplied by its own projector:

$$
p_{\varsigma_1\varsigma_2}=\operatorname{tr}\Bigl[\bigl(\tilde\Pi_{\varsigma_1}(\vec e_z)\otimes\tilde\Pi_{\varsigma_2}(\vec e_z)\bigr)\tilde\Pi_\epsilon\Bigr].
$$

**By hand.** Write the atom as $\tfrac14(e_t\otimes e_t+\varsigma_2\,e_t\otimes i\vec e_z+\varsigma_1\,i\vec e_z\otimes e_t-\varsigma_1\varsigma_2\,\vec e_z\otimes\vec e_z)$ and use $\operatorname{tr}(A\otimes B)=\operatorname{tr}A\,\operatorname{tr}B$ and $\operatorname{tr}\vec e_{\imath}=0$. Only two products survive: $e_t\otimes e_t$ against $e_t\otimes e_t$, giving $4$; and the two $\vec e_z\otimes\vec e_z$ terms against each other, giving $-\varsigma_1\varsigma_2\cdot\epsilon_z\cdot 4=+4\varsigma_1\varsigma_2$ (since $\vec e_z^{2}=-e_t$ twice, and $\epsilon_z=-1$). Hence

$$
p_{\varsigma_1\varsigma_2}=\tfrac1{16}\bigl(4+4\varsigma_1\varsigma_2\bigr)=\tfrac14\bigl(1+\varsigma_1\varsigma_2\bigr)
\quad\Longrightarrow\quad
p_{++}=p_{--}=\tfrac12,\qquad p_{+-}=p_{-+}=0 .
$$

**The record is a correlation:** the two weights that survive are the two that agree, and they are equal.

**The sum.** $0.5+0+0+0.5=1$.

**The reading.** The state is maximally entangled; the record of the declared axes is a fair coin with the two outcomes equal. **The record is not the state**: the state has rank one on a four-dimensional space, the record is a pair of frequencies on two atoms.

## 4. The Dephasing and What It Deletes

The product channel is $\Xi_{\vec u_1}\otimes\Xi_{\vec u_2}$; its image is the diagonal copy $\mathbb{A}_{\vec u_1}\otimes\mathbb{A}_{\vec u_2}$, the simplex of the four probabilities. Applied to $\tilde\Pi_\epsilon$:

$$
(\Xi_{\vec e_z}\otimes\Xi_{\vec e_z})(\tilde\Pi_\epsilon)
=\tfrac12\Bigl(\tilde\Pi_+\otimes\tilde\Pi_++\tilde\Pi_-\otimes\tilde\Pi_-\Bigr)
=\tfrac14\Bigl(e_t\otimes e_t-\vec e_z\otimes\vec e_z\Bigr).
$$

**The eigenvalues** are $(0,0,\tfrac12,\tfrac12)$: the dephased state is mixed. Its purity is

$$
\operatorname{tr}\bigl[\tilde\Pi_{\mathrm{dep}}^{2}\bigr]=\tfrac12
\quad\text{against}\quad \operatorname{tr}\bigl[\tilde\Pi_\epsilon^{2}\bigr]=1,
$$

and the linear entropy is $0.5$.

**What is deleted.** Comparing the two displays, the dephasing keeps the $e_t\otimes e_t$ term and the $\vec e_z\otimes\vec e_z$ term and deletes

$$
-\tfrac14\Bigl(\vec e_x\otimes\vec e_x-\vec e_y\otimes\vec e_y\Bigr),
$$

the two transverse correlations. They are the off-diagonal Peirce corners $\tilde\Pi_{\sigma_1\cdots}\tilde\varpi\tilde\Pi_{\cdots\sigma'_2}$ with one sign index differing. **The record is the diagonal; the deleted part is the coherence of the pair.**

**What is not deleted.** The weight of each atom, and the correlation that the axis can see: the $\vec e_z\otimes\vec e_z$ term is the correlation of the two declared axes, and it stays.

## 5. The Marginal Is Blind

$$
\operatorname{tr}_2(\Xi_{\vec e_z}\otimes\Xi_{\vec e_z})(\tilde\Pi_\epsilon)=\tfrac12e_t=\operatorname{tr}_2\tilde\Pi_\epsilon .
$$

The marginal of the pure Bell state and the marginal of the mixed dephased state are the same state. **The entanglement is in the pair, not in either factor**: no function of the marginal sees the difference, and the record of the two declared axes sees the correlation that the marginal cannot hold.

## 6. Other Axes, Other Records

**Both axes along $\vec e_x$.** Now the $x$-term of $\tilde\Pi_\epsilon$ carries $\epsilon_x=+1$, and the same computation gives

$$
p_{\varsigma_1\varsigma_2}=\tfrac14(1-\varsigma_1\varsigma_2):\qquad
p_{+-}=p_{-+}=\tfrac12,\quad p_{++}=p_{--}=0,
$$

the anti-correlated record. The state is the same; the declared axes are different, and the correlation has the other sign.

**Crossed axes, $\vec e_z$ and $\vec e_x$.** Each factor of $\tilde\Pi_\epsilon$ is diagonal in its own axis and none of the three product terms pairs with a cross term, so

$$
p_{\varsigma_1\varsigma_2}=\tfrac14\quad\text{for all four pairs:}
$$

the record is uniform; the correlation is not visible when the two factors are read along axes that do not match.

**Both axes along $\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z$.** The $z$-correlation of the state is $-\vec e_z\otimes\vec e_z$; projecting both factors on $\vec u$ picks

$$
\sum_{\imath}\epsilon_{\imath}u_{\imath}^{2}=(+1)(0.36)+(-1)(0)+(-1)(0.64)=-0.28,
$$

so

$$
p_{\varsigma_1\varsigma_2}=\tfrac14\bigl(1-\varsigma_1\varsigma_2(-0.28)\bigr):
\quad p_{++}=p_{--}=0.32,\quad p_{+-}=p_{-+}=0.18 .
$$

The two weights sum to $2(0.32+0.18)=1$. **The record of a tilted axis is neither the correlation nor the anti-correlation but a bias of $0.14$.**

## Checks

| check | expression | value |
| --- | --- | --- |
| Bell idempotent | $\tilde\Pi_\epsilon^{2}-\tilde\Pi_\epsilon$ | $0$ |
| Bell Hermitian, trace | $\tilde\Pi_\epsilon^{*}-\tilde\Pi_\epsilon$, $\operatorname{tr}\tilde\Pi_\epsilon$ | $0,\ 1$ |
| weights along $\vec e_z$ | $(p_{++},p_{+-},p_{-+},p_{--})$ | $(0.5,0,0,0.5)$ |
| weights sum | $\sum p$ | $1$ |
| atoms orthogonal and complete | $\tilde\Pi_\varsigma\tilde\Pi_{\varsigma'}$, $\sum\tilde\Pi_\varsigma$ | $0$, $e_t\otimes e_t$ |
| dephased state | $(\Xi_{\vec e_z}\otimes\Xi_{\vec e_z})(\tilde\Pi_\epsilon)-\tfrac14(e_t\otimes e_t-\vec e_z\otimes\vec e_z)$ | $0$ |
| purity before, after | $\operatorname{tr}\tilde\Pi_\epsilon^{2}$, $\operatorname{tr}\tilde\Pi_{\mathrm{dep}}^{2}$ | $1,\ 0.5$ |
| marginals equal | $\operatorname{tr}_2\tilde\Pi_{\mathrm{dep}}-\operatorname{tr}_2\tilde\Pi_\epsilon$ | $0$ |
| weights along $\vec e_x$ | $(p_{++},p_{+-},p_{-+},p_{--})$ | $(0,0.5,0.5,0)$ |
| weights along crossed axes | all four | $0.25$ |
| weights along $\vec u$ both factors | $(p_{++},p_{+-},p_{-+},p_{--})$ | $(0.32,0.18,0.18,0.32)$ |

The residuals are exact; the arithmetic was checked in the $4\times4$ representation $\vec e_{\imath}\otimes\vec e_{\jmath}\mapsto(-i\sigma_{\imath})\otimes(-i\sigma_{\jmath})$.

## Summary

- The product context of two declared axes has four atoms $\tilde\Pi_{\varsigma_1}(\vec u_1)\otimes\tilde\Pi_{\varsigma_2}(\vec u_2)$: a Boolean algebra with $2^{2}=4$ minimal projections and a three-dimensional simplex of records.
- For the Bell idempotent $\epsilon=(+,-,-)$ and axes $\vec e_z,\vec e_z$ the record is $p_{++}=p_{--}=0.5$, $p_{+-}=p_{-+}=0$: an equal pair, one correlation.
- The product dephasing gives $\tfrac14(e_t\otimes e_t-\vec e_z\otimes\vec e_z)$, purity $1\to0.5$; it deletes the two transverse correlations $\vec e_x\otimes\vec e_x$ and $\vec e_y\otimes\vec e_y$ and keeps the $\vec e_z\otimes\vec e_z$ one.
- Both marginals are $\tfrac12e_t$ before and after: the pair's record is not in either factor.
- The same state along $\vec e_x,\vec e_x$ gives the anti-correlated record; along crossed axes the uniform one; along a tilted axis a biased one. The axes decide which correlation is a record.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tilde\Pi_\epsilon$ | the Bell idempotent of sign pattern $(+,-,-)$ |
| $\vec u_1,\vec u_2$ | the two declared axes, one per factor |
| $p_{\varsigma_1\varsigma_2}$ | $\operatorname{tr}\bigl[(\tilde\Pi_{\varsigma_1}\otimes\tilde\Pi_{\varsigma_2})\tilde\Pi_\epsilon\bigr]$ |
| $\Xi_{\vec u}$ | the one-factor dephasing; the product channel is $\Xi_{\vec u_1}\otimes\Xi_{\vec u_2}$ |
| $\operatorname{tr}_2$ | the partial trace over the second factor |

## Further Reading

- [The Boolean Algebra of $n$ Declared Axes: The Record of $n$ Qubits](the-boolean-algebra-of-n-declared-axes-the-classical-record-of-n-qubits.html)
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html)
- [The Peirce Coordinates of a State: The Record on the Diagonal and the Coherence off It](the-peirce-coordinates-of-a-state-the-record-on-the-diagonal-and-the-coherence-off-it.html)
- [Worked Case: One Qubit, One Chosen Axis](worked-case-one-qubit-one-chosen-axis-the-bit-the-dephasing-and-the-transverse-part.html), for the one-factor weights, channel and commutator.
