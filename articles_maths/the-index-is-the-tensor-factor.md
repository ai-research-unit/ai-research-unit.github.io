# __The Index Is the Tensor Factor: $S^{\otimes n}$, $\mathbb{B}^{\otimes n}\cong M_{2^n}(\mathbb{C})$, and the Count of Subsystems__

## Introduction

**A subsystem of a register is a factor of a tensor decomposition of its state space, and the number of qubits is the number of factors.** The algebra alone does not fix that number. What fixes it is the pair of spaces

$$
S^{\otimes n}=\mathbb{C}^{2^{n}},\qquad \operatorname{End}_{\mathbb{C}}\bigl(S^{\otimes n}\bigr)=\mathbb{B}^{\otimes n}\cong M_{2^{n}}(\mathbb{C}),
$$

together with the tensor decomposition that is part of the structure and not a consequence of the algebra. The degree is $d=2^{n}$; the number of subsystems is $n$; and the two numbers are related by the exponent, not by an isomorphism.

The article proves the two identities, gives the degree table, and then states the two facts that make the reading precise: a subsystem is a cut of the index set, and the tensor decomposition of a matrix algebra is finer than its isomorphism type, so that the qubit structure has to be declared. It is the anchor for [the register as a Peirce family](the-register-is-a-peirce-family.html), which reads the same structure in a basis.

## The Two Spaces

**The module.** $S=\mathbb{C}^{2}$ is the defining module of $\mathbb{B}\cong M_{2}(\mathbb{C})$. The tensor power $S^{\otimes n}$ is the $n$-fold tensor product over $\mathbb{C}$, of complex dimension $2^{n}$, with the product basis

$$
\{e_{\epsilon_{1}}\otimes\cdots\otimes e_{\epsilon_{n}}:\epsilon_{j}\in\{0,1\}\},
$$

one basis vector for each binary string of length $n$. There are $2^{n}$ strings, and each is read as one value per index.

**The algebra.** $\operatorname{End}_{\mathbb{C}}(S^{\otimes n})=\operatorname{End}_{\mathbb{C}}(S)^{\otimes n}$ because the endomorphisms of a tensor product of finite-dimensional spaces are the tensor product of the endomorphism algebras. With $\operatorname{End}_{\mathbb{C}}(S)=\mathbb{B}$ the algebra is $\mathbb{B}^{\otimes n}$.

**The isomorphism.** $\mathbb{B}^{\otimes n}\cong M_{2}(\mathbb{C})^{\otimes n}\cong M_{2^{n}}(\mathbb{C})$ by the matrix tensor-product rule, proved in [Tensor Products of Algebras](tensor-products-of-algebras.html): $M_{m}(\mathbb{C})\otimes_{\mathbb{C}}M_{n}(\mathbb{C})\cong M_{mn}(\mathbb{C})$ through the Kronecker product, applied $n-1$ times with all factors equal to two.

**The trace.** The trace on the tensor power is the tensor product of the traces, $\operatorname{Tr}=\operatorname{Tr}_{\mathbb{B}}^{\otimes n}$, with $\operatorname{Tr}_{\mathbb{B}}(e_{t})=2$ and $\operatorname{Tr}_{\mathbb{B}}(\vec e_{\imath})=0$. On a product basis vector this gives $2^{n}$, the dimension, as it must for the trace of the identity. This normalisation is the one used throughout the informational sector; the choice of $\operatorname{Tr}_{\mathbb{B}}(e_{t})=2$ rather than $1$ is what supplies the factor $\tfrac12$ in the state normalisation.

## The Degree Table

**One column per $n$, and the degree is the exponent.**

| $n$ | $d=2^{n}$ | $\dim_{\mathbb{C}}S^{\otimes n}$ | $\dim_{\mathbb{C}}\mathbb{B}^{\otimes n}$ | $\dim_{\mathbb{R}}\mathbb{B}^{\otimes n}$ |
| --- | --- | --- | --- | --- |
| $1$ | $2$ | $2$ | $4$ | $8$ |
| $2$ | $4$ | $4$ | $16$ | $32$ |
| $3$ | $8$ | $8$ | $64$ | $128$ |
| $4$ | $16$ | $16$ | $256$ | $512$ |
| $5$ | $32$ | $32$ | $1024$ | $2048$ |
| $n$ | $2^{n}$ | $2^{n}$ | $4^{n}$ | $2\cdot4^{n}$ |

**Reading the table.** The two middle columns are equal at every $n$: the module and the algebra have the same complex dimension, because the algebra is the full endomorphism algebra of the module. The right-hand column is twice the one before it, because the real dimension of $\mathbb{B}$ is twice its complex dimension and the tensor product multiplies that factor. At $n=2$ the algebra is $M_{4}(\mathbb{C})$ of real dimension thirty-two, which is the quotient $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}$ of [The Tensor Product of Two Biquaternion Algebras](the-tensor-product-of-two-biquaternion-algebras.html).

**The failure of a naive count.** The dimension $4^{n}$ of the algebra is not the number of parameters of a state; that number is $4^{n}-1$, the real dimension of the trace-one hyperplane. The number of *subsystems* is neither: it is $n$. Three different numbers, one per column and one per question.

## What the Biquaternion Reading Stops At

**The algebra at $n=1$ is $\mathbb{B}$, of degree two.** At $n\ge 2$ the degree is $2^{n}\ge 4$, and no relabelling of the basis changes a degree. So:

- $\mathbb{B}^{\otimes 2}\cong M_{4}(\mathbb{C})$ is not isomorphic to $\mathbb{B}$, and it is not a biquaternion algebra;
- $\mathbb{B}^{\otimes n}\cong M_{2^{n}}(\mathbb{C})$ is not a biquaternion algebra for any $n\ge 2$;
- the biquaternion *reading* — the identification of the algebra with a complexified quaternion algebra, with its real structure and its centre — is available at $n=1$ and nowhere else.

**This is not an obstruction.** Composition is carried on the module and on the endomorphism algebra, and $M_{d}(\mathbb{C})$ is the object the whole informational sector uses. The sentence to keep is: *the composition of $n$ systems is $M_{2^{n}}(\mathbb{C})$, and the biquaternion reading stops at $n=1$.* An article that concludes from this that two systems cannot be composed has confused the failure of one *description* with the failure of the *object*.

**The one thing that does survive.** The real structure survives as a real form: $\mathbb{B}^{\otimes n}$ is a real algebra of dimension $8^{n}$, and $M_{2^{n}}(\mathbb{C})$ is its complexification. The star, the Hermitian part, and the material/informational split of the one-system case are properties of that real form. What does not survive is the *splitting* of the star into a part per factor; that is [The Multi-Qubit Split, I](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html).

## A Subsystem Is a Cut of the Index Set

**Definition.** Let $I=\{1,\dots,n\}$ be the index set. A *bipartition* is a decomposition $I=I_{1}\sqcup I_{2}$ into two disjoint nonempty parts. To a bipartition with $|I_{1}|=k$ assign the tensor factorization

$$
S^{\otimes n}\cong S^{\otimes k}\otimes S^{\otimes(n-k)},\qquad \mathbb{B}^{\otimes n}\cong \mathbb{B}^{\otimes k}\otimes\mathbb{B}^{\otimes(n-k)}.
$$

The two factors are the two subsystems; the algebra of each is a full matrix algebra of degree $2^{k}$ and $2^{n-k}$; and the state space of the pair is the tensor product of the two.

**The count.** The number of bipartitions of an $n$-element set into two nonempty unordered parts is $2^{n-1}-1$: the number of subsets, $2^{n}$, halved for the complement and corrected for the two excluded improper cuts.

| $n$ | bipartitions $2^{n-1}-1$ | cuts by size $k$ |
| --- | --- | --- |
| $2$ | $1$ | $1\mid 1$ |
| $3$ | $3$ | $1\mid 2$ (three ways) |
| $4$ | $7$ | $1\mid 3$ (four), $2\mid 2$ (three) |
| $5$ | $15$ | $1\mid 4$ (five), $2\mid 3$ (ten) |

**What the count is for.** Each bipartition is one way of asking for a reduced state, a partial trace, or an entanglement measure. At $n=2$ there is exactly one question, which is why the two-qubit literature never has to say *which* cut it means. At $n=3$ there are three, and the three reduced states of a three-qubit state are three different objects. Nothing in the algebra chooses among them.

**Tripartitions.** For three subsystems the count is the number of partitions of $I$ into three nonempty parts, the Stirling number $S(n,3)$: at $n=3$ it is one, at $n=4$ it is six, at $n=5$ it is twenty-five. The growth is the same combinatorial growth that makes the multi-partite classification proliferate, and it has nothing to do with the algebra.

## The Decomposition Is Data, Not a Consequence

**The point.** An isomorphism $\mathbb{B}^{\otimes n}\cong M_{2^{n}}(\mathbb{C})$ does not exhibit a tensor decomposition: it exhibits *one*, and there are others. A tensor decomposition of a matrix algebra is a pair of commuting subalgebras $A,B$ with $A\cong M_{d_{1}}$, $B\cong M_{d_{2}}$, $A\otimes B=M_{d_{1}d_{2}}$ and $d_{1}d_{2}=d$. The algebra $M_{d}(\mathbb{C})$ alone does not name its factors.

**The sharp counterexample.** $M_{6}(\mathbb{C})\cong M_{2}(\mathbb{C})\otimes M_{3}(\mathbb{C})$. The factorization is genuine, and the degree six is not a power of two: there is no number of qubits whose register is a six-dimensional algebra. The factorization is therefore not a qubit decomposition, and no amount of algebra turns it into one. A register of qubits is a decomposition into factors of degree two, and that is an extra condition on the decomposition, not on the algebra.

**The consequence for the reading.** A statement about a multi-qubit system is a statement about a *decorated* algebra: the algebra together with a decomposition into $n$ factors of degree two. Equivalently, it is a statement about the index set $I$ and the tensor product over it. This is why the present article is written about the index and not only about $M_{2^{n}}(\mathbb{C})$.

**Two decompositions are related by a basis change.** If $\mathbb{B}^{\otimes n}=A\otimes B=A'\otimes B'$ are two decompositions with the same factor degrees, the two are related by a change of basis of $S^{\otimes n}$, and that change is in general not a product of changes in the two factors. The set of decompositions is a homogeneous space under the unitary group, of real dimension $2d^{2}-2(d_{1}^{2}+d_{2}^{2})$ at degree $d=d_{1}d_{2}$; at $d=4$, $d_{1}=d_{2}=2$, the dimension is $32-16=16$. Sixteen real parameters of ambiguity, and no experiment fixes them without a convention. The convention is the declared basis.

## What the Article Does Not Do

- It does not introduce states, weights, or the trace-one condition; those are [States, Observables and the Born Weight](../articles_physics/states-observables-and-the-born-weight.html).
- It does not prove that the partial trace is blind to correlations, which is [Entangled Subsystems in the Biquaternion Framework](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html).
- It does not choose a basis; the Peirce reading of the same structure is [The Register Is a Peirce Family](the-register-is-a-peirce-family.html).
- It does not assert that the tensor decomposition is canonical. It asserts the opposite, and states what has to be added to fix one.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $n$ | number of qubits, of tensor factors, of subsystems |
| $d=2^{n}$ | degree of the matrix algebra |
| $S=\mathbb{C}^{2}$ | the defining module of $\mathbb{B}$ |
| $S^{\otimes n}$ | the register's state space, complex dimension $2^{n}$ |
| $\mathbb{B}^{\otimes n}\cong M_{2^{n}}(\mathbb{C})$ | the register's algebra |
| $I$ | the index set, one index per factor |
| $\operatorname{Tr}_{\mathbb{B}}$ | the algebra trace, $\operatorname{Tr}_{\mathbb{B}}(e_{t})=2$ |

## Further Reading

- [Tensor Products of Algebras](tensor-products-of-algebras.html), for $M_{m}\otimes M_{n}\cong M_{mn}$ and the Kronecker product.
- [The Tensor Product of Two Biquaternion Algebras](the-tensor-product-of-two-biquaternion-algebras.html), for the case $n=2$ with both ground fields.
- [The Register Is a Peirce Family](the-register-is-a-peirce-family.html), for the same structure read in an idempotent basis.
- [Spinors as Peirce Coordinates in $n$ Dimensions](spinors-as-peirce-coordinates-in-n-dimensions.html), for the coordinates of a vector in the register.
- [Quantum Gates and Circuits in Biquaternionic Form](../articles_physics/quantum-gates-and-circuits-in-biquaternionic-form.html), for the same box and the gate action on it.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html), for the two-system counts $3$, $15$, $9$.
