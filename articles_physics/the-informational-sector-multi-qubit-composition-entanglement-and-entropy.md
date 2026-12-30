# __The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy__

----> <a href="../articles_physics_simplified/the-informational-sector-multi-qubit-composition-entanglement-and-entropy_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**What this article is.** The many-system extension of the one-system construction. *The Promotion* builds one carrier's state space out of a bracket; *From the Fluid Equations to the Thermodynamic Equations* builds one carrier's entropy out of a state, both in Material Physics. Both are statements about **one** system. This article states what happens when the system is two, and the answer is not a second copy of either: it is a tensor product, a reduction, three obstructions, and an entropy that measures the failure of the product to be a product.

**Scope and division of labour.** This article is the physical adaptation of the Part VIII biquaternion core: the algebraic statements and proofs live in the biquaternion *Informational Theory on Biquaternions* series, while the physical interpretation, model instances, status ledger and numerical checks are here.

**The claim, in three parts.**

1. **Composition is a module operation, not an element operation.** The state of one qubit is an element of $\mathbb{B}$ with three real parameters. The state of two is an element of $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}\cong M_4(\mathbb{C})$ with fifteen, and the algebra's own Hermitian slice has four. So two systems leave the algebra for its tensor power, and the *module* is what composes.
2. **Three obstructions survive the product, and they are the whole of the structure.** The partial star does not descend to the quotient, so no per-subsystem sector label exists; the four strata collapse to a single global distinction ($2^{n-1}$ for $n$ factors); the positivity of a two-qubit state is selected by the character condition $\epsilon_1\epsilon_2\epsilon_3=+1$; and the bit that the label would have carried is frozen rather than lost, as the central involution $\mathsf J=i\otimes i$.
3. **Entropy is then the measure of the reduction.** The partial trace is blind to the sign; the concurrence is a quadratic form of inertia $(2,2)$ and not an expectation; monogamy is the statement that the entanglement of one marginal plus its mixedness fills the unit Bloch ball; strong subadditivity is strict by one bit on GHZ; and the area law is the statement that the cut, not the region, sets the count.

**What is used and what is new.** The one-system construction — states, observables, the Born weight, the two sectors — is the corpus's. The tensor product $\mathbb{B}\otimes_{\mathbb{R}}\mathbb{B}=\bigoplus$ of two matrix algebras is the mathematics corpus's. What this article does is put the two together in one place, at the address where a reader meets the many-system question for the first time, and state which of the resulting facts are the framework's and which are standard quantum information restated.

**The strongest objection, stated first.** All of it is standard: $\mathbb{B}\cong M_2(\mathbb{C})$, so every statement here is a statement about density matrices, and the biquaternion letters are decoration. The objection is right about the mathematics and wrong about the ledger. Two of the statements below are not standard: the **antilinear obstruction** (§*The Antilinear Obstruction*) proves that no per-subsystem sector label survives the complex tensor product, and the **corner collapse** (§*The Corner Collapse*) is an identity about which of the $2^n$ sector corners survive a tensor product. Everything else is standard and is labelled as such, one section at a time, because a construction that does not say which of its parts are borrowed cannot be checked.

**Why this article is here.** It is the first article of *Registers*, and it needs two things: a product needs a state space (*The Promotion*, §*The Ladder and the State Space*, in Material Physics) and an entropy for a part needs an entropy for the whole ([Von Neumann Entropy and the Biquaternion Norm](von-neumann-entropy-and-the-biquaternion-norm.html)). Nothing earlier in this category has both.

**The order.** *The Object That Composes* fixes the parameter count. *The Complex Tensor Product* fixes the algebra and its dimension. *The Three Obstructions* proves the antilinear obstruction and the corner collapse, derives the sign condition, and constructs the frozen bit. *The Reduction* treats the partial trace and the concurrence. *The Bell Basis* reads the four idempotents. *The Three Canonical Forms* fixes which of the three forms is the entanglement pairing and names the two traps. *Teleportation* puts the four idempotents, the reduction and the channel group to work. *Three Systems* shows why degree two fails. *Monogamy*, *Relative Entropy*, *Strong Subadditivity*, *Entanglement Entropy and the Replica*, *The Area Law* are the entropy chain. *What the Sector Supplies and Withholds* is the ledger. *Limits* says what breaks.

## The Object That Composes

**One system, three parameters.** A state is $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ with $|\vec s_\Psi|\le1$, by *States, Observables and the Born Weight*. Three real parameters, the Bloch ball; an observable is Hermitian, four real parameters of which one is the trace; a channel is a $*$-unitary congruence, four parameters.

**Two systems, fifteen.** A state of two qubits is a positive element of $M_4(\mathbb{C})$ of trace one, and the real dimension of that cone is $16-1=15$. The split is exact and it is the reason the algebra cannot hold it:

| part | parameters | matrix form |
|---|---:|---|
| first marginal | 3 | $\vec s_A$ |
| second marginal | 3 | $\vec s_B$ |
| correlations | 9 | $T_{jk}=\langle\sigma_j\otimes\sigma_k\rangle$ |

The algebra's Hermitian slice has four real parameters. Fifteen minus six is nine, and **nine is the number that has no representative in $\mathbb{B}$**: no element, no product and no trace of the four-dimensional algebra carries nine independent correlations. That is the counting that closes the element route at one system.

**The two routes, and their agreement.** Let $S=\mathbb{C}^2$ be the defining module. The element route would compose two states as two elements of a larger algebra; the module route composes them as one element of the tensor product of modules, with the joint algebra $\operatorname{End}(S\otimes S)=M_4(\mathbb{C})$. The two agree on **observables** — the real span of the informational tensors $\vec e_{\imath}\otimes\vec e_{\jmath}$ is the whole Hermitian part of $M_4(\mathbb{C})$ — and they differ on **exactly one object**: the label. The algebra route, over $\mathbb{R}$, is $\bigoplus_{k=1}^{2^{n-1}}M_{2^n}(\mathbb{C})$ and carries a label per factor; over $\mathbb{C}$ it dies at the label, because the quotient of §*The Complex Tensor Product* identifies the two central scalars and the label has nothing left to distinguish. So the module route is not a compromise. It is the only route that survives the complex structure the framework actually uses.

## The Complex Tensor Product

**The two products and their dimensions.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ has real dimension eight. The real tensor product $\mathbb{B}\otimes_{\mathbb{R}}\mathbb{B}$ has dimension sixty-four. The complex one is the quotient by the single relation that makes the two central scalars the same,

$$
\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}=\bigl(\mathbb{B}\otimes_{\mathbb{R}}\mathbb{B}\bigr)\big/\bigl(i\otimes e_t-e_t\otimes i\bigr),
$$

of complex dimension sixteen, real dimension thirty-two. **One relation, and no other**: $e_t\otimes\vec e_x\ne\vec e_x\otimes e_t$, and no relation between the quaternion units of the two factors is imposed.

**The quotient is a matrix algebra.** $\mathbb{B}\cong M_2(\mathbb{C})$ is central simple over $\mathbb{C}$, so the complex tensor product is $M_2(\mathbb{C})\otimes_{\mathbb{C}}M_2(\mathbb{C})\cong M_4(\mathbb{C})$: central simple of degree four, centre $\mathbb{C}\mathrm I$, no proper two-sided ideal. The class of $i\otimes e_t$ is the scalar $i\mathrm I_4$.

**Why that class matters.** The quotient does not merely *allow* the two imaginary units to be identified; it **forces every element carrying one of them to carry the other**. Every statement in the next section is a consequence of that sentence.

**The Jordan product does not compose the system.** The single-system sector is the real Jordan algebra $H_2(\mathbb C)$ of [The Plain Bilinear Product](../articles_maths/the-plain-bilinear-product.html), §*The Biquaternion Algebra as a JB-Algebra*, but the Jordan product alone does not determine the composite. The two-system sector is the Hermitian slice $H_4(\mathbb C)$ of the complex associative tensor product $M_2(\mathbb C)\otimes_{\mathbb C}M_2(\mathbb C)\cong M_4(\mathbb C)$ above, with the star chosen on the tensor product. A real tensor product of the two Jordan algebras has the same real dimension $16$, but its Jordan product is additional structure and is not automatically the product of the composite informational sector. In particular the single-system Jordan algebra gives the cone and the state space but not a tensor product of cones. The algebraic side of the tensor construction is [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](../articles_maths/biquaternion-registers-tensor-products-partial-trace-and-entanglement.html), §*The Register Algebra and Its Module*.

## The Three Obstructions

### The Antilinear Obstruction

**The partial star does not descend.** The star of $\mathbb{B}$ extends to $\mathbb{B}\otimes_{\mathbb{R}}\mathbb{B}$ factor by factor. Take the star on the first factor alone and apply it to the defining relation:

$$
\bigl(i\otimes e_t-e_t\otimes i\bigr)^{\star_1}=-i\otimes e_t-e_t\otimes i\;\longmapsto\;-2i\,\mathrm I_4\ne0 .
$$

The relation is not sent to a multiple of itself, so the partial star is not well defined on the quotient. **There is no per-subsystem conjugation and therefore no per-subsystem sector label.** This is the obstruction in two lines, and it is the reason the corpus's notation $\mathbb{B}_\Psi\otimes\mathbb{B}_\Psi$ must be read as a symbol and not as a product of two sectors.

**The total star does descend.** Applying both stars changes the sign twice, and the two changes cancel on the relation; the total star is therefore well defined on $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}$, and its fixed space is the Hermitian part of $M_4(\mathbb{C})$, of real dimension sixteen. So the involution survives and the **splitting** survives — what does not survive is the identification of either half with a four-dimensional slice carrying its own product.

### The Corner Collapse

**The identity.** Write a sector corner as $(\sigma_1 e_{\imath_1})\otimes(\sigma_2 e_{\imath_2})$ with $\sigma_{1},\sigma_{2}\in\{1,i\}$. In the quotient $i\otimes i$ is the class of $(i\otimes e_t)(e_t\otimes i)=i\mathrm I_4\cdot i\mathrm I_4=-\mathrm I_4$, hence

$$
(i\vec e_{\imath})\otimes(i\vec e_{\imath})=-\vec e_{\imath}\otimes\vec e_{\imath}\qquad(\mu=x,y,z).
$$

**Four corners onto two.** The four corners of one factor — informational $\times$ informational, informational $\times$ material, material $\times$ informational, material $\times$ material — therefore do not scatter. The first and the last are the same element up to sign, and the two mixed corners are the same element up to sign. Four collapse onto two.

**The parity rule.** For $n$ factors, the $2^n$ sign patterns of the corner labels collapse in pairs, and the surviving space is the pair (Hermitian, anti-Hermitian) of $M_{2^n}(\mathbb{C})$: $2^{n-1}$ distinctions, not $2^n$. The rank computation confirms it as an equality and not a containment, because the collapsed elements span.

**What the collapse says.** A tensor product of two sector pictures does not give four strata. It gives one global bit, and that bit is the same bit for every corner. Any claim in the corpus that reads a product of two sector labels as four independent labels is read here as wrong, and this identity is why.

### The Sign Condition

**Eight candidates.** The economical two-qubit states are built from matched tensor products of the four units, with $e_t\otimes e_t=\mathrm I_4$:

$$
\tilde\Pi_{\epsilon}=\tfrac14\Bigl(e_t\otimes e_t+\sum_{\imath\in\{x,y,z\}}\epsilon_{\imath}\,\vec e_{\imath}\otimes\vec e_{\imath}\Bigr),\qquad \epsilon_{\imath}=\pm1 ,
$$

each Hermitian and of trace one, since $\operatorname{tr}(\vec e_{\imath}\otimes\vec e_{\imath})=\operatorname{tr}(\vec e_{\imath})^2=0$.

**Four of the eight are states.** Positivity requires $\epsilon_1\epsilon_2\epsilon_3=+1$. The four surviving sign patterns are $(+,+,+)$, $(+,-,-)$, $(-,+,-)$, $(-,-,+)$ — and those four are exactly the four **characters of the Klein four-group**, that is, the homomorphisms $\mathbb{Z}_2\times\mathbb{Z}_2\to\{\pm1\}$. The other four are not a group; they are the complement, and they give the elements $\tfrac12\mathrm I-p$ with spectrum $(-\tfrac12,\tfrac12,\tfrac12,\tfrac12)$, which are not positive.

**The four are the Bell projectors.** $\operatorname{tr}\tilde\Pi_\epsilon=1$; $\tilde\Pi_\epsilon\tilde\Pi_{\epsilon'}=\delta_{\epsilon\epsilon'}\tilde\Pi_\epsilon$; $\sum_\epsilon\tilde\Pi_\epsilon=\mathrm I_4$. So the four are orthogonal idempotents summing to the identity, and they are the corpus's Bell basis.

### The Central Bit

**Over $\mathbb{R}$ the product doubles.** $\mathbb{B}\otimes_{\mathbb{R}}\mathbb{B}\cong M_2(\mathbb{C})\oplus M_2(\mathbb{C})$, split by the central involution $\mathsf J=i\otimes i$ with $\mathsf J^2=\mathrm I$. Its idempotents $u=\tfrac12(\mathrm I+\mathsf J)$ and $v=\tfrac12(\mathrm I-\mathsf J)$ select the two summands; one is the physical summand and the other is the frozen companion. **In the complex quotient $\mathsf J=-1$**, so the involution is the number minus one and the bit is not hidden — it is *frozen*, which is weaker than hidden and is worth naming precisely for that reason. For $n$ factors the doubling is $2^{n-1}$-fold.

## The Reduction

**The partial trace is blind to the sign.** Reducing $\tilde\Pi_\epsilon$ over either factor sends every one of the eight candidates — the four states and the four non-positive elements — to $\tfrac12e_t=\tfrac12\mathrm I_2$. The marginal sees the maximally mixed state and nothing else, so **no sign, no sector and no entanglement is visible in a marginal**: the reduction is exactly the operation that loses the information the joint state carries.

**The concurrence is a determinant and not an expectation.** Write a two-qubit module vector as $\tilde\Xi=\sum_{jk}c_{jk}\,\vec e_j\otimes\vec e_k$ with $c$ a $2\times2$ complex matrix. Then

$$
\omega\otimes\omega\,(\tilde\Xi,\tilde\Xi)=2\det c ,
$$

where $\omega$ is the alternating form of the one-qubit space, so $|\det c|$ is the concurrence and $4|\det c|^2$ is the tangle of the pair. The form $\omega\otimes\omega$ has inertia $(2,2)$: it is a split-signature pairing, not an inner product.

**And it is not an expectation.** Under a global phase $\tilde\Xi\mapsto e^{i\theta}\tilde\Xi$, the determinant scales by $e^{2i\theta}$ and an expectation does not. So no Hermitian element of $M_4(\mathbb{C})$ has the concurrence as its Born weight, and any attempt to write entanglement as an observable of the joint algebra fails on this one line. This is the sharpest structural statement the framework makes about entanglement: **the measure of a correlation is a form on the state, not an observable of it.**

**One invariance, corrected.** $\omega\otimes\omega$ is invariant under $SL_2\times SL_2$ only up to a determinant factor, hence one-dimensional; it is invariant as a two-form only under the compact $SO_2\times SO_2$. The pairing is therefore invariant under the group that the framework's norm respects, and covariant under the larger one.

## The Bell Basis

**Why the basis is the right one.** The four $\tilde\Pi_\epsilon$ of §*The Sign Condition* are idempotent, orthogonal, Hermitian, of unit trace, and complete. They diagonalise every marginal, because every reduction is $\tfrac12e_t$; they are the stabiliser eigenbasis of the three commuting products $\vec e_{\imath}\otimes\vec e_{\imath}$; and their tensor structure is diagonal, which is what makes the maximal entanglement of each a one-line computation.

**What the basis does not do.** It does not enumerate the maximally entangled states. The claim that a finite list exhausts them was tested and fails: the maximally entangled set is the orbit of the Bell ray under the group that preserves $\omega\otimes\omega$, and that orbit is not a finite union of the four idempotents. The basis is a *spanning* device and not a classification.

## The Three Canonical Forms and the Concurrence

**Three forms, two Gram matrices.** The one-qubit space $\mathbb{C}^2$ carries three canonical forms, and the whole of the two-qubit entanglement measure is one of them applied to both factors. With $e_1=(1,0)$, $e_2=(0,1)$:

| form | type | Gram matrix | what it is |
|---|---|---|---|
| $H$ | sesquilinear, positive definite | $\mathrm I_2$ | the Hilbert form of the module |
| $B$ | bilinear, symmetric | $\mathrm I_2$ | the complex bilinear pairing |
| $\omega$ | bilinear, alternating | $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ | the determinant form |

**Two of them share a Gram matrix and are different forms.** The reconstruction rules differ, $H(Q_1,Q_2)=Q_1^{\mathsf T}G\overline{Q_2}$ against $B(Q_1,Q_2)=Q_1^{\mathsf T}GQ_2$, so the same matrix gives different values on the same pair. The discriminator is the single vector $Q=(1,i)$:

$$
B(Q,Q)=1+i^{2}=0,\qquad H(Q,Q)=1+|i|^{2}=2 .
$$

**A Gram matrix is not the form**, and every statement that reads the pairing off the matrix alone is wrong in exactly this way. This is the first place the corpus's convention pays for itself: the alphabet of forms is fixed, so a claimed identity between them can be tested on one vector.

**The tensor square splits $3\oplus1$.** Under the swap, $\mathbb{C}^2\otimes\mathbb{C}^2=\operatorname{Sym}^2\oplus\Lambda^2$ with dimensions $3+1$. The symmetric part is where the metric and the norm live; the alternating part is one-dimensional and its generator is $\omega\otimes\omega$, up to a scalar. **The three tensor powers are three different instruments**: $H\otimes H$ is a metric, $B\otimes B$ is a norm, and $\omega\otimes\omega$ is the entanglement pairing of §*The Reduction*. Only the last has a two-dimensional invariance group in the sense that matters, and only under $SO_2\times SO_2$; under $SL_2\times SL_2$ it is invariant one-dimensionally, up to a determinant factor.

**Bilinearity is the criterion.** A quantity that is to be read as a property of the *module vector* rather than of the state must be bilinear in the two factors. $\omega\otimes\omega(\tilde\Xi,\tilde\Xi)=2\det c$ is; an expectation is not bilinear and not conjugate-linear either, which is the second proof that the concurrence is not an observable (§*The Reduction* gives the phase argument).

**Charge conjugation is the same pairing.** $\mathcal{C}\otimes\mathcal{C}$ is the bilinear pairing on the two factors, so the operation that the corpus uses to relate a state to its conjugate is the same instrument as the one that measures entanglement. That is not a coincidence of notation: both are the alternating form, read once as a reality condition and once as a determinant.

**Two traps, named.** First, the **two copies** of an algebra are a *copy index* and not a second qubit: two components of one algebra are not two systems, and reading them as such reintroduces the per-subsystem label that §*The Antilinear Obstruction* removes. Second, the **conjugation trap**: the two conjugations $\sigma$ and $\kappa$ of the one-qubit space act differently on the forms, and an identity computed with one and stated with the other is off by a sign. Both traps are cheap to fall into and both are settled by evaluating on $Q=(1,i)$.

## Teleportation as a Test of the Reduction

**The protocol, in the framework's objects.** Alice holds an unknown state $\tilde{Ϛ}_\Psi$; she and Bob share a Bell idempotent $\tilde\Pi_\epsilon$ on the pair; she performs the four-outcome projective measurement whose projectors are those same idempotents; each outcome leaves Bob's half in one of four $*$-unitary images of the input, and a correction gate, chosen by the two classical bits, restores it. The protocol is worth writing here because it is the one place where four constructions meet and where the differences between them are forced into the open.

**Three structural points, each of which is a statement already made above.**

1. **The resource is a state and not a transformation.** $\tilde\Pi_\epsilon$ is Hermitian, idempotent and of unit trace, and it is **not** $*$-unitary: it is a projector, hence not invertible. So the entangled resource of the protocol is an *element of the state space*, and the correction gate is the only $*$-unitary in the protocol. This is the sharpest illustration of the corpus's distinction between a state and a channel: a maximally entangled pair is a state the algebra admits, while the operation that would *create* it from a product is not in the algebra.
2. **No-signalling is the blindness of the partial trace.** Bob's marginal, conditional on Alice's outcome, is $\tfrac12e_t$ for every outcome and every input — the statement proved in §*The Reduction*, that all eight diagonal candidates reduce to $\tfrac12e_t$. So the reason the protocol cannot transmit a signal is not a separate causality argument: **it is the same computation that makes the marginal blind to the sign.** One identity serves both.
3. **No copying, from the same identity.** The four images of the input are related by $*$-unitaries, so the branch-to-branch map is invertible; but the map from the input to the *mixture over branches* is completely positive and trace preserving and its image is the maximally mixed marginal, which carries no information about the input. **A map whose image is independent of its argument cannot be inverted**, and that is the no-cloning statement in this language.

**Why it belongs here rather than in an article of its own.** The protocol introduces no object the construction does not already have: the four idempotents are §*The Sign Condition*, the reduction is §*The Reduction*, the $*$-unitary group is the one-qubit channel group. It is placed here because it is the shortest demonstration that the three facts fit together — and because a reader who has just been told that the marginal is blind will want the one experiment in which that blindness is a physical requirement instead of a limitation.

## Three Systems: Why Degree Two Fails

**Parity forbids the quadratic invariant.** The tensor cube of $\omega$ is symmetric or antisymmetric according to $(\omega^{\otimes n})^{\mathsf T}=(-1)^{n}\omega^{\otimes n}$. At $n=3$ it is antisymmetric on a space of odd dimension, so it vanishes identically. **No degree-two invariant can distinguish three-qubit classes**, and that is a parity statement, not a coincidence.

**The first genuine invariant is quartic.** It is Cayley's hyperdeterminant, and the three-tangle is its modulus:

$$
\tau=4\lvert\operatorname{Hdet}\rvert .
$$

**The two classes, with their numbers.** With $C_{AB}$ the concurrence of the reduction to $AB$ and $\rho_A$ the one-qubit marginal:

| | $C_{AB}$ (each pair) | $4\det\rho_A$ | $\tau$ | $\operatorname{Hdet}$ |
|---|---:|---:|---:|---:|
| GHZ $\tfrac{1}{\sqrt2}(v_{000}+v_{111})$ | $0$ | $1$ | $1$ | $\ne0$ |
| W $\tfrac{1}{\sqrt3}(v_{001}+v_{010}+v_{100})$ | $\tfrac23$ | $\tfrac89$ | $0$ | $0$ |

**What a lost qubit leaves.** In GHZ the remaining pair is a classical mixture with no coherence: all of the entanglement was three-way. In W each remaining pair keeps concurrence $\tfrac23$: the entanglement was distributed. That is the operational content of the polynomial, and it is the reason the classification has exactly two genuine classes.

## Monogamy Is a Statement About One Marginal

**The inequality.** For a pure three-qubit state and a chosen system $A$,

$$
C_{AB}^{2}+C_{AC}^{2}\le4\det\rho_A .
$$

**The reading.** Since $\rho_A=\tfrac12(\mathrm I+\vec s_A\cdot\boldsymbol\sigma)$ and $\det\rho_A=\tfrac14(1-|\vec s_A|^2)$, the inequality is

$$
C_{AB}^{2}+C_{AC}^{2}+|\vec s_A|^{2}\le1 ,
$$

three numbers of one kind — two entanglements and one mixedness — filling the unit ball of one qubit. The deficit is the three-tangle. **Monogamy is the statement that a marginal's entanglement with its partners plus its own mixedness cannot exceed the Bloch radius it has.** In the standard form the three quantities are computed three different ways; in this form they are attached to one system and the statement is a geometric fact about its marginal.

**The check.** Three hundred random pure three-qubit states were generated and the inequality verified on all of them; the two extremes are exact, GHZ saturating with $C_{AB}=C_{AC}=0$ and $|\vec s_A|=0$, and $W$ saturating with $\tfrac49+\tfrac49+0=\tfrac89$. Saturation is the vanishing of the hyperdeterminant, so **the boundary of monogamy is the boundary of the GHZ class**.

## Relative Entropy

**The quantity is Umegaki's and is not modified.** $S(\rho\|\sigma)=\operatorname{tr}\rho\log\rho-\operatorname{tr}\rho\log\sigma$. What the framework supplies is a closed form. With $\rho=\tfrac12(\mathrm I+\vec s\cdot\boldsymbol\sigma)$, $\sigma=\tfrac12(\mathrm I+\vec s'\cdot\boldsymbol\sigma)$, $r=|\vec s\,|$, $r'=|\vec s'|$ and $\vec u_s'=\vec s'/r'$, the weights $q_\pm=\tfrac12(1\pm\vec s\cdot\vec u_s')$ are the probabilities of the two outcomes of $\sigma$'s eigenprojectors in $\rho$, so

$$
S(\rho\|\sigma)=-h\!\left(\frac{1+r}{2}\right)-\sum_{\pm}q_\pm\log\frac{1\pm r'}{2},
$$

with $h$ the binary entropy. **The check.** On a generic pair the two orderings give $0.6046559092$ and $0.7233102495$; both agree with the matrix computation to twelve decimal places, and the asymmetry is $0.118654\ldots$ as it must be. Five further pairs, including boundary pairs and pairs with one argument at the centre, agree and are non-negative.

**The boundary.** $\log\rho$ exists as an algebra element exactly in the interior of the ball; on the pure boundary the state is a zero divisor and the algebra's logarithm fails, while the imported one extends continuously and diverges only when the supports do not nest. **The zero-divisor cone is the locus where the algebra's own logarithm is not available**, and that is a framework-specific statement about where the closed form stops being an algebra computation.

**Why this quantity and not the von Neumann entropy.** The choice is not a preference. $S(\rho)=-\operatorname{tr}\rho\log\rho=\log\dim-S(\rho\|\mathrm I/\dim)$ is the **special case** of the relative entropy in which the second argument is the maximally mixed state, so the relative entropy is the more general object and the von Neumann entropy is one of its values. Two facts then decide it:

- the von Neumann entropy is **not monotone** — discarding a subsystem can raise or lower it — while the relative entropy is monotone under every completely positive trace-preserving map, which is the property every later argument in the sector uses;
- in quantum field theory **only the relative entropy is defined at all**. The local algebras are type III factors, which carry no trace and therefore no density matrix, so $-\operatorname{tr}\rho\log\rho$ has no meaning for a local region while Araki's formula for $S(\rho\|\sigma)$ on a von Neumann algebra does.

**So the sector's use of relative entropy is forced twice**: once by monotonicity, which is what strong subadditivity is read off, and once by the relativistic instance, where the other quantity does not exist. A reader who wonders why the construction never opens with the von Neumann entropy has the answer in the type of the algebra and not in a convention.

**Two features of the closed form, and neither is visible from the Bloch distance.** First, $S(\rho\|\sigma)$ is **not a function of $|\vec s-\vec s'|$ alone**. Two pairs separated by the same Bloch distance but lying at different radii or pointing in different directions have different relative entropies, because the formula carries $r$, $r'$ and the angle between the unit vectors through $q_\pm$; **the quantity is sensitive to direction and not only to separation**, and that is what makes it a discriminator of states rather than of points. Second, it is **manifestly asymmetric**: the binary-entropy term depends on $r$ alone and the sum on both $r$ and $r'$, so exchanging the arguments changes the value. The asymmetry is the quantitative form of the statement that the two states play different roles — one is the state, the other is the reference — and a symmetric quantity could not serve as the ancestor of the data-processing inequality.

**Near coincidence, and the divergence at purity.** For $\vec s'=\vec s+\delta\vec s$ the linear term vanishes, as it must at a minimum, and the quadratic term is
$$
S(\rho\|\sigma)=\frac{|\delta\vec s|^{2}}{2\,(1-r^{2})}+O\bigl(|\delta\vec s|^{3}\bigr).
$$
The coefficient is finite throughout the interior and **diverges as the pure boundary is approached**, because the eigenvalue gap $1-r^{2}$ closes there. This is the sector's form of a statement worth keeping: **a nearly pure state is distinguished from its neighbours divergingly well per unit of Bloch displacement**, and the divergence is the same $1-r^{2}$ that governs the logarithm and the zero-divisor cone. The three appearances of that gap — in the logarithm, in the quadratic coefficient and in the boundary of the algebra's own $\log$ — are one fact seen three times.

## Strong Subadditivity

**The inequality is inherited, not improved.** $S(\rho_{ABC})+S(\rho_B)\le S(\rho_{AB})+S(\rho_{BC})$ holds for biquaternion states because they are density matrices; the framework neither strengthens nor weakens it. What the framework does is make the derivation explicit — from monotonicity of the relative entropy above, on the tensor power — and compute the three distinguishing cases exactly.

**GHZ is strict by one bit.** $\rho_{ABC}$ is pure, so $S(\rho_{ABC})=0$; the three one-subsystem marginals are $\tfrac12\mathrm I$ with entropy $\ln2=0.693147$; the pair marginals are classically correlated, so $S(\rho_{AB})=S(\rho_{BC})=\ln2$. Then

$$
S(\rho_{ABC})+S(\rho_B)=0.693147,\qquad S(\rho_{AB})+S(\rho_{BC})=1.386294,
$$

and the deficit is $\ln2$: **strong subadditivity is strict by a full bit on GHZ**, which is the same statement as "GHZ is not a Markov chain". On W it is strict by less, and on a Markov state it is saturated, because a Markov state is exactly one that saturates the inequality with the middle system carrying the whole correlation.

## Entanglement Entropy and the Replica

**The entropy of a part.** $S_A=-2\,\mathrm{Sc}(\rho_A\log\rho_A)$ with $\rho_A=2\,\mathrm{Sc}_B\,\rho_{AB}$.

**The moments are explicit.** $Z_n=2\,\mathrm{Sc}\,\rho_A^n=\sum_{\imath}\eta_i^n$, the power sums of the reduced eigenvalues, and the replica identity is

$$
Z_n=2^{n}\,\mathrm{Sc}\Bigl[(\rho_{AB})^{\otimes n}\,\mathsf C_n\Bigr],
$$

with $\mathsf C_n$ the cyclic shift of the $n$ replicas. **The check.** On the two-qubit state $\rho_{AB}=\tilde Q_{\mathrm{id}}(\tilde\Xi_\theta)$ at $\theta=0.4$, both sides of the $n=2$ identity equal $0.7427001194$, which is $\cos^4\theta+\sin^4\theta$ to twelve digits; the purity is the swap expectation and $S_2=-\log Z_2$.

**The one-parameter family is exact.** $Z_n=\cos^{2n}\theta+\sin^{2n}\theta$, and $S_A=h(\cos^2\theta)$: at $\theta=0.2$, $0.1662545197$; at $\theta=0.4$, $0.4255547593$; at $\theta=\pi/4$, $\ln2=0.6931471806$, where every Rényi entropy coincides because the marginal is maximally mixed. The continuation was checked directly, $S_{1.001}=0.4253642$ and $S_{0.999}=0.4257455$ bracketing $S_1=0.4255548$. **The replica geometry is the tensor power and its shift**: the $n$-sheeted cover is replaced by $\mathbb{B}^{\otimes n}$ and the cyclic permutation, and every step is closed-form.

## The Area Law

**The bound.** For a region $A$ of a chain of modes whose state is built by local operations,

$$
S_A\le|\partial A|\,\ln2 ,
$$

because each bond crossing the boundary carries at most one bit of correlation when the one-particle module is $\mathbb{C}^2$. This is the discrete area law, and it is a locality statement, not a geometric one.

**The bound is attained.** Take four modes in a product of nearest-neighbour Bell pairs, $(1,2)$ and $(3,4)$. The entropy of a region is the number of cut pairs times $\ln2$: one site at an end gives $\ln2$; sites $\{2,3\}$ gives $2\ln2$; the region $\{1,2\}$ gives $\ln2$; the whole chain gives $0$. Each value was checked by partial trace. **The entropy is proportional to the boundary and independent of the volume**, and the transition is visible: a region that grows without new cuts does not grow its entropy.

**What is imported.** The coefficient $\kappa$ and its $\epsilon^{-(d-1)}$ divergence, the universal subleading constants, the logarithmic violation at a Fermi surface, Ryu–Takayanagi and the Bekenstein–Hawking quarter are field-theoretic and gravitational results. The framework supplies the finite boundary-proportional structure on which they rest, and nothing of their coefficient. The volume law is suppressed here for the same reason it is suppressed in a gapped system: local operations cannot build long-range correlation faster than the cuts allow.

## What the Sector Supplies and Withholds

**The ledger.** Seven statements, of which five are standard and two are the framework's:

| statement | status |
|---|---|
| two systems compose as a tensor product with fifteen parameters | standard, and the counting is the algebra's contribution |
| no per-subsystem sector label exists (the antilinear obstruction) | **the framework's** |
| the four corners collapse to $2^{n-1}$ (the corner identity) | **the framework's** |
| four of eight diagonal candidates are states ($\epsilon_1\epsilon_2\epsilon_3=+1$) | standard, read through the Klein four-group |
| the concurrence is a form of inertia $(2,2)$ and not an expectation | standard, sharpened here |
| relative entropy as the primitive, the von Neumann entropy as its value at $\mathrm I/\dim$ | standard, and the relativistic instance **forces** it: type III local algebras carry no trace |
| monogamy, strong subadditivity, the replica, the area law | standard, made closed-form |

**What composition withholds.** The single product, the single trace and the two slices are properties of $\mathbb{B}$, and $M_4(\mathbb{C})$ has none of them: it is central simple of degree four, its centre is one-dimensional, and there is no second product on either half of its Hermitian part. **Every one-qubit statement in the corpus that is written as "the algebra does $X$" stops being available at two systems**, and the stop is not a technicality — it is the count from four to fifteen.

**The one question the sector cannot answer here.** Whether a *family* label is a tensor factor or a direct-sum sector. The algebra supplies no second copy of the same carrier, so a generation number cannot be a tensor index without a second factor to index, and it cannot be a central projection because the centre is trivial. That question belongs to the Standard Model's instance of this slot and is not answered by this construction.

## The Centre Is Picked Out Five Times, and That Is Why It Is *the* Classical

**The claim under test.** The corpus calls $\mathbb{C}e_t$ "the classical sector". A name is a convention unless something independent forces it. Something does: **five structures the algebra carries anyway all select the same line**, and their agreement is what makes the identification a theorem rather than a choice.

$$\mathbb{C}e_t=\{Q:[Q,X]=0\ \forall X\}=\{Q:\text{fixed by every inner automorphism}\}=\bigcap_Q\ker\operatorname{ad}_Q=\{\text{scalar matrices}\}$$

**1. Commuting.** The definition: central elements are the observables compatible with every observable — the maximally commutative, symmetry-blind part. **2. Fixed by every inner automorphism.** $\mathrm{Ad}_{\tilde r}\tilde Q=\tilde r\tilde Q\tilde r^{*}$ for $\tilde r$ $*$-unitary implements the inner automorphisms; its common fixed set is the centre. Operationally: **the elements no symmetry of the framework can move.** **3. The common kernel of the inner derivations.** $\operatorname{ad}_Q(X)=[Q,X]$; the centre is $\bigcap_Q\ker\operatorname{ad}_Q$ — the infinitesimal form of 2, since $\operatorname{ad}$ is the derivative of $\mathrm{Ad}$. **4. Factorisation of the plain form.** $Q$ is central iff $2\operatorname{Sc}(QX)=2\operatorname{Sc}(Q)\operatorname{Sc}(X)$ for all $X$; the proof is one line from non-degeneracy of the pairing. Physically: **a classical observable has no correlations with anything** — its joint expectation factors. **5. The matrix model.** Under $\mathbb{B}\cong M_2(\mathbb{C})$ the centre is $\mathbb{C}I_2$, the elements on which the **left and right regular representations coincide**.

**Why the agreement is the content.** Each of the five is a different piece of structure — the product, the automorphism group, the Lie algebra of derivations, the bilinear form, the regular representation — and none was introduced to define a classical sector. **That four independent structures all land on one line is the reason the line is canonical**: a reader may replace the word "classical" if he likes, but not the line, and any other one-dimensional subspace would fail at least four of the five.

**And the arithmetic that keeps it minimal.** A central idempotent would be $Q=ce_t$ with $c^{2}=c$, so $c\in\{0,1\}$ and the only central projections are $0$ and $e_t$. Since $\mathbb{B}$ is central simple — no non-trivial two-sided ideals — **there is no non-trivial central projection, hence no intrinsic superselection structure.** The superselection sector of the standard algebraic theory is *by definition* a central projection, and the algebra has only the two trivial ones. **The two sectors are not superselection sectors**: $\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$ is the $\pm1$ eigenspace split of the involution, not a split by central projections, and $\mathbb{B}_\Psi$ is not even a subalgebra, since $(Q_1Q_2)^{*}=Q_2Q_1$ equals $Q_1Q_2$ only when they commute. **A grading of the vector space, mixed by multiplication, cannot label a sector.**

**The consequence for this article's subject.** Every "sector" statement about composition is a statement about the **module**, never about a central label — which is the same conclusion §*What the Sector Supplies and Withholds* reaches from the antilinear obstruction, arrived at from the centre instead. **The two roads meet**, and that is a check on both: the centre is too small to label a subsystem, and the partial star refuses to descend, and these are two faces of one trivial centre.

## Limits

- **The construction is finite-dimensional and non-relativistic in its composition rule.** The tensor product is the non-relativistic composition; the relativistic instance replaces it with the field algebra and the reduction with a partial trace over a type-III algebra, where the reduced state does not exist as a density matrix. The relativistic qubit's frame dependence is treated at the instance, not here.
- **The area law's coefficient is imported.** No geometry, no cutoff and no dimension appear in this construction.
- **The superselection reading is a grading, not a sector structure.** In the finite algebra the material/informational split is the $\pm1$ eigenspace decomposition of a real-structure involution; the centre is $\mathbb{C}\mathrm I$, so the only central projections are $0$ and $\mathrm I$ (from $c^{2}=c$) and there is no strict superselection — §*The Centre Is Picked Out Five Times, and That Is Why It Is *the* Classical* gives the five independent selections and the idempotent count. A genuine sector structure needs the infinite-volume limit, where characters replace central projections and disjointness replaces centrality — and there the two orderings of the limits fail to commute: in the mean-field magnet at $T=0.8$ the one-sided limits are $\pm0.7104118$ and the state at zero field is the symmetric mixture between them.
- **Nothing here is a new inequality.** Every inequality quoted is standard and holds for density matrices; the contribution is the closed form and the reading.

## Summary

- The object that composes is the **module**, not the element: three parameters for one qubit, fifteen for two, and nine correlations with no representative in the algebra.
- The complex tensor product is $M_4(\mathbb{C})$, and the quotient that makes the two central scalars agree forces every element carrying one to carry the other.
- The partial star does not descend, so no per-subsystem sector label exists; the four corners collapse to two by $(i\vec e_{\imath})\otimes(i\vec e_{\imath})=-\vec e_{\imath}\otimes\vec e_{\imath}$, and to $2^{n-1}$ in general.
- Of the eight diagonal candidates, four are states, selected by the character condition $\epsilon_1\epsilon_2\epsilon_3=+1$; they are the Bell projectors.
- The central bit is not lost but frozen: $\mathsf J=i\otimes i$ splits the real product and is $-1$ in the complex quotient.
- The partial trace is blind; the concurrence is a determinant with inertia $(2,2)$ and is not an expectation.
- Degree two cannot separate three-qubit classes; the first invariant is quartic and the tangle is its modulus.
- Monogamy is the statement $C_{AB}^2+C_{AC}^2+|\vec s_A|^2\le1$: one marginal's entanglements plus its mixedness fill its own ball.
- Relative entropy is closed-form in the Bloch vectors, strong subadditivity is strict by $\ln2$ on GHZ, the replica moments are power sums, and the area law is the bound $S_A\le\lvert\partial A\rvert\ln2$, attained on cut Bell pairs.
- The three canonical forms share two Gram matrices and are still three forms; the discriminator is $Q=(1,i)$, and $\omega\otimes\omega$ is the only one that measures entanglement.
- Teleportation is the slot's test case: the resource is a state and not a channel, no-signalling is the blindness of the partial trace, and no-cloning is the non-invertibility of the branch-mixture map.


## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $\mathbb{B}_\Psi,\mathbb{B}_\Phi$ | Hermitian and anti-Hermitian slices |
| $S=\mathbb{C}^2$ | the defining module, the one-qubit carrier |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the units, $\vec e_{\imath}^2=-e_t$ |
| $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ | a state, $\lvert\vec s_\Psi\rvert\le1$ |
| $\tilde\Pi_\epsilon$ | the diagonal two-qubit candidate, $\epsilon\in\{\pm1\}^3$ |
| $\omega$ | the alternating form of the one-qubit space |
| $\mathsf J=i\otimes i$ | the central involution |
| $\mathsf C_n$ | the cyclic shift of $n$ replicas |
| $h$ | the binary entropy |
| $\tau=4\lvert\operatorname{Hdet}\rvert$ | the three-tangle |

## Further Reading

- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html). The one-system construction this article extends.
- [The Two Sectors: the Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html). The slices whose collapse is §*The Corner Collapse*.
- [The Spinor Module in Biquaternionic Form and Its Lorentz Action](the-spinor-module-in-biquaternionic-form-and-its-lorentz-action.html). The module that composes.
- [The Biquaternion Universe as an Improvement of the Quaternionic Quantum Theory](the-biquaternion-universe-as-an-improvement-of-the-quaternionic-quantum-theory.html). The tensor-product obstruction in its original setting.
- [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html). The two-summand structure over $\mathbb{R}$.
- Material Physics's [The Schrodinger Fluid](schrodinger-fluid-equations-from-the-polar-action.html). The one-carrier fluid from which the thermodynamic slot above is built.
- [The Bispinor Space Is the Two-Qubit Space: Two Subsystems, Two Values, Two Indices](the-bispinor-space-is-the-two-qubit-space.html). The two indices of the bispinor read as the two factors.
- [Atoms Before Qubits: The Single-Occupancy Constraint of the Multi-Qubit Register](atoms-before-qubits-the-multi-qubit-register.html). The register as a sector of $\Lambda W$, and the projector that selects it.
- [The Modes Are the Factors: A Fermion Field as a Multi-Qubit Register](the-modes-are-the-factors-of-a-multi-qubit-register.html). A thousand fermions, the count at each scale, and what curvature adds.
- [The Fibres Are Not the Qubits: Why a Bundle of Algebras Carries No Multi-Qubit Register](the-fibres-are-not-the-multi-qubit-register.html). Why a field of registers is a reduction of the frame bundle.
- Material Physics's [Exercise: The Four Corners of a Two-Qubit State](exercise-the-four-corners-of-a-two-qubit-state.html). The corner table worked, and why the nuclear norm is not the concurrence.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](../articles_maths/registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The reduction as a sum over one family, and the $d_A^{2}(d_B^{2}-1)$ count.
- [The Three Forms on the Square: Nine Pairings, Two Invariants, and the Multi-Factor Concurrence](../articles_maths/the-three-forms-on-the-square-of-two-qubits.html). Why one form supplies both the singlet and the concurrence.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](../articles_maths/biquaternion-information-theory-states-entropy-and-relative-entropy.html). The proof-level algebraic statement in Part VIII; this physics article is its adaptation and numerical check.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](../articles_maths/biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The proof-level algebraic statement in Part VIII; this physics article is its adaptation and numerical check.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](../articles_maths/biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The proof-level algebraic statement in Part VIII; this physics article is its adaptation and numerical check.
- [Bipartite Entanglement: Schmidt Decomposition, Reduced States and the Cut Bound](bipartite-entanglement-schmidt-decomposition-and-reduced-states.html). The arbitrary-dimension Schmidt decomposition, reduced spectra, pure-state entropy equality and mixed-state entropy inequalities.
- [Mutually Unbiased Bases and the Kochen–Specker Obstruction](mutually-unbiased-bases-and-the-kochen-specker-obstruction.html). The general arbitrary-dimension linear algebra and projection-lattice obstruction.
- [No-Cloning, No-Deleting and Quantum Teleportation in Finite Dimensions](no-cloning-no-deleting-and-quantum-teleportation.html). The general linear-algebraic no-cloning and no-deleting proofs and the Weyl-basis teleportation identity.
- [Operator Correlation Bounds and the Bell Inequality](operator-correlation-bounds-and-the-bell-inequality.html). The operator-algebraic CHSH bound for arbitrary Hilbert spaces and the bounded-function continuous-variable form.
