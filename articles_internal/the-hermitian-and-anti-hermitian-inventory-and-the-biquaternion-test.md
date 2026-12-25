# __The Hermitian and Anti-Hermitian Inventory, and the Biquaternion Test__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The corpus uses the words *Hermitian* and *anti-Hermitian* about six thousand times in the physics collection and about eighteen thousand times in the mathematical one. **The question of this note is narrower: which objects are meant, and is each one an element of the biquaternion algebra, an element of its tensor square, or neither?** The answer is worth a note because the second half of the question has a definite answer in every case and the corpus almost never gives it, while a reader who assumes it gets the wrong answer for the whole primordial action.

**The test, in one sentence.** An object passes at the first layer if it is an element of $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$; at the second if it is an element of $\mathbb{B}\otimes\mathbb{B}_{\mathrm{opp}}\cong M_4(\mathbb{C})$; and it fails if it is a form, an operator, a tensor of rank two or more, or a scalar. **A *biquaternion* is an element of $\mathbb{B}$ and of nothing else**, and the two layers are not interchangeable: $\dim_{\mathbb{R}}\mathbb{B}=8$ and $\mathbb{B}$ cannot host fifteen independent generators.

**The warning, stated once.** *Hermitian* is not a property of an object. It is a property of an object together with an involution or a form, and the corpus carries five distinct pairs under the one word. [The Operators of the Algebra](../articles_physics/the-operators-of-the-algebra.html) says it exactly: *"Hermiticity is not a property of an operator. It is a property of a pair, an operator and a form, and the algebra carries four forms."* Every row below therefore carries the pairing that makes it Hermitian, and a row without one is a defect.

**What this note is and is not.** It is an inventory with a classification, and it edits no article but itself. It does not re-derive the sector table, which belongs to [The Complex Four-Dimensional Space: Results Used in the Biquaternion Algebra](the-complex-four-dimensional-space-results-used-in-the-biquaternion-algebra.html), and it does not re-derive the general theory of the two halves, which belongs to [Hermitian and Anti-Hermitian Elements](../articles_maths/hermitian-and-anti-hermitian-elements.html).

## The Test, and the Theorem That Makes It Sharp

### The three layers

| layer | the space | real dimension | what lives there |
| --- | --- | --- | --- |
| $1$ | $\mathbb{B}\cong M_2(\mathbb{C})$ | $8$ | every element; $\mathbb{B}_{\Psi}\cong\mathrm{Herm}(2)$ and $\mathbb{B}_{\Phi}\cong i\,\mathrm{Herm}(2)$ |
| $2$ | $\mathbb{B}\otimes\mathbb{B}_{\mathrm{opp}}\cong M_4(\mathbb{C})$ | $32$ | $\Xi$; the fifteen $t_a$; the non-Abelian $F$; the left–right words $W_{\mu\nu}$ |
| $0$ | neither | — | forms, operators, $T_{\imath\jmath}$, $L_{\imath\jmath\rho}$, real scalars |

**The first line is an isomorphism of $\mathbb{C}$-algebras**, not an analogy, and it is what makes the test decidable: an element of $\mathbb{B}$ is a $2\times2$ complex matrix, and its class under the star is the class of that matrix under the conjugate transpose.

### Theorem 1 (the Hermitian split is the quaternion–biquaternion swap)

**The decomposition.** $\mathbb{H}=\mathbb{R}e_t\oplus\mathbb{R}^{3}$ is the scalar beside the pure quaternions, and $\mathbb{B}=\mathbb{H}\oplus i\mathbb{H}$ is the quaternions beside $i$ times them. The sector split cuts both summands:

$$
\mathbb{B}_{\Psi}=\mathbb{R}e_t\oplus i\,\mathbb{R}^{3},
\qquad
\mathbb{B}_{\Phi}=i\,\mathbb{R}e_t\oplus\mathbb{R}^{3}.
$$

**Proof.** $\mathbb{B}_{\Psi}$ is the fixed space of the star, which is real on $e_t$ and conjugates the vector coefficients, so a Hermitian element is $q_te_t+i\vec q'$ with $q_t$ and $\vec q'$ real; that is $\mathbb{R}e_t\oplus i\mathbb{R}^3$. The star negates $i e_t$ and negates the real vector part, so $\mathbb{B}_{\Phi}=\mathrm{span}_{\mathbb{R}}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$. ∎

**Corollary 1a (the quaternionic content of each sector).** $\mathbb{B}_{\Psi}\cap\mathbb{H}=\mathbb{R}e_t$ and $\mathbb{B}_{\Phi}\cap\mathbb{H}=\mathbb{R}^{3}$. **The Hermitian sector's quaternionic part is one real dimension — the scalar slot, which is the time slot of a four-vector and the normalisation slot of a state; the material sector's is three, the spatial part.** The two shares add to the four of $\mathbb{H}$.

**Corollary 1b (the Minkowski signature is the split).** For $\tilde Q=iq'_te_t+\vec q$ the natural norm is $\langle\tilde Q\rangle_{\natural}=-{q'_t}^{2}+\lvert\vec q\rvert^{2}$, so the inertia $(1,3)$ of the algebra on the material sector is the statement that one coefficient is imaginary and three are real. **The minus of relativity is Corollary 1a read through the norm**, not an independent convention.

**Corollary 1c (no Hermitian element with a vector part is a quaternion).** A quaternion has four real coefficients; a Hermitian element has a real scalar and a purely imaginary vector. Both hold only when the vector part vanishes. **Hence $\mathbb{B}_{\Psi}\cap\mathbb{H}=\mathbb{R}e_t$: the only Hermitian elements that are genuine quaternions are the real multiples of the unit.** Symmetrically, **the anti-Hermitian elements that are genuine quaternions are exactly the real pure quaternions $\mathbb{R}^{3}$** — the rotation generators and the bivectors.

**Corollary 1d (the two sectors are $\mathrm{Herm}(2)$ and $i\,\mathrm{Herm}(2)$).** With $\mathsf{M}_2(e_t)=I_2$, $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, the images are $\mathsf{M}_2(\mathbb{B}_{\Psi})=\mathrm{Herm}(2)$ and $\mathsf{M}_2(\mathbb{B}_{\Phi})=i\,\mathrm{Herm}(2)$. **So "Hermitian biquaternion" and "qubit observable" are one object, and "anti-Hermitian biquaternion" and "$i$ times a qubit observable" are one object.** Every row of the inventory below is an instance of one of these two.

### The five meanings of the word

| # | the pairing | Hermitian means | where it is used |
| --- | --- | --- | --- |
| $1$ | the star ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ on $\mathbb{B}$ | $\tilde Q^{*}=\tilde Q$ | every element of the physics inventory |
| $2$ | the conjugate transpose on $M_4(\mathbb{C})$ | $M^{\dagger}=M$ | $\Xi$, $t_a$, $F_{a,\imath\jmath}$ |
| $3$ | the Hilbert–Schmidt form on operators, $\langle X,Y\rangle_{\mathrm{HS}}=2\,\mathrm{Sc}(X^{*}Y)$ | $X^{\dagger}=X$ | $L(\tilde Q)$, $R(\tilde Q)$, $\mathrm{Hp}_{\tilde Q}$, $J=L_{ie_t}$ |
| $4$ | a Hermitian form on a module or a Clifford module | $\langle X a,b\rangle=\langle a,X^{*}b\rangle$ | the mathematical collection's adjoint articles |
| $5$ | *the Hermitian representative* of a material element | $A\in\mathbb{B}_{\Phi}\mapsto iA\in\mathbb{B}_{\Psi}$ | the review's "what is observed" |

**Sense 5 is a convention and not a pairing, and it is the one most easily misread.** It says that the object observed is anti-Hermitian and the observable is $i$ times it. It never says that $A$ itself is an observable.

## The Base Inventory

The eight real units, and nothing else, generate every row below. **The class of a sum is read off the classes of its terms, and $\mathbb{R}$-linear combinations preserve a class while $i$ exchanges the two.**

| element | class | layer | quaternion? | note |
| --- | --- | --- | --- | --- |
| $e_t$ | Hermitian | $1$ | **yes**, real scalar | the unit; the only Hermitian quaternion |
| $i e_t$ | anti-Hermitian | $1$ | no, central imaginary | the phase generator; the Feynman $i\epsilon$ |
| $\vec e_{\imath}$ | anti-Hermitian | $1$ | **yes**, real pure quaternion | rotation generator; spin-1 carrier |
| $i\vec e_{\imath}$ | Hermitian | $1$ | no, $i$ times a quaternion | boost generator; spin observable; $(i\vec e_{\imath})^{2}=+e_t$ |

**The fourth row is the whole of the difficulty.** $i\vec e_{\imath}$ is Hermitian, has spectrum $\pm1$, and is the element the corpus calls both the spin and the boost. **It is a biquaternion, and it is not a quaternion**: its coefficients are pure imaginary. A reader who takes "biquaternion" to mean "quaternion" will classify the entire informational sector as something it is not.

## The Physics Inventory, by Role

**Every row is an element of $\mathbb{B}$ unless the layer column says otherwise.** The source column names the article where the statement is made; a row marked *derived* is computed here from the classes of its terms.

### Coordinates, momenta and the gradient

| object | class | layer | quaternion? | source |
| --- | --- | --- | --- | --- |
| $\tilde R_{\Phi}=ir'_te_t+\vec r_{\Phi}$ | anti-Hermitian | $1$ | part: position is a quaternion, $ir'_t$ is not | four-vectors |
| $\tilde P_{\Phi}=iE e_t+\vec p$ | anti-Hermitian | $1$ | part: momentum is a quaternion, energy is not | four-vectors |
| $i\tilde P_{\Phi}$ (its Hermitian representative) | Hermitian | $1$ | no | derived, sense 5 |
| $\tilde\nabla_{\Phi}=\sum_{\imath}e_{\imath}\frac{\partial}{\partial r_{\imath}}$ | **neither** | $1$ | **yes**, a real quaternion with scalar and vector parts | operator conventions |
| $\Box_{\Phi}=\Delta_{\Phi}-\frac{\partial^{2}}{\partial{r'_t}^{2}}$ | scalar operator | $0$ | no, not an element | operator conventions |
| $d^{4}r_{\Phi}$ | measure | $0$ | no | complete action |

**The gradient is the row that breaks the binary.** $\tilde\nabla_{\Phi}=\partial_t+\vec\nabla$ is a *real* quaternion — real scalar part plus real vector part — and it is therefore neither Hermitian nor anti-Hermitian. **It is the one named object of the material calculus that is a genuine quaternion and belongs to neither half**, because it is the one that carries a real coefficient on both $e_t$ and $\vec e_{\imath}$; and that is why the corpus never assigns it a sector glyph while it assigns one to $\tilde P_{\Phi}$.

**The spectrum of the four-momentum is the mathematical corpus's anti-Hermitian theorem.** For $\tilde P_{\Phi}$ the characteristic equation gives $\eta_{\pm}=i(E\pm\lvert\vec p\rvert)$: **purely imaginary eigenvalues, symmetric about zero**, which is exactly [The Spectral Theorem: the Anti-Hermitian Case](../articles_maths/the-spectral-theorem-the-anti-hermitian-case-and-the-two-imaginary-eigenvalues.html). Under the Hermitian representative the two eigenvalues become $-(E)\pm\lvert\vec p\rvert$ and their product is $m^{2}$ — **the mass shell is the determinant of the Hermitian representative of the four-momentum**, and it is positive where the norm of $\tilde P_{\Phi}$ is $-m^{2}$.

### The field strength, and the one object that straddles the split

| object | class | layer | quaternion? | source |
| --- | --- | --- | --- | --- |
| $\tilde F=i\vec E-\vec B$ | **mixed**, $\mathbb{B}_{V}$ | $1$ | no, complex vector | Maxwell; electromagnetism in media |
| $i\vec E$ | Hermitian | $1$ | no | electromagnetism in media |
| $-\vec B=-Z\vec H$ | anti-Hermitian | $1$ | yes, real pure quaternion | electromagnetism in media |

**The electromagnetic field strength is the only named physical object of the algebra that is exactly half in each sector**, and the corpus says so: *"The split into the two sectors is structural and does not depend on the medium: $i\vec E$ lies in $\mathbb{B}_{\Psi}$ and $-\vec B=-Z\vec H$ lies in $\mathbb{B}_{\Phi}$."* It has no scalar part, so it is a pure vector; it is neither Hermitian nor anti-Hermitian; and its two halves are the two sectors.

| object | class | layer | quaternion? | source |
| --- | --- | --- | --- | --- |
| $\tilde L=\tfrac12\sum L_{\imath\jmath}e^{\natural}_{\imath}e_{\jmath}$ | anti-Hermitian | $1$ | **yes**, a real pure quaternion | Noether |
| $T_{\imath\jmath}$ | rank two | $0$ | **no** — "cannot be one biquaternion" | Noether |
| $L_{\imath\jmath\rho}$ | rank three | $0$ | **no** — "not a biquaternion and not even a single bilinear" | Noether |

**$\tilde L$ is the cleanest case in the corpus.** Six real numbers $L_{\imath\jmath}$, one bivector, one real pure quaternion, anti-Hermitian, and it packs the three boost charges with $\vec r\times\vec p$ into three numbers. **The packing is Corollary 1c and it is also obstruction O22**: the algebra cannot tell the self-dual from the anti-self-dual part, so half of the six components is lost on the way in. The rank-two and rank-three tensors fail the test because a tensor of rank $r$ needs $r$ indices and an element has none; **the corpus states both failures explicitly**, and they are the sharpest "cannot" cases in the physics collection.

### States and observables

| object | class | layer | quaternion? | source |
| --- | --- | --- | --- | --- |
| $\tilde\varrho_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ | Hermitian, positive, trace $1$ | $1$ | no | states and observables |
| $\tilde H_{\Psi}=h_te_t+i\vec h_{\Psi}$ | Hermitian | $1$ | no, unless $\vec h=0$ | quantum physics |
| $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_k$ | Hermitian | $1$ | no | $g-2$; Stern–Gerlach |
| $\alpha=i\vec u$ (pointer observable) | Hermitian | $1$ | no | decoherence |
| $\tilde\Xi\tilde Q_{\mathrm{id}}$ (state vector) | neither | $1$ | no | states and observables |

**$\tilde\varrho_{\Psi}$ is the only row of the whole inventory whose Hermiticity is joined to positivity and normalisation**, and the join is a statement about the norm: $\langle\tilde\varrho_{\Psi}\rangle_{\natural}=\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})$, so positivity is $\langle\tilde\varrho\rangle_{\natural}\ge0$ and the Bloch ball is the $N\ge0$ slice. **A Hermitian element is an observable; a Hermitian element of non-negative norm and trace one is a state.** The inventory must keep the two apart, and the primordial action does not.

### Generators, rotors and insertions

| object | class | layer | quaternion? | source |
| --- | --- | --- | --- | --- |
| $\vec e_{\imath}$ (rotation) | anti-Hermitian | $1$ | **yes** | four-vectors |
| $i\vec e_{\imath}$ (boost, in the state's own bracket) | Hermitian | $1$ | no | four-vectors |
| $\tfrac12 e^{\natural}_{\imath}e_{\jmath}$ (bivector generator) | anti-Hermitian | $1$ | **yes** | Noether |
| $i e_t$ (central phase, $i\epsilon$) | anti-Hermitian | $1$ | no | path integral |
| $\tilde U_{\Psi,\mathrm b}$ (boost rotor) | Hermitian, unit natural norm | $1$ | no | special elements |
| $\tilde U_{\mathrm{lor}}$ (general rotor) | neither | $1$ | no | special elements |
| $-i\vec e_z$ (chirality operator, right multiplication) | Hermitian | $1$ | no | EDM |
| $-\vec e_{\imath}$ (EDM insertion) | anti-Hermitian | $1$ | **yes** | EDM |
| $i\vec e_{\imath}$ (magnetic insertion) | Hermitian | $1$ | no | EDM |

**The two "boost generators" of the corpus are not the same object, and the inventory must separate them.** $\tfrac12e^{\natural}_{\imath}e_{\jmath}$ is a real bivector: anti-Hermitian, a genuine quaternion, and it generates the boost by the **commutator** on $\mathbb{B}_{\Phi}$. $i\vec e_{\imath}$ is Hermitian, not a quaternion, and it generates the boost by the **anticommutator**. They differ by the central $i$ and by the product that is used, and both are called *the boost generator*. **Only the first is in the material sector's own Lie algebra; only the second is $2\pi$ times the spin.** A statement about "the boost generator" that does not say which is the one cited in the earlier turns of this audit.

**The EDM article is the one place that puts the two classes side by side on purpose**: the electric insertion multiplies by $-\vec e_{\imath}$ (anti-Hermitian, material) and the magnetic by $i\vec e_{\imath}$ (Hermitian, informational), and the explicit $i$ of the Lagrangian is there to convert one into the other. **It is the cleanest demonstration in the corpus that the Hermitian class is a physical quantum number in its own right** — here, the CP-odd coefficient.

### Dissipation and the effective generator

| object | class | layer | quaternion? | source |
| --- | --- | --- | --- | --- |
| $\tilde\Gamma=\tilde\Gamma^{*}\ge0$ (damping) | Hermitian, positive | $1$ | no | energy and information |
| $G=-\tfrac12\tilde\Gamma-i\tilde H_{\Psi,\mathrm{ham}}$ | **neither** | $1$ | no | energy and information |
| $G_1=i\vec e_x$ (modular boost generator) | Hermitian | $1$ | no | Unruh; Hawking |
| $J=L_{ie_t}$ (the complex structure) | anti-Hermitian **operator** | $0$ | no, an endomorphism | algebra conventions |

**$G$ is the second object that is exactly half in each half** — its Hermitian part is $-\tfrac12\tilde\Gamma$ and its anti-Hermitian part is $-i\tilde H_{\Psi,\mathrm{ham}}$ — and the corpus uses the split to separate decay from evolution. **$J=L_{ie_t}$ is the canonical case of the operator trap**: it is $L_{ie_t}$ and not $ie_t$, it is anti-Hermitian for the Hilbert–Schmidt form because $L(\tilde Q)^{\dagger}=L(\tilde Q^{*})$ and $(ie_t)^{*}=-ie_t$, and **there is no element of $\mathbb{B}$ that is the complex structure** — the element $ie_t$ is a generator, the operator is the multiplication.

### The second layer: the primordial action

| object | class | layer | quaternion? | source |
| --- | --- | --- | --- | --- |
| $\Xi$ (the scalar, Hermitian $4\times4$) | Hermitian | $2$ | **no** | scalar content |
| $t_a$, $A_{a,\imath}$ (the fifteen connections) | Hermitian, $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ | $2$ | **no** | complete action |
| $F_{a,\imath\jmath}$ (non-Abelian field strength) | Hermitian | $2$ | **no** | matrix rung |
| $W_{\mu\nu}=L(e_{\mu})R(e_{\nu})$, the fifteen words | **frame-dependent**; six antisymmetric and nine symmetric in the plain frame | $2$ (operators) | no | counts of the fifteen |
| $L(\tilde Q)$ | Hermitian iff $\tilde Q$ Hermitian | $2$ (operator) | no | matrix representations |

**This is the table that decides the question "is the primordial action written in biquaternions".** The carrier is $\mathbb{B}$, the exponent is central, and the measure is material — but **every Hermitian object inside the density lives at layer two**: $\Xi$ is a $4\times4$, the fifteen connections are $4\times4$, and the non-Abelian $F$ is $4\times4$. The corpus builds the fifteen as $i$ times the fifteen words $W_{\mu\nu}=L(e_{\mu})R(e_{\nu})$, which are *operators on* $\mathbb{B}$ and not elements of it, and $\mathbb{B}$ is eight real dimensional and cannot hold fifteen independent objects.

**The contrast that matters is between the two field strengths.** $\tilde F=i\vec E-\vec B$ is a layer-one element, mixed, and it straddles the sectors. $F_{a,\imath\jmath}$ is a layer-two Hermitian matrix. **They share a name, a symbol and a physical role, and they are not the same kind of object**; an article that says "the field strength is a Hermitian element of the algebra" is true of the second only in the sense of layer two.

**$L(\mathbb{B}_{\Psi})$ is the bridge between the layers, and it is thin.** $L(\tilde Q)^{\dagger}=L(\tilde Q^{*})$ makes $L$ a $\ast$-homomorphism, so a Hermitian element of $\mathbb{B}$ becomes a Hermitian $4\times4$ (verified numerically: residual $0$ on random elements). **The image of the whole informational sector is a four-real-dimensional plane inside the sixteen of $\mathrm{Herm}(4)$** — the algebra's own observables, sitting as a 4-plane in the primordial field's observable space, and the remaining twelve directions are reached by no left multiplication at all.

## The Mathematical Inventory, by Type

**The mathematical collection states the general theory and the physics collection states instances of it.** The rows below are the types; each has its own article, and the count of articles is large because the same theorem is proved over each algebra in the category.

| type | object | layer | quaternion? | article |
| --- | --- | --- | --- | --- |
| the two halves | $H(A)=\{x:x^{*}=x\}$, $S(A)=\{x:x^{*}=-x\}$ | any | — | Hermitian and Anti-Hermitian Elements |
| the two structures | $x\circ y$ (Jordan) on $H(A)$; $[x,y]$ (Lie) on $S(A)$ | any | — | idem; The Hermitian Jordan Algebra |
| mixed parity | $hs+sh\in S(A)$, $hs-sh\in H(A)$ for $h$ Hermitian, $s$ anti-Hermitian | any | — | idem |
| Hermitian squares | $xx^{*}=x\star x$, and the positive cone they generate | any | — | Hermitian Squares and the Algebraic Positive Cone |
| idempotents | Hermitian idempotents, the corners and the pieces | $1$ | a projector is a Hermitian element | [Hermitian Idempotents and the Peirce Decomposition](../articles_maths/hermitian-idempotents-and-the-peirce-decomposition.html) |
| spectral theorem, $H$ | real eigenvalues, the **sphere of idempotents** | $1$ | — | The Spectral Theorem: the Hermitian Case |
| spectral theorem, $S$ | purely imaginary eigenvalues | $1$ | — | The Spectral Theorem: the Anti-Hermitian Case |
| the Hermitian pair | $\mathrm{Hp}_{\tilde Q}(\tilde X)=\tilde Q\tilde X\tilde Q^{*}$ | $2$ (operator) | no | The Hermitian Pair of Operators Acting on Two Sides |
| derivations | $\mathrm{ad}_{v}=L_v-R_v$ for $v$ real vector, anti-Hermitian, $\mathfrak{su}(2)$ | $2$ (operator) | no | The Anti-Hermitian Derivations of the Biquaternion Algebra as $\mathfrak{su}(2)$ |
| the $\mathrm{SU}(4)$ derivations | the anti-Hermitian derivations as $\mathfrak{su}(4)$ | $2$ (operator) | no | The Anti-Hermitian Derivations of $M_4(\mathbb{C})$ as $\mathfrak{su}(4)$ |
| spin one | the vector part $\mathbb{R}^{3}$, closed inside $\mathbb{B}_{\Phi}$ | $1$ | **yes** | The Spin-One Anti-Hermitian Subspace |
| split biquaternions | the $\Psi$ and $\Phi$ subspaces over $\mathbb{R}\oplus\mathbb{R}$ | $1$ | — | Split-Biquaternion Hermitian Subspace |
| adjoints | Hermitian adjoint on a Clifford module, the twisted $J$-representation | $2$ | no | Adjoints on a Clifford Module; Krein–von Neumann Algebras |
| Hermitian analysis | the conjugate Cauchy–Riemann operator, Hermitian Fueter theory | $1$–$2$ | — | Hermitian Quaternionic Analysis; Hermitian Fueter Theory |

**Two rows of this table are the physics collection's own theorems stated first.** The sphere of Hermitian idempotents is the Bloch sphere, and the anti-Hermitian imaginary spectrum is the four-momentum's $\eta_{\pm}=i(E\pm\lvert\vec p\rvert)$. **The physics articles derive both independently and never cite them**, which is the pattern this note is written to record.

**The derivations are the trap of the mathematical collection.** $\mathrm{ad}_v$ is anti-Hermitian *for the Hermitian form* and its indexing element $v$ is anti-Hermitian — two anti-Hermitian objects, one an operator and one an element, in one sentence. **The class of the operator is not the class of its parameter**, and the two are separated only by the word *derivation*.

## The Verdicts

**The three answers, with the population of each.**

**Yes, at layer one — a biquaternion.** $e_t$, $ie_t$, $\vec e_{\imath}$, $i\vec e_{\imath}$; $\tilde R_{\Phi}$ and $\tilde P_{\Phi}$ (anti-Hermitian) with their Hermitian representatives (Hermitian); $\tilde H_{\Psi}$, $\tilde\varrho_{\Psi}$, $\tilde S_{\Psi,k}$, $\alpha=i\vec u$, $i\vec E$, $\tilde\Gamma$ (Hermitian); $-\vec B$, $\tilde L$, $\vec e_{\imath}$, $\tfrac12e^{\natural}_{\imath}e_{\jmath}$, $-\vec e_{\imath}$ (anti-Hermitian); $\tilde F$ and $G$ (mixed); $\tilde U_{\Psi,\mathrm b}$, $-i\vec e_z$, $G_1$ (Hermitian); $\tilde\nabla_{\Phi}$ (neither). **All of these are elements of $\mathbb{B}$ and are biquaternions. Of them, only $\vec e_{\imath}$, $\tfrac12e^{\natural}_{\imath}e_{\jmath}$, $-\vec B$, $-\vec e_{\imath}$, $\tilde L$ and $\tilde\nabla_{\Phi}$ are quaternions, and only $\tilde\nabla_{\Phi}$ is a quaternion of neither class.**

**Yes, at layer two — a biquaternion of biquaternions.** $\Xi$, the fifteen $t_a$ and $A_{a,\imath}$, $F_{a,\imath\jmath}$, the fifteen words $W_{\mu\nu}$, and the operator $L$ applied to anything. **These are elements of $\mathbb{B}\otimes\mathbb{B}_{\mathrm{opp}}\cong M_4(\mathbb{C})$, and they are not elements of $\mathbb{B}$.** The distinction is not pedantry: $\dim_{\mathbb{R}}\mathbb{B}=8$, the fifteen need fifteen independent directions, and the corpus's own count, $16-1=15$, is taken on the *carrier* of $\mathbb{B}$ and not on $\mathbb{B}$.

**No — not a biquaternion at all.** The forms $H(\cdot,\cdot)$, $\langle\cdot,\cdot\rangle_{*}$, $\langle\cdot\rangle_{\natural}$, the Hilbert–Schmidt form; the operators $L$, $R$, $\mathrm{Hp}$, $\mathrm{ad}_v$, $J=L_{ie_t}$; the tensors $T_{\imath\jmath}$ (rank two) and $L_{\imath\jmath\rho}$ (rank three); the measure $d^{4}r_{\Phi}$; the scalars $S$, $\mathcal{S}$, $h$, $\mu_{\Xi}$, $\lambda_{a}$; and the metric $\delta_{\imath\jmath}$ and the weight $\varepsilon_{\imath}$. **A form pairs two elements and is not one; an operator acts on an element and is not one; a tensor of rank $r\ge2$ has the wrong dimension; a scalar is a coefficient.**

**The single test, applied to all of them.** *Is the object a $2\times2$ complex matrix with a definite class under the conjugate transpose?* If yes it is a biquaternion and the corpus's sector is the class. If it is a $4\times4$ it is layer two. If it is a map or a number it is neither. **No object in the corpus needs a fourth answer.**

## Remarks

**1. "Hermitian" without a pairing.** A large number of collisions. The worst are the operator statements — *"the generator is anti-Hermitian, so the exponential is unitary"* — which are true for the Hilbert–Schmidt form and false for the natural norm, and the corpus states the qualifier once and then relies on the reader. **Every such sentence needs the form named.**

**2. Two objects named *the boost generator*.** $i\vec e_{\imath}$ (Hermitian, $=2\pi\tilde S_{\Psi,k}$, not a quaternion) and $\tfrac12e^{\natural}_{\imath}e_{\jmath}$ (anti-Hermitian, a real quaternion, the $\mathfrak{so}(1,3)$ generator). **They differ by $i$ and by the product used, commutator against anticommutator.** A search for "the boost generator" returns both, and no article disambiguates them.

**3. "Hermitian element of the algebra" at layer two.** [A Matrix-Valued Charge Cannot Be Contracted](../articles_physics/a-matrix-valued-charge-cannot-be-contracted-three-couplings-and-the-operation-the-matrix-rung-uses-instead.html) writes that the field strength "is $\mathbb{F}$, a Hermitian element of the algebra". **$\mathbb{F}$ is a $4\times4$; the algebra $\mathbb{B}$ is $M_2$; the sentence is true only at layer two.** In [the counts](../articles_physics/the-counts-of-the-fifteen-sixteen-cells-six-pairs-twelve-arrays-fifteen-generators.html) the sentence "the algebra is the traceless anti-Hermitian part" is a description of the Lie algebra $\mathfrak{su}(4)$ of $M_4$ and not of $\mathbb{B}$. **The word *algebra* is doing two jobs in one collection.**

**4. $\Xi$ is a state's type and never a state's value.** $\Xi$ is Hermitian, so its class is right; at the declared vacuum $\langle\Xi\rangle=vD$ with $D=\mathrm{diag}(-3,1,1,1)$ the trace is zero and one eigenvalue is negative, so the object is not positive and not of trace one. **It is an observable-valued field, not a state**, and no normalisation $\mathrm{Sc}(\tilde\varrho)\neq0$ is available from it.

**5. The product of two Hermitian elements is not Hermitian.** $(i\vec e_x)(i\vec e_y)=-\vec e_z$ is anti-Hermitian, so $\mathbb{B}_{\Psi}\mathbb{B}_{\Psi}\not\subseteq\mathbb{B}_{\Psi}$; the correct bilinear operations are the Jordan product $\circ$ and the commutator. **This is obstruction O15 in the physics collection and the Jordan/Lie theorem in the mathematical one, and it is one fact.** Its consequence for the inventory is that a product of two observables is not an observable and **the sector label of a product is read from the products, never from the factors.**

**6. $\mathbb{B}_{\Psi}$ is a real vector space.** $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$, so no non-zero Hermitian element is $i$ times a Hermitian element and the Hermitian sector is not a complex Hilbert space. **This is obstruction O16**, and it is the reason the physics collection never writes $\mathbb{C}^2$ for the state space.

**7. The character-two failure is in the mathematical collection only.** Over a ring with $2=0$ the two halves coincide and $S(A)=H(A)$; over $\mathbb{Z}/4$ every element is already Hermitian. **The physics collection works over $\mathbb{R}$ and $\mathbb{C}$, where the halving is available, so the failure never bites — but a reader coming from the general articles will look for it and not find it stated.**

**8. The split biquaternions are a separate case and are not this one.** Over $\mathbb{B}_{\mathrm{spl}}$ the $\Psi$ and $\Phi$ subspaces have their own bases and their own articles, and the classes are relative to a different involution. **A statement transported from $\mathbb{B}$ to $\mathbb{B}_{\mathrm{spl}}$ without checking the involution is the characteristic error of that section of the mathematical collection.**

**9. The fifteen words are not all of one class in the plain frame, and the corpus's count does not notice.** The counts article builds the fifteen as $iW_{\mu\nu}$ with $W_{\mu\nu}=L(e_{\mu})R(e_{\nu})$, $W_{tt}=\mathrm I_4$ deleted. **Computed in the plain frame $\mathcal{E}=(e_t,\vec e_x,\vec e_y,\vec e_z)$ as $4\times4$ real matrices on $\mathbb{H}$, six of the words are antisymmetric ($W_{t\imath}$ and $W_{\imath t}$) and nine are symmetric (both indices spacelike).** Since a real symmetric matrix is Hermitian and a real antisymmetric one is anti-Hermitian, **$iW_{\mu\nu}$ is Hermitian for six of the fifteen and anti-Hermitian for nine.** The claim that all fifteen are Hermitian therefore rests on the frame change to the axis-free display, and that change, $C_{\Pi}$ of the matrix conventions, **satisfies $C_{\Pi}^{\dagger}C_{\Pi}=\tfrac12\mathrm I$ and is not orthogonal**, so it does not preserve transposition. **Either the fifteen in the axf frame are not related to the plain ones by a similarity that preserves the class, or the statement "the fifteen are Hermitian" is a convention about the trace form and not about the dagger.** The inventory records the plain-frame count as measured; a reader who needs the class of a specific generator should not take it from the word *Hermitian* alone.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $H(A)$, $S(A)$ | the Hermitian and anti-Hermitian elements, the fixed and anti-fixed sets of the involution |
| $\mathbb{B}_{\Psi}\cong\mathrm{Herm}(2)$ | the Hermitian sector, $\mathbb{R}e_t\oplus i\mathbb{R}^{3}$ |
| $\mathbb{B}_{\Phi}\cong i\,\mathrm{Herm}(2)$ | the anti-Hermitian sector, $i\mathbb{R}e_t\oplus\mathbb{R}^{3}$ |
| $i\vec e_{\imath}$ | Hermitian, spectrum $\pm1$: the spin, the boost generator in the state's bracket, $i$ times a quaternion |
| $\tfrac12e^{\natural}_{\imath}e_{\jmath}$ | anti-Hermitian, a real bivector: the $\mathfrak{so}(1,3)$ generator, a genuine quaternion |
| $\tilde F=i\vec E-\vec B$ | the Abelian field strength, layer one, mixed: $i\vec E\in\mathbb{B}_{\Psi}$, $-\vec B\in\mathbb{B}_{\Phi}$ |
| $F_{a,\imath\jmath}$ | the non-Abelian field strength, layer two, Hermitian $4\times4$ |
| $L(\tilde Q)$ | left multiplication, a $4\times4$ operator; $L(\tilde Q)^{\dagger}=L(\tilde Q^{*})$ |
| layer $1$ / layer $2$ / $0$ | element of $\mathbb{B}$ / element of $\mathbb{B}\otimes\mathbb{B}_{\mathrm{opp}}\cong M_4(\mathbb{C})$ / neither |

## Where Each Row Is Stated

- The sector table, the six subspaces and the four conjugations: [The Complex Four-Dimensional Space: Results Used in the Biquaternion Algebra](the-complex-four-dimensional-space-results-used-in-the-biquaternion-algebra.html).
- The general theory of the two halves, the Jordan and Lie structures, the mixed parity rules: [Hermitian and Anti-Hermitian Elements](../articles_maths/hermitian-and-anti-hermitian-elements.html).
- The four-momentum, its spectrum and the interval: [Four-Vectors and the Interval](../articles_physics/four-vectors-and-the-interval.html).
- The field strength and the $E$/$B$ split: [Maxwell's Equations in the Biquaternionic Formulation](../articles_physics/maxwells-equations-in-the-biquaternionic-formulation.html), [Electromagnetism in Media](../articles_physics/electromagnetism-in-media-the-local-complex-structure-at-work.html).
- The states and observables: [States, Observables and the Born Weight](../articles_physics/states-observables-and-the-born-weight.html).
- The insertions and the chirality operator: [The Electric Dipole Moment and the Biquaternion Anti-Hermitian Structure](../articles_physics/the-electric-dipole-moment-and-the-biquaternion-anti-hermitian-structure.html).
- The damping and the effective generator: [Energy and Information](../articles_physics/energy-and-information-four-conservation-laws-from-one-identity.html).
- The second layer and the fifteen: [The Counts of the Fifteen](../articles_physics/the-counts-of-the-fifteen-sixteen-cells-six-pairs-twelve-arrays-fifteen-generators.html), [The Complete Action of the Primordial Model](../articles_physics/the-complete-action-of-the-primordial-model-the-integral-of-the-density.html).
- The obstructions O15, O16 and O22: [What the Biquaternion Algebra Cannot Do](../articles_physics/what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.html).
- The two spectral theorems: [the Hermitian case](../articles_maths/the-spectral-theorem-the-hermitian-case-and-the-sphere-of-idempotents.html), [the anti-Hermitian case](../articles_maths/the-spectral-theorem-the-anti-hermitian-case-and-the-two-imaginary-eigenvalues.html).
- The operators and their adjoints: [The Hermitian Pair of Operators Acting on Two Sides](../articles_maths/the-hermitian-pair-of-operators-acting-on-two-sides.html), [The Anti-Hermitian Derivations of the Biquaternion Algebra as $\mathfrak{su}(2)$](../articles_maths/the-anti-hermitian-derivations-of-the-biquaternion-algebra-as-su2.html).
