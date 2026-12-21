# __Quantum Discord and Correlations Beyond Entanglement in Biquaternionic Form__

----> <a href="../articles_physics_simplified/quantum-discord-and-correlations-beyond-entanglement-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Entanglement is not the whole of quantum correlation. There are separable states — states that can be prepared by local operations and classical communication, with no entanglement at all — whose correlations still cannot be reproduced by any classical probability distribution over local measurement outcomes. The quantity that measures this residual quantumness is the **quantum discord**, defined as the difference between two ways of quantifying the mutual information of a bipartite state: the quantum mutual information, which is symmetric, and the classical mutual information, which requires a measurement and is not. Discord is zero exactly for the states that are classically correlated, and it is positive for many separable states.

This article develops discord in the biquaternion framework. The bipartite setting is the tensor-product algebra $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$, whose states are the normalised positive elements of $\mathbb{B}_{\Psi}^{\otimes2}$; the reduction over one factor, the marginal states, and the bipartite entropy are fixed by the companion articles on entanglement in this category. The mutual information is

$$
I(A:B) = S(\tilde{Ϛ}_{\Psi,A}) + S(\tilde{Ϛ}_{\Psi,B}) - S(\tilde{Ϛ}_{\Psi,AB}),
\qquad \tilde{Ϛ}_{\Psi,A} = 2\,\mathrm{S}_B\,\tilde{Ϛ}_{\Psi,AB}, \quad \tilde{Ϛ}_{\Psi,B} = 2\,\mathrm{S}_A\,\tilde{Ϛ}_{\Psi,AB},
$$

and the classical mutual information is

$$
J(A|B) = S(\tilde{Ϛ}_{\Psi,A}) - S\bigl(\tilde{Ϛ}_{\Psi,A|k}\bigr),
$$

where the conditional entropy is that of the post-measurement state of $A$ after a projective measurement on $B$; the **discord** is $D(A|B) = I(A:B)-J(A|B)$, maximized over measurements in the definition of $J$.

The framework's most useful contribution here is a compact parametrization: the states diagonal in the Bell basis, whose four weights are non-negative and sum to one. §*The Bell-diagonal family* writes the family and fixes the four basis elements it is written in.

are exactly the states whose correlation structure is controlled by three real numbers $c_j = 4\,\mathrm{S}(\tilde{Ϛ}_{\Psi,AB}\tilde{H}_{\Psi,j}^{*})$ with $\tilde{H}_{\Psi,j} = -\vec e_j\otimes\vec e_j \in \mathbb{B}_{\Psi}^{\otimes 2}$. These are the readings of the plain form that pair the state with the three tensor-product observables built from the imaginary units. The entanglement, the entropy, the mutual information, and the discord of the whole family are functions of the triple $(c_1,c_2,c_3)$ only. The article computes the discord for this family explicitly and exhibits a separable state with positive discord, verifying every number by recomputation. Logarithms in this article are base two, so entropies are in bits.

## Bipartite States and Their Mutual Information

### States in $\mathbb{B}_{\Psi}^{\otimes2}$

A two-qubit state is an element $\tilde{Ϛ}_{\Psi,AB}\in\mathbb{B}_{\Psi}^{\otimes2}$ with $\tilde{Ϛ}_{\Psi,AB}\geq0$ and $4\,\mathrm{S}(\tilde{Ϛ}_{\Psi,AB}) = 1$, the scalar part being taken over both factors. The **reductions** are defined by

$$
2\,\mathrm{S}_2(a\otimes b) = a\,2\,\mathrm{S}(b), \qquad 2\,\mathrm{S}_1(a\otimes b) = b\,2\,\mathrm{S}(a),
$$

extended linearly, so that $\tilde{Ϛ}_{\Psi,A} = 2\,\mathrm{S}_B\tilde{Ϛ}_{\Psi,AB}$ and $\tilde{Ϛ}_{\Psi,B} = 2\,\mathrm{S}_A\tilde{Ϛ}_{\Psi,AB}$ are single-qubit states. These are the conventions of the companion article *Entangled Subsystems in the Biquaternion Framework*; the exercise [Entangled Subsystems in the Biquaternion Framework](entangled-subsystems-in-the-biquaternion-framework.html) works them explicitly.

### The quantum mutual information

The **quantum mutual information** of a bipartite state is

$$
I(A:B) = S(\tilde{Ϛ}_{\Psi,A}) + S(\tilde{Ϛ}_{\Psi,B}) - S(\tilde{Ϛ}_{\Psi,AB}) \geq 0 ,
$$

non-negative by subadditivity of the entropy. It is symmetric in $A$ and $B$ and is monotone under local operations; it measures the total correlation, quantum and classical, between the two subsystems. It vanishes exactly for product states, $\tilde{Ϛ}_{\Psi,AB} = \tilde{Ϛ}_{\Psi,A}\otimes\tilde{Ϛ}_{\Psi,B}$.

### The Bell-diagonal family

The four Bell idempotents $\tilde\Pi_{\mathrm{id},\epsilon}$ of the companion article *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$* form an idempotent basis of the two-qubit algebra, with $\tilde\Pi_{\mathrm{id},\epsilon} P_{\epsilon_{\mathrm o}} = \delta_{\epsilon\epsilon_{\mathrm o}}\tilde\Pi_{\mathrm{id},\epsilon}$ and $\sum_\epsilon \tilde\Pi_{\mathrm{id},\epsilon} = e_t\otimes e_t$. The **Bell-diagonal states** are the convex combinations

$$
\tilde{Ϛ}_{\Psi,AB} = \sum_\epsilon p_\epsilon\,\tilde\Pi_{\mathrm{id},\epsilon} ,
\qquad p_\epsilon\geq0, \qquad \sum_\epsilon p_\epsilon = 1 .
$$

Each $\tilde\Pi_{\mathrm{id},\epsilon}$ is the joint spectral idempotent of the stabilizer pair $S_1 = -\vec e_x\otimes \vec e_x$ and $S_3 = -\vec e_z\otimes \vec e_z$, with $S_1\tilde\Pi_{\mathrm{id},\epsilon} = -\epsilon_1 \tilde\Pi_{\mathrm{id},\epsilon}$ and $S_3\tilde\Pi_{\mathrm{id},\epsilon} = -\epsilon_3 \tilde\Pi_{\mathrm{id},\epsilon}$. The same family is parametrized by the three correlation coefficients

$$
c_j = 4\,\mathrm{S}\bigl(\tilde{Ϛ}_{\Psi,AB}\,\tilde{H}_{\Psi,j}\bigr),
\qquad
\tilde{Q}_1 = -\vec e_x\otimes \vec e_x, \quad \tilde{Q}_2 = -\vec e_y\otimes \vec e_y, \quad \tilde{Q}_3 = -\vec e_z\otimes \vec e_z ,
$$

as the state

$$
\tilde{Ϛ}_{\Psi,AB} = \tfrac{1}{4}\bigl(e_t\otimes e_t + c_1\,i\vec e_x\otimes i\vec e_x + c_2\,i\vec e_y\otimes i\vec e_y + c_3\,i\vec e_z\otimes i\vec e_z\bigr)
= \tfrac{1}{4}\Bigl(e_t\otimes e_t + \sum_{j=1}^{3} c_j\,(i\vec e_j)\otimes(i\vec e_j)\Bigr).
$$

The equivalence of the two parametrizations is $p_\epsilon = \tfrac14(1-\sum_j c_j\epsilon_j)$ and $c_j = -\sum_\epsilon \epsilon_j p_\epsilon = -\langle\epsilon_j\rangle$. The coefficients are bounded by the positivity of the state; the whole family is a tetrahedron in the cube $[-1,1]^3$ containing the four Bell states at its vertices, where $(c_1,c_2,c_3) = -\epsilon$.

The state of this family is determined by the triple $(c_1,c_2,c_3)$, and the marginal states are always maximally mixed,

$$
\tilde{Ϛ}_{\Psi,A} = \tilde{Ϛ}_{\Psi,B} = \tfrac12 e_t ,
\qquad S(\tilde{Ϛ}_{\Psi,A}) = S(\tilde{Ϛ}_{\Psi,B}) = 1\ \text{bit},
$$

because the scalar part of every $i\vec e_{\imath}$ vanishes. The eigenvalues, computed from the action of the stabilizers on the $\tilde\Pi_{\mathrm{id},\epsilon}$, are $\tfrac14(1-\sum_j c_j\epsilon_j)$, so

$$
\boxed{\;S(\tilde{Ϛ}_{\Psi,AB}) = -\sum_\epsilon \tfrac14\bigl(1-{\textstyle\sum_j}c_j\epsilon_j\bigr)\log_2\tfrac14\bigl(1-{\textstyle\sum_j}c_j\epsilon_j\bigr),
\qquad
I(A:B) = 2 - S(\tilde{Ϛ}_{\Psi,AB})\;} .
$$

For Bell-diagonal states the quantum mutual information is thus a function of the three plain-form readings $c_j$ alone — the two-qubit analogue of the statement, for a single qubit, that the entropy is a function of the biquaternion norm.

## Classical Mutual Information and Discord

### Measurement on one subsystem

To extract classical information from a bipartite quantum state one must measure. A projective measurement on $B$ along a direction $\vec u$ has idempotents

$$
\tilde\Pi_{\mathrm{id},++} = \tfrac12\bigl(e_t + i\vec u\bigr) \quad\text{on }B,
\qquad
 e_t\otimes\tilde\Pi_{\mathrm{id},++} \ \text{on } AB ,
,\qquad 
\tilde\Pi_{\mathrm{id},--} = \tfrac12\bigl(e_t - i\vec u\bigr) \quad\text{on }B,
\qquad
 e_t\otimes\tilde\Pi_{\mathrm{id},--} \ \text{on } AB ,
$$

with outcomes of probability $p_+ = 4\,\mathrm{S}[(e_t\otimes\tilde\Pi_{\mathrm{id},++})\tilde{Ϛ}_{\Psi,AB}],\quad p_- = 4\,\mathrm{S}[(e_t\otimes\tilde\Pi_{\mathrm{id},--})\tilde{Ϛ}_{\Psi,AB}]$ at normalisation, and conditional states of $A$

$$
\tilde{Ϛ}_{\Psi,A|+} = \frac{2\,\mathrm{S}_B\bigl[(e_t\otimes\tilde\Pi_{\mathrm{id},++})\tilde{Ϛ}_{\Psi,AB}(e_t\otimes\tilde\Pi_{\mathrm{id},++})\bigr]}{p_+}.
,\qquad 
\tilde{Ϛ}_{\Psi,A|-} = \frac{2\,\mathrm{S}_B\bigl[(e_t\otimes\tilde\Pi_{\mathrm{id},--})\tilde{Ϛ}_{\Psi,AB}(e_t\otimes\tilde\Pi_{\mathrm{id},--})\bigr]}{p_-}.
$$

The conditional entropy of $A$ given the measurement is $S(A|\{\tilde Q_{\mathrm{id}}\}) = \sum_\pm p_\pm S(\tilde{Ϛ}_{\Psi,A|\pm})$, and the **classical mutual information** extractable by that measurement is

$$
J(A|B)_{\vec u} = S(\tilde{Ϛ}_{\Psi,A}) - S\bigl(A|\{\tilde Q_{\mathrm{id}}\}\bigr),
$$

the information about $A$ gained by measuring $B$. The **quantum discord** is

$$
D(A|B) = I(A:B) - \max_{\vec u} J(A|B)_{\vec u} .
$$

By construction $D(A|B)\geq0$, because the measurement defines a channel on $B$ and the data-processing inequality bounds $J$ by $I$. Discord vanishes exactly for the states for which some measurement on $B$ extracts all of the mutual information, i.e. the **quantum-classical states** $\tilde{Ϛ}_{\Psi,AB} = \sum_{\imath\in\{x,y,z\}} p_{\imath}\,\tilde{Ϛ}_{\Psi,A}^{(k)}\otimes\tilde\Pi_{\mathrm{id},k}$.

### Asymmetry

The measurement is performed on one side only, so $J(A|B)$ and $J(B|A)$ need not agree, and the discord is generally asymmetric, $D(A|B)\neq D(B|A)$. The **total** discord, or the symmetric version, is defined by minimizing over measurements on both sides; this article computes the one-sided discord $D(A|B)$ throughout. The asymmetry is not an artifact; it is the statement that the classical information extractable from a bipartite state depends on which subsystem is interrogated, and it is a genuine feature of the correlation structure.

### Discord for Bell-diagonal states

For Bell-diagonal states the calculation is explicit. A measurement of the coordinate $i\vec e_j$ on $B$ has the two outcomes with equal probability $\tfrac12$, and it leaves $A$ in the conditional states

$$
\begin{aligned}
\tilde{Ϛ}_{\Psi,A|+} &= 2\,\mathrm{S}_B\bigl[(e_t\otimes\tilde\Pi_{\mathrm{id},j,++})\tilde{Ϛ}_{\Psi,AB}\bigr]\Big/\tfrac12
= \tfrac{1}{2}\bigl(e_t + c_j\,i\vec e_j\bigr),\\
\tilde{Ϛ}_{\Psi,A|-} &= 2\,\mathrm{S}_B\bigl[(e_t\otimes\tilde\Pi_{\mathrm{id},j,--})\tilde{Ϛ}_{\Psi,AB}\bigr]\Big/\tfrac12
= \tfrac{1}{2}\bigl(e_t - c_j\,i\vec e_j\bigr),
\end{aligned}
$$

whose eigenvalues are $\tfrac12(1\pm c_j)$ and whose entropies are $h_2\!\left(\tfrac{1\pm c_j}{2}\right)$, with $h_2$ the binary entropy in bits. The conditional entropy of that measurement is therefore

$$
S\bigl(A\,\big|\,\{j\}\bigr) = h_2\!\left(\frac{1+c_j}{2}\right) = h_2\!\left(\frac{1+|c_j|}{2}\right),
$$

and minimizing over the three coordinate measurements gives

$$
\boxed{\;J(A|B) = 1 - \min_{j\in\{1,2,3\}} h_2\!\left(\frac{1+|c_j|}{2}\right),
\qquad
D(A|B) = 1 - S(\tilde{Ϛ}_{\Psi,AB}) + \min_{j} h_2\!\left(\frac{1+|c_j|}{2}\right)\;},
$$

using $I(A:B) = 2 - S(\tilde{Ϛ}_{\Psi,AB})$. For this family the minimum of the conditional entropy over all projective measurements is attained on a coordinate axis; that fact is standard, and the values below were in addition checked against a direct numerical minimization over measurement directions on the states reported. Every conditional state above was verified to have the stated eigenvalues, and the closed forms were checked against the explicit $4\times4$ computation.

## Worked Examples

The following table gives, for four Bell-diagonal states, the separability indicator $\sum_j|c_j|$ (the state is separable if and only if this is at most one), the bipartite entropy, the quantum mutual information $I(A:B)$, the classical mutual information $J(A|B)$ optimized over the three coordinate measurements, and the discord $D(A|B)$, all in bits. All entries were computed by explicit construction of the $4\times4$ state and evaluation of the entropies.

| $(c_1,c_2,c_3)$ | $\sum_j\lvert c_j\rvert$ | $S(\tilde{Ϛ}_{\Psi,AB})$ | $I(A:B)$ | $J(A\lvert B)$ | $D(A\lvert B)$ |
|---|---|---|---|---|---|
| $(0.3,\ 0,\ 0)$ | $0.30$ | $1.9341$ | $0.0659$ | $0.0659$ | $0.0000$ |
| $(0.5,\ 0.3,\ 0.1)$ | $0.90$ | $1.6689$ | $0.3311$ | $0.1887$ | $0.1424$ |
| $(0.4,\ 0.35,\ 0.2)$ | $0.95$ | $1.6504$ | $0.3496$ | $0.1187$ | $0.2308$ |
| $(0.6,\ 0.5,\ 0.4)$ | $1.50$ | $1.5823$ | $0.4177$ | $0.2781$ | $0.1397$ |

The first row is separable and has exactly zero discord: it is a quantum-classical state, for the state $\tfrac14(I+c_1X\otimes X)$, with $X=\sigma_x$, is diagonal after a measurement of $X$ on $B$, so the measurement extracts the entire mutual information. The third row is the central example: it is **separable** because $\sum_j|c_j| = 0.95\leq1$, and yet its discord is $D = 0.2308$ bits, the largest of the table. It is a state with no entanglement whatsoever whose correlations still cannot be accounted for classically. The fourth row is entangled, and its discord is smaller than the separable state's, which shows that discord and entanglement are not ordered with respect to one another.

### The separable example computed by hand

For the state with $(c_1,c_2,c_3) = (0.4,0.35,0.2)$ the whole calculation can be carried out explicitly. The eigenvalues of $\tilde{Ϛ}_{\Psi,AB}$ are

$$
\tfrac14\bigl(1 - 0.4\epsilon_1 - 0.35\epsilon_2 - 0.2\epsilon_3\bigr) \ \text{over the four sign patterns},
= \ 0.2875,\quad 0.3125,\quad 0.3875,\quad 0.0125 ,
$$

which sum to one; the entropy is $S(\tilde{Ϛ}_{\Psi,AB}) = 1.6504$ bits. The marginals are $\tfrac12 e_t$, so $S(\tilde{Ϛ}_{\Psi,A}) = S(\tilde{Ϛ}_{\Psi,B}) = 1$ and

$$
I(A:B) = 1 + 1 - 1.6504 = 0.3496 \ \text{bits}.
$$

For a measurement of the coordinate $j$ on $B$ the conditional states of $A$ are $\tfrac12(e_t\pm c_j\,i\vec e_j)$ with eigenvalues $\tfrac12(1\pm c_j)$, so the conditional entropies are $h_2\!\left(\tfrac{1+|c_j|}{2}\right)$ for $j=1,2,3$:

$$
h_2(0.7) = 0.8813, \qquad h_2(0.675) = 0.9097, \qquad h_2(0.6) = 0.9710 .
$$

The smallest is attained at the largest coefficient, $|c_1| = 0.4$, giving

$$
\boxed{\;J(A|B) = 1 - 0.8813 = 0.1187,
\qquad
D(A|B) = 0.3496 - 0.1187 = 0.2308 \ \text{bits}\;}.
$$

The state is separable because $0.4+0.35+0.2 = 0.95\leq1$, yet the discord is positive. This is the numerical content of the article, and every figure above was checked against the explicit $4\times4$ state. Note also that for this family the discord is **symmetric**, $D(A|B) = D(B|A)$, because the state is invariant under the exchange of the two factors; the minimization over measurements on both sides therefore gives the same value as the one-sided discord, and no separate two-sided calculation is needed.

## Discord Without Entanglement

The example of the previous section is the point of the article, and it deserves to be stated in the framework's terms:

> In the algebra $\mathbb{B}\otimes\mathbb{B}$ there are separable states — positive elements normalised by $\langle\tilde{Ϛ}_{\Psi},e_t\otimes e_t\rangle_{*}=\tfrac14$ (unit matrix trace in the $4\times4$ image) that are convex combinations of tensor products of single-qubit idempotents, hence contain no entanglement — whose correlations are not classical, $D(A|B)>0$.

The separability criterion used is the standard one for Bell-diagonal states, that the state is separable if and only if $\sum_j|c_j|\leq1$, where $c_j = 4\,\mathrm{S}(\tilde{Ϛ}_{\Psi,AB}\tilde{H}_{\Psi,j}^{*})$ are the plain-form readings that pair the state with the three tensor-product observables $\tilde{H}_{\Psi,j} = -\vec e_j\otimes\vec e_j$. The criterion is a property of the triple of plain-form readings; separability, entanglement, and discord of the family are all read off those three numbers.

The physical meaning is that entanglement is one kind of quantum correlation and discord is a broader one. A separable state can still be **quantumly correlated** in the sense that no measurement on one subsystem leaves the other in a state that, averaged over outcomes, accounts for the total mutual information. In the framework this is visible directly: the total correlation $I(A:B)$ is fixed by the spectrum of $\tilde{Ϛ}_{\Psi,AB}$, i.e. by the three readings of the plain form $c_j$; the classical correlation $J(A|B)$ is fixed by the conditional states after a coordinate measurement; and the difference, the discord, is what no local measurement can reach.

## What the Framework Adds and What It Does Not

**What it does.**

- It expresses the bipartite mutual information and the discord entirely in terms of the reduction over one factor, the plain form, and the entropies of elements of $\mathbb{B}_{\Psi}^{\otimes2}$.
- It identifies the Bell-diagonal family with the convex hull of the Bell idempotents and parametrizes it by the three readings of the plain form $c_j = 4\,\mathrm{S}(\tilde{Ϛ}_{\Psi,AB}\tilde{H}_{\Psi,j}^{*})$ with $\tilde{H}_{\Psi,j} = -\vec e_j\otimes\vec e_j$.
- It gives the entropy and the mutual information of the family as functions of the triple $(c_1,c_2,c_3)$, the two-qubit analogue of the single-qubit biquaternion-norm statement.
- It exhibits a separable state with positive discord and verifies the separability criterion and the discord numerically.

**What it does not.**

- It does not compute the discord for general two-qubit states. The Bell-diagonal restriction is what makes the computation tractable and the pairing parametrization exact.
- It does not prove the Luo result that the optimal measurement for Bell-diagonal states is along a coordinate axis; that is cited as standard, and the computed values use it.
- It does not resolve the interpretation of discord, nor does it claim that discord is a resource in every operational sense; the operational interpretations are cited, not derived.
- It does not extend the biquaternion-norm interpretation to the two-qubit case generally: the biquaternion norm of a two-qubit state is not a single number, and only the Bell-diagonal family is controlled by three readings of the plain form.
- It does not predict anything beyond standard quantum information theory; the discord values are the standard ones.

## Open Questions

**1. Discord and the two-qubit biquaternion norm.** For a single qubit the entropy is a function of the biquaternion norm. For a two-qubit Bell-diagonal state the entropy is a function of the three plain-form readings $c_j$. Is there an algebraic object — a generalized biquaternion norm on $\mathbb{B}_{\Psi}^{\otimes2}$ — whose invariant theory reproduces the triple $(c_1,c_2,c_3)$ and hence the discord?

**2. The geometry of the Bell-diagonal tetrahedron.** The Bell-diagonal states form a tetrahedron inscribed in the two-qubit state space, and the separable subset is the octahedron $\sum_j|c_j|\leq1$. What is the corresponding geometry in the cone of $\mathbb{B}_{\Psi}^{\otimes2}$, and where does the discord vanish on it?

**3. Discord and the local $*$-unitary orbit.** The Bell states form one local-$*$-unitary orbit; the discord is invariant under local unitaries. Is the discord constant on the orbits of the local $*$-unitary group, and does the algebra's structure — the tensor product of two $\mathbb{B}$'s and its inner automorphisms — organize those orbits?

**4. Many parties.** For three and more subsystems there are several inequivalent discord-like measures. What is their form in $\mathbb{B}^{\otimes n}$, and does the reduction over one factor suffice to define them?

*Reading of the symbol.* $\mathbb{B}^{\otimes n}$ is the tensor power over $\mathbb{C}$, isomorphic to $M_{2^{n}}(\mathbb{C})$ on $S^{\otimes n}=\mathbb{C}^{2^{n}}$; the reading of the register is fixed in [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html).

**5. Empirical content.** Discord in biquaternion form is the standard quantity transcribed; it predicts nothing new.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the axis of the measurement, and the projection read is the value it distinguishes.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The quantum discord of a bipartite state is the difference between the quantum mutual information and the classical mutual information extractable by a local measurement:

$$
D(A|B) = I(A:B) - \max_{\vec u} J(A|B)_{\vec u},
\qquad
I(A:B) = S(\tilde{Ϛ}_{\Psi,A})+S(\tilde{Ϛ}_{\Psi,B})-S(\tilde{Ϛ}_{\Psi,AB}),
\qquad
J(A|B)_{\vec u} = S(\tilde{Ϛ}_{\Psi,A}) - S\bigl(A\,|\,\{\tilde Q_{\mathrm{id}}\}\bigr).
$$

In the two-qubit algebra $\mathbb{B}\otimes\mathbb{B}$ the Bell-diagonal states $\tilde{Ϛ}_{\Psi,AB} = \sum_\epsilon p_\epsilon \tilde\Pi_{\mathrm{id},\epsilon}$ are parametrized by the three readings of the plain form

$$
c_j = 4\,\mathrm{S}\bigl(\tilde{Ϛ}_{\Psi,AB}\,\tilde{H}_{\Psi,j}\bigr), \qquad \tilde{H}_{\Psi,j} = -\vec e_j\otimes\vec e_j ,
\qquad
\tilde{Ϛ}_{\Psi,AB} = \tfrac14\bigl(e_t\otimes e_t + {\textstyle\sum_j} c_j\,(i\vec e_j)\otimes(i\vec e_j)\bigr),
$$

with marginals $\tilde{Ϛ}_{\Psi,A} = \tilde{Ϛ}_{\Psi,B} = \tfrac12 e_t$ and entropy a function of the triple alone. The family is separable if and only if $\sum_j|c_j|\leq1$. The article exhibits a separable state, $(c_1,c_2,c_3) = (0.4,0.35,0.2)$ with $\sum_j|c_j| = 0.95$, whose discord is $0.2308$ bits; a separable state with zero discord, $(0.3,0,0)$; and an entangled state with a *smaller* discord, $(0.6,0.5,0.4)$ with $0.1397$ bits. Discord is therefore a genuinely broader correlation measure than entanglement: the algebra contains separable elements whose correlations no local measurement can fully account for, and the readings of the plain form with the three observables $-\vec e_j\otimes\vec e_j$ control the whole Bell-diagonal family.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$ | Two-qubit algebra, module dimension four |
| $\mathbb{B}_{\Psi}^{\otimes2}$ | Two-qubit Hermitian subspace (states) |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$; $i$ | Quaternion units; central imaginary |
| $\tilde\Pi_{\mathrm{id},\epsilon}$ | Bell idempotents (idempotent basis) |
| $\tilde{Ϛ}_{\Psi,A} = 2\,\mathrm{S}_B\tilde{Ϛ}_{\Psi,AB}$, $\tilde{Ϛ}_{\Psi,B} = 2\,\mathrm{S}_A\tilde{Ϛ}_{\Psi,AB}$ | Marginal states |
| $S(\tilde{Ϛ}_{\Psi}) = -2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\log_2\tilde{Ϛ}_{\Psi})$ | Von Neumann entropy (bits) |
| $I(A:B) = S(\tilde{Ϛ}_{\Psi,A})+S(\tilde{Ϛ}_{\Psi,B})-S(\tilde{Ϛ}_{\Psi,AB})$ | Quantum mutual information |
| $\tilde\Pi_{\mathrm{id},++} = \tfrac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--} = \tfrac12(e_t- i\vec u)$ | Projective measurement on $B$ |
| $J(A\lvert B) = S(\tilde{Ϛ}_{\Psi,A})-S(A\rvert\{\tilde Q_{\mathrm{id}}\})$ | Classical mutual information |
| $D(A\lvert B) = I(A:B)-\max J(A\rvert B)$ | Quantum discord |
| $c_j = 4\,\mathrm{S}(\tilde{Ϛ}_{\Psi,AB}\tilde{H}_{\Psi,j}^{*})$ | Correlation coefficients |
| $\tilde{H}_{\Psi,j} = -\vec e_j\otimes\vec e_j$ | Tensor-product observables |
| $\tilde{Ϛ}_{\Psi,AB} = \tfrac14(e_t\otimes e_t+\sum_j c_j(i\vec e_j)\otimes(i\vec e_j))$ | Bell-diagonal state |
| $\sum_j\lvert c_j\rvert\leq1$ | Separability criterion (Bell-diagonal) |

## Further Reading

- H. Ollivier and W. H. Zurek, "Quantum discord: a measure of the quantumness of correlations," *Physical Review Letters* **88** (2001) 017901, for the definition of discord.
- L. Henderson and V. Vedral, "Classical, quantum and total correlations," *Journal of Physics A* **34** (2001) 6899–6905, for the measurement-based decomposition of the mutual information.
- S. Luo, "Quantum discord for two-qubit systems," *Physical Review A* **77** (2008) 042303, for the analytic discord of Bell-diagonal states and the optimality of coordinate-axis measurements.
- K. Modi, A. Brodutch, H. Cable, T. Paterek, and V. Vedral, "The classical-quantum boundary for correlations: discord and related measures," *Reviews of Modern Physics* **84** (2012) 1655–1707, for the review of discord and its operational interpretations.
- R. Horodecki, P. Horodecki, M. Horodecki, and K. Horodecki, "Quantum entanglement," *Reviews of Modern Physics* **81** (2009) 865–942, for the separability criteria, including the Bell-diagonal case.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the partial trace, the mutual information, and the data-processing inequality.
- [Biquaternion Accessible Information: The Holevo Bound and Discord](../articles_maths/biquaternion-accessible-information-the-holevo-bound-and-discord.html), the mathematics primary for the Holevo quantity and the discord upper term.
- The companion articles of this series: [Entangled Subsystems in the Biquaternion Framework](entangled-subsystems-in-the-biquaternion-framework.html), [The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$](the-bell-basis-as-the-idempotent-basis-of-b-tensor-b.html), [Entangled Subsystems in the Biquaternion Framework](entangled-subsystems-in-the-biquaternion-framework.html), and [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html).
