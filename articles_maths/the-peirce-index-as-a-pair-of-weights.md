# __The Peirce Index as a Pair of Weights — The One-Sided and Two-Sided Readings of a Peirce Basis__

## Introduction

**The question.** A Peirce decomposition is indexed by a pair of signs, $\mathbb{B}_{\varsigma\varsigma'}=\tilde\Pi_{\mathrm{id},\varsigma}\mathbb{B}\tilde\Pi_{\mathrm{id},\varsigma'}$. A carrier of the rotor group is indexed by a weight, a real number read from the generator of the action. The two indices are written with different letters, in different subsections, for different purposes. Are they the same number?

**The answer.** Yes, twice. The four Peirce units are a **joint** eigenbasis of the left and the right multiplication by $i\vec u_{\mathrm r}$, with eigenvalues $\varsigma$ and $\varsigma'$. Each unit therefore carries **two** weights, $\lambda_L=\tfrac{\varsigma}{2}$ and $\lambda_R=\tfrac{\varsigma'}{2}$, and every action built from $L$ and $R$ reads a combination of them. The one-sided actions read one weight each; the conjugation reads the **difference**,

$$
\lambda_{\mathrm{Ad}}=\lambda_L-\lambda_R=\frac{\varsigma-\varsigma'}{2}\in\{+1,0,-1\}.
$$

The two weight strings read here, $+\tfrac12,+\tfrac12,-\tfrac12,-\tfrac12$ and $+1,0,0,-1$, are therefore two readings of one table, and the arithmetic $\tfrac12+\tfrac12=1$ is the tensor square.

**Why this settles the question of one axis for two spins.** The Peirce basis is a basis adapted to *both* sides at once. Spin $\tfrac12$ is the left reading and spin $1$ is the difference, so the same axis, the same two idempotents and the same four units serve both. Nothing is rebuilt.

**What this article does not do.** It does not identify a weight of the action with an eigenvalue of an element. The weights here are spectra of operators on the algebra; the spectrum of a biquaternion is a different object (*The Spectrum of a Biquaternion*). It also makes no claim that an element of the spin-one carrier is a product of two spin-half elements; that reading is about the tensor square of a *factor* and not about products of carrier elements.

**Conventions.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with unit $e_t$ and $\vec e_k^2=-e_t$; $L_a(X)=aX$ and $R_b(X)=Xb$; $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ at a real unit axis, and $\vec\Pi_{\mathrm{nil},+-},\quad \vec\Pi_{\mathrm{nil},-+}$ the two mixed units of the Peirce basis (*The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*The Basis at an Axis*). The generator is $A(\vec u_{\mathrm r})=\tfrac12\vec u_{\mathrm r}$; it is anti-Hermitian, so its eigenvalues on a $\mathbb{C}$-linear action are purely imaginary, and the **weight** is the real number $\lambda$ with

$$
\varrho(A)\,\xi=-i\lambda\,\xi .
$$

This is the convention of *The Clebsch–Gordan Decomposition of the Biquaternion Algebra*, where the Hermitian $H^{\mathrm{tot}}=iA$ has the weight as its real eigenvalue. The convention of *The Carriers, the Representation, the Spin and the Closure* writes $i\lambda$ for the eigenvalue and so reverses the sign of $\lambda$; every string in the corpus is symmetric about zero, so no statement of that article changes, and the difference is recorded in §*The Sign of a Weight*.

## The Joint Eigenbasis

**Lemma (the two multipliers are diagonal on the corners).** For $X\in\mathbb{B}_{\varsigma\varsigma'}$,

$$
L_{i\vec u_{\mathrm r}}X=\varsigma\,X,\qquad R_{i\vec u_{\mathrm r}}X=\varsigma'\,X .
$$

*Proof.* One line gives the left action of the axis on the idempotents, with the sign carried through,

$$
i\vec u_{\mathrm r}\,\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(i\vec u_{\mathrm r}+ i^{2}\vec u_{\mathrm r}^{2}\bigr)=\tfrac12\bigl(i\vec u_{\mathrm r}+ e_t\bigr)=+\tilde\Pi_{\mathrm{id},++},
,\qquad 
i\vec u_{\mathrm r}\,\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(i\vec u_{\mathrm r}- i^{2}\vec u_{\mathrm r}^{2}\bigr)=\tfrac12\bigl(i\vec u_{\mathrm r}- e_t\bigr)=-\tilde\Pi_{\mathrm{id},--},
$$

using $\vec u_{\mathrm r}^{2}=-e_t$ and $i^{2}=-e_t$, so that $i^{2}\vec u_{\mathrm r}^{2}=+e_t$; the minus case gives $\tfrac12(i\vec u_{\mathrm r}-e_t)=-\tilde\Pi_{\mathrm{id},--}$ and not $\tilde\Pi_{\mathrm{id},--}$. The same computation on the right, $\tilde\Pi_{\mathrm{id},++}i\vec u_{\mathrm r}=+\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}i\vec u_{\mathrm r}=-\tilde\Pi_{\mathrm{id},--}$, gives the right action. For $X=\tilde\Pi_{\mathrm{id},\varsigma}X\tilde\Pi_{\mathrm{id},\varsigma'}$,

$$
L_{i\vec u_{\mathrm r}}X=\bigl(i\vec u_{\mathrm r}\tilde\Pi_{\mathrm{id},\varsigma}\bigr)X\tilde\Pi_{\mathrm{id},\varsigma'}=\varsigma\,\tilde\Pi_{\mathrm{id},\varsigma}X\tilde\Pi_{\mathrm{id},\varsigma'}=\varsigma X,
$$

and $R_{i\vec u_{\mathrm r}}X=\tilde\Pi_{\mathrm{id},\varsigma}X\bigl(\tilde\Pi_{\mathrm{id},\varsigma'}i\vec u_{\mathrm r}\bigr)=\varsigma'X$. ∎

**Corollary (the four units are a joint eigenbasis).** $L_{i\vec u_{\mathrm r}}$ and $R_{i\vec u_{\mathrm r}}$ commute, because left and right multiplication commute in an associative algebra, and each Peirce line is the intersection of an eigenspace of one with an eigenspace of the other. Each eigenspace of either operator is two-dimensional, since the eigenspace of $L_{i\vec u_{\mathrm r}}$ of eigenvalue $\varsigma$ is $\mathbb{B}\tilde\Pi_{\mathrm{id},\varsigma}$ and that of $R_{i\vec u_{\mathrm r}}$ of eigenvalue $\varsigma'$ is $\tilde\Pi_{\mathrm{id},\varsigma'}\mathbb{B}$, both of complex dimension two; the intersection is one-dimensional, and that is the content of joint diagonalisability here. So the four units are simultaneously diagonal, with the eigenvalue pairs

| unit | corner | $L_{i\vec u_{\mathrm r}}$ | $R_{i\vec u_{\mathrm r}}$ | $\lambda_L$ | $\lambda_R$ |
|---|---|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $++$ | $+1$ | $+1$ | $+\tfrac12$ | $+\tfrac12$ |
| $\vec\Pi_{\mathrm{nil},+-}$ | $+-$ | $+1$ | $-1$ | $+\tfrac12$ | $-\tfrac12$ |
| $\vec\Pi_{\mathrm{nil},-+}$ | $-+$ | $-1$ | $+1$ | $-\tfrac12$ | $+\tfrac12$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $--$ | $-1$ | $-1$ | $-\tfrac12$ | $-\tfrac12$ |

**Remark (one generator is not enough, and the pair is).** The single operator $L_{i\vec u_{\mathrm r}}$ has two eigenvalues, each of multiplicity two: it determines the splitting into rows and no finer. The single operator $R_{i\vec u_{\mathrm r}}$ determines the splitting into columns. **The pair determines the four lines.** This is the precise reason a Peirce basis is the natural basis of the problem: it is the joint eigenbasis of the two multipliers the axis provides, and it is the finest decomposition that the axis alone can produce.

**Remark (the operators and the elements have the same eigenvectors, for different reasons).** The four units are eigenvectors of $L_{i\vec u_{\mathrm r}}$, an operator, with eigenvalues $\pm1$; they are also the Peirce units built from the idempotents, which are polynomials in $i\vec u_{\mathrm r}$. The coincidence is the identity $\tfrac12(\mathrm I+L_{i\vec u_{\mathrm r}})=L_{\tilde\Pi_{\mathrm{id},++}}$, already recorded in *Operator Chirality on the Biquaternion Algebra*: the spectral projector of the multiplier is the multiplier of the idempotent.

## The Two Readings of One Table

**The one-sided reading.** Take the left action. The four weights are $+\tfrac12,+\tfrac12,-\tfrac12,-\tfrac12$, a string of length four with each value twice. Grouped by the two signs of the *right* index, that is by the two minimal left ideals,

$$
S_{+}=\mathbb{C}\bigl\{\tilde\Pi_{\mathrm{id},++},\ \vec\Pi_{\mathrm{nil},-+}\bigr\},\qquad
S_{-}=\mathbb{C}\bigl\{\vec\Pi_{\mathrm{nil},+-},\ \tilde\Pi_{\mathrm{id},--}\bigr\},
$$

each ideal contains one unit of each sign, so each ideal carries the full string $\pm\tfrac12$. A string that is simple and spaced by one is irreducible (*The Criterion*, in *The Carriers, the Representation, the Spin and the Closure*), so **each minimal left ideal is one copy of spin $\tfrac12$**, and

$$
\mathbb{B}=S_+\oplus S_-
$$

is spin $\tfrac12\oplus\tfrac12$. This is the $2+2$, read as a weight statement: the right index selects the copy, and the left weight runs over $\pm\tfrac12$ inside it.

**The other one-sided reading.** The right action gives the same string with the same grouping, because the table is symmetric under the exchange of the two indices together with the exchange of $L$ and $R$:

$$
T_{+}=\mathbb{C}\bigl\{\tilde\Pi_{\mathrm{id},++},\ \vec\Pi_{\mathrm{nil},+-}\bigr\},\qquad T_{-}=\mathbb{C}\bigl\{\vec\Pi_{\mathrm{nil},-+},\ \tilde\Pi_{\mathrm{id},--}\bigr\},
$$

the two minimal right ideals, each again a copy of spin $\tfrac12$ with weights $\pm\tfrac12$. **The two $2+2$ splits are the row split and the column split**, and they are different groupings of the same four corners.

**The two-sided reading.** The conjugation adds the two weights with the sign of the inverse, §*The Difference of the Two Indices* below, and the four units take the weights

| unit | corner | $\lambda_{\mathrm{Ad}}$ |
|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $++$ | $0$ |
| $\vec\Pi_{\mathrm{nil},+-}$ | $+-$ | $+1$ |
| $\vec\Pi_{\mathrm{nil},-+}$ | $-+$ | $-1$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $--$ | $0$ |

The string is $+1,0,0,-1$: symmetric, spaced by one, with the value $0$ twice. It is **not** irreducible, and the reason is in the table: the multiplicity two of the weight $0$ is the multiplicity of a type (the remark on a repeated weight in *The Criterion*). The two zero-weight units are $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$; their **sum** and **difference** separate the two types,

$$
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t\in\mathbb{C}e_t,\qquad
-i\bigl(\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}\bigr)=\vec u_{\mathrm r}\in\mathfrak{k},
$$

and the two mixed units, of weights $+1$ and $-1$, complete the triplet. So the two-sided reading is the isotypic decomposition

$$
\mathbb{B}=\mathbb{C}e_t\ \oplus\ \mathbb{C}\mathfrak{k},\qquad V_{0}\oplus V_{1},
$$

of dimensions $1$ and $3$, which is the Clebsch–Gordan series of the algebra under conjugation by the rotors.

**The two cuts are not the same cut, and neither refines the other.** The row and column cuts are $2+2$ by a one-sided index; the conjugation cut is $1+3$ by the parity of the pair. A Peirce basis carries all three readings, and the corners are the common refinement of the first two:

$$
\mathbb{B}_{\varsigma\varsigma'}=T_\varsigma\cap S_{\varsigma'},\qquad
\dim_{\mathbb{C}}\mathbb{B}_{\varsigma\varsigma'}=1 .
$$

## The Difference of the Two Indices

**Proposition (the adjoint weight is the difference).** Let $\mathrm{ad}_A=L_A-R_A$ be the inner derivation by $A=\tfrac12\vec u_{\mathrm r}$. For $X\in\mathbb{B}_{\varsigma\varsigma'}$,

$$
\mathrm{ad}_A X=-\frac{i}{2}\,(\varsigma-\varsigma')\,X,\qquad
\lambda_{\mathrm{Ad}}=\lambda_L-\lambda_R=\frac{\varsigma-\varsigma'}{2}.
$$

*Proof.* $L_A X=-\tfrac{i}{2}\varsigma X$ and $R_A X=-\tfrac{i}{2}\varsigma' X$ by the lemma, since $\vec u_{\mathrm r}=-i(i\vec u_{\mathrm r})$; subtract and apply the definition of the weight. ∎

**Corollary (the cross product reads the difference).** On the vector part the derivation is the cross product, $\mathrm{ad}_A\vec v=\vec u_{\mathrm r}\times\vec v$ (the second identity of *The Rotation Action*), and the weights are $(0,+1,-1)$ on $\vec u_{\mathrm r}$, $\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}$ and $\vec u_{\mathrm r2}-i\vec u_{\mathrm r3}$. The two descriptions agree term by term: the axis is the difference $+1-(+1)=0$ of the two diagonal readings, and the two circular directions are the two mixed corners.

**The tensor reading.** An element of the diagonal group acts on the algebra on the left through one slot and on the right through the other, and the second slot is the dual (*The Clebsch–Gordan Decomposition*, §*The Two Slots*). So

$$
\mathrm{Ad}_u=L_u\circ R_{u^{-1}},\qquad
\lambda_{\mathrm{Ad}}=\lambda_L+(-\lambda_R),
$$

and the two-sided weight is the sum of a left weight and the negative of a right weight. This is the arithmetic of a tensor product: on $V_{j_1}\otimes V_{j_2}$ the weights are $\mu_1+\mu_2$, and here $\mu_1=\lambda_L$, $\mu_2=-\lambda_R$. **The summand to add is $-\lambda_R$ and not $\lambda_R$**, and the four corners, in corner order, give

| corner | unit | $\lambda_L$ | $-\lambda_R$ | $\lambda_L+(-\lambda_R)$ |
|---|---|---|---|---|
| $++$ | $\tilde\Pi_{\mathrm{id},++}$ | $+\tfrac12$ | $-\tfrac12$ | $0$ |
| $+-$ | $\vec\Pi_{\mathrm{nil},+-}$ | $+\tfrac12$ | $+\tfrac12$ | $+1$ |
| $-+$ | $\vec\Pi_{\mathrm{nil},-+}$ | $-\tfrac12$ | $-\tfrac12$ | $-1$ |
| $--$ | $\tilde\Pi_{\mathrm{id},--}$ | $-\tfrac12$ | $+\tfrac12$ | $0$ |

which are exactly the four entries of the table of §*The Two Readings of One Table*, in the same order. The arithmetic is $(\pm\tfrac12)+(\pm\tfrac12)$: the two terms **cancel** on the two diagonal corners, where $\lambda_L=\lambda_R$ and $-\lambda_R$ therefore carries the opposite sign, and they **agree** on the two mixed ones, where $\lambda_L=-\lambda_R$, giving $+1$ on $+-$ and $-1$ on $-+$. **Read as $\lambda_L+\lambda_R$ the slogan is false**: that sum puts $1$ on the diagonal corners and $0$ on the mixed ones, so it would give the singlet the triplet's weight and the triplet the singlet's.

**Which combination makes which summand.** The weight-$0$ space is spanned by the two diagonal corners, and those are exactly the units on which the two one-sided readings are equal, $\lambda_L=\lambda_R$; the mixed corners are where they are opposite, $\lambda_L=-\lambda_R$, and there $\lambda_{\mathrm{Ad}}=\pm1$. The two types that share the weight $0$ are separated inside that space by addition and subtraction of the two units: the **sum** is the singlet,

$$
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t\in\mathbb{C}e_t,
$$

and the **difference** is the axis of the triplet,

$$
-i\bigl(\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}\bigr)=\vec u_{\mathrm r}\in\mathfrak{k}.
$$

The two mixed units, of weights $+1$ and $-1$, are the remaining two vectors of the triplet. So the algebra carries $V_1\oplus V_0$ under conjugation and $V_{1/2}\oplus V_{1/2}$ under left multiplication, and both readings are read inside the one table.

**Remark (why the two-sided string is integral).** A rotation acts on the algebra by an algebra map, so its generator is a derivation, so its weights are differences of the two one-sided weights. A one-sided action is not an action by algebra maps — a left multiplication carries one factor and not a product of two — and its weights are halves. The integrality of the two-sided string and the half-integrality of the one-sided string are the same statement read from two sides, and the statement is that the two-sided action consumes the axis twice.

## The Bases of the Two Carriers

**Nothing new is built.** The Peirce basis is one basis of the algebra; the basis of each carrier is a selection from it or a recombination of it.

$$
\text{spin }\tfrac12:\quad S_{+}=\mathbb{C}\bigl\{\tilde\Pi_{\mathrm{id},++},\ \vec\Pi_{\mathrm{nil},-+}\bigr\},
\qquad
\text{spin }1:\quad \mathbb{C}\mathfrak{k}=\mathbb{C}\bigl\{-i(\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}),\ 2\vec\Pi_{\mathrm{nil},+-},\ -2\vec\Pi_{\mathrm{nil},-+}\bigr\}.
$$

The first is two of the four units, kept as they stand: they are already a weight basis, with weights $+\tfrac12$ and $-\tfrac12$. The second is three fixed combinations: the diagonal difference carries the weight $0$ of the triplet, and the two mixed units carry $\pm1$ after the factor $2$, which is the normalization that makes them $\vec u_{\mathrm r2}\pm i\vec u_{\mathrm r3}$ rather than half of it. In both cases the coefficients are read off the table of §*The Joint Eigenbasis* and nothing else.

**The common origin, in one line.** The four units are the joint eigenvectors; a carrier is a set of weight vectors whose string is simple and spaced by one; the two spins are the two strings. **The Peirce basis is the common eigenbasis of the two spins, and the difference between the spins is which generator is diagonalised.**

## The Axis Is Not a Datum of the Carrier

**Two different words.** The spin-half carrier is the plane $\Sigma(\vec u_{\mathrm r})=\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})$, and it changes with $\vec u_{\mathrm r}$: it is invariant under the rotations about its own axis and under no others, and the smallest invariant space containing it has real dimension four (*The Carriers*, §*The Plane*). The axis is therefore part of the carrier's name, and the family is indexed by the **unit sphere of axes, $S^2$, and not by its quotient**: the map $\vec u_{\mathrm r}\mapsto\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})$ is injective, $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tilde\Pi_{\mathrm{id},++}(\vec v)$ forcing $\vec u=\vec v$, and the opposite axis gives the other corner line, $\mathbb{C}\tilde\Pi_{\mathrm{id},++}(-\vec u_{\mathrm r})=\mathbb{C}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})$. **The orientation of the axis matters.** What the quotient $\vec u_{\mathrm r}\sim-\vec u_{\mathrm r}$ does index is the **unordered pair** of idempotents, hence the splitting $\mathbb{B}=S_+\oplus S_-$; that is the $\mathbb{RP}^2$ of *The Spin-Half Biquaternion Space*, and it is not the index set of the plane.

The spin-one carrier is $\mathfrak{k}$, and $\operatorname{Ad}_u$ preserves $\mathfrak{k}$ for every unitary $u$: it is one space, invariant under the whole group, and no axis enters its definition. So the axis is a **frame** for $\mathfrak{k}$ and a **parameter** for $\Sigma$.

**Why the same basis serves both anyway.** The Peirce basis is a basis of the algebra, not of a carrier. At a declared axis it diagonalises both multipliers, and every carrier is read inside it. The spin-half carrier is a *corner line* of that basis; the spin-one carrier is a *recombination of all four units*. So the axis is needed to write either basis, and it is needed to *name* only the spin-half carrier.

**The residual asymmetry.** For the plane, the axis of the carrier and the axis of the element coincide: $\lambda\tilde\Pi_{\mathrm{id},++}$ is built from the same $\vec u_{\mathrm r}$ that names the plane. For the vector part they need not: the element $\vec v$ carries its own direction $\vec n=\vec v/\lvert\vec v\rvert$, which is canonical, and a table at a declared axis is a reading in a frame that may differ from $\vec n$ (*The Own Axis of an Element of the Vector Part*). The machinery is common; the coincidence of the two axes is not.

## The Sign of a Weight

**The ambiguity.** The generator $A=\tfrac12\vec u_{\mathrm r}$ is anti-Hermitian, so its eigenvalues are purely imaginary and a real weight is defined by a choice of sign. The corpus contains both choices: the definition "$i\lambda$ is an eigenvalue" and the definition "$\lambda$ is the eigenvalue of $iA$". They differ by $\lambda\mapsto-\lambda$.

**Why no statement of the corpus breaks.** Every string in the corpus is symmetric about zero — $\{\pm\tfrac12\}$, $\{0,\pm1\}$ — and the largest weight is the same for $\lambda$ and $-\lambda$. A sign convention is therefore invisible in every sentence that quotes a set, a multiplicity, a dimension or a label.

**Where it becomes visible, and the choice made here.** It becomes visible in a per-state assignment: whether $\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}$ has weight $+1$ or $-1$, and whether the unit $\tilde\Pi_{\mathrm{id},++}$ has left weight $+\tfrac12$ or $-\tfrac12$. The tables above use

$$
\varrho(A)\xi=-i\lambda\,\xi,
$$

which gives $\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}$ the weight $+1$, so that the mixed corner $\mathbb{B}_{+-}$ carries $+1$ and the pure imaginary direction $i\vec u_{\mathrm r}$ carries $0$. This is the convention of *The Clebsch–Gordan Decomposition*, and it is the one that makes the two-sided weight the difference $\lambda_L-\lambda_R$ rather than its negative. The other convention gives the same tables with every sign reversed; the identity $\lambda_{\mathrm{Ad}}=\lambda_L-\lambda_R$ holds in both, because both sides change sign together.

**What the reversal looks like, and how to recognise it.** The corpus's other **definition** — $\lambda$ such that $i\lambda$ is an eigenvalue, the definition of *The Carriers, the Representation, the Spin and the Closure*, §*The Rotation Action* — numbers every weight by the opposite sign. Recomputed under it, the two-sided table is this one with the two mixed entries exchanged, $\vec\Pi_{\mathrm{nil},+-}$ carrying $-1$ and $\vec\Pi_{\mathrm{nil},-+}$ carrying $+1$, the two zeros fixed. The table **printed** in *The Carriers*, however, uses the Hermitian reading adopted here, so the two printed tables agree entry for entry. **A reader who recomputes with the $i\lambda$ definition and finds the mixed entries exchanged has found the convention and not a disagreement**: the multiset $\{+1,0,0,-1\}$ and the two identities $\lambda_{\mathrm{Ad}}=\lambda_L-\lambda_R$ and $\lambda_{\mathrm{Ad}}=\lambda_L+(-\lambda_R)$ are unchanged.

## Summary

The Peirce index pair is a pair of weights. The four units are a joint eigenbasis of $L_{i\vec u_{\mathrm r}}$ and $R_{i\vec u_{\mathrm r}}$ with eigenvalues $\varsigma,\varsigma'$, so each carries $\lambda_L=\tfrac{\varsigma}{2}$ and $\lambda_R=\tfrac{\varsigma'}{2}$; the one-sided actions read one weight each and give $+\tfrac12,+\tfrac12,-\tfrac12,-\tfrac12$, which is $\tfrac12\oplus\tfrac12$ grouped by ideal; the conjugation reads the difference and gives $+1,0,0,-1$, which is $1\oplus3$ under the parity of the pair. The link is $\mathrm{Ad}_u=L_uR_{u^{-1}}$, so the arithmetic of the link is $\lambda_L+(-\lambda_R)$: it is $0$ on the diagonal corners, where the two readings are equal, and $\pm1$ on the mixed ones, where they are opposite.

So one axis, one pair of idempotents and one Peirce basis serve both spins, because the basis is adapted to both sides of the product. The two carriers differ in what they select from it: a corner line for spin $\tfrac12$, a recombination of all four units for spin $1$; and they differ in whether the axis is a parameter of the carrier or only a frame for it.

## The Boxed Summary

| the point | in plain words |
|---|---|
| the question | Is the Peirce sign pair a weight pair? |
| the lemma | Left multiplication by the imaginary axis has eigenvalue $\varsigma$ on the corner $\varsigma\varsigma'$, right multiplication has $\varsigma'$. |
| the two weights | $\lambda_L=\tfrac{\varsigma}{2}$ and $\lambda_R=\tfrac{\varsigma'}{2}$, one per side. |
| the one-sided string | $+\tfrac12,+\tfrac12,-\tfrac12,-\tfrac12$, which is spin $\tfrac12$ twice. |
| the two-sided string | $+1,0,0,-1$, which is spin $1$ and spin $0$. |
| the link | Conjugation is left times the inverse right, so the weights subtract: $\lambda_{\mathrm{Ad}}=\lambda_L-\lambda_R$. |
| the arithmetic | $\lambda_L+(-\lambda_R)$: $0$ on the diagonal corners, where $\lambda_L=\lambda_R$, and $\pm1$ on the mixed ones, where $\lambda_L=-\lambda_R$. |
| the singlet and the axis | The two diagonal units **sum** to the singlet, $e_t=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}$, and **differ** into the triplet's axis, $\vec u_{\mathrm r}=-i(\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--})$. |
| the common basis | One Peirce basis, adapted to both sides. |
| what spin $\tfrac12$ selects | Two units of one ideal: a corner-line carrier, with the axis as a parameter. |
| what spin $1$ selects | All four units recombined: the triplet inside the algebra, with the axis only a frame. |
| the moral | The two spins are two readings of one table, and the table is the Peirce basis. |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, real dimension $8$ |
| $L_a$, $R_b$ | left and right multiplication, $L_a(X)=aX$, $R_b(X)=Xb$ |
| $\vec u_{\mathrm r}$ | a real unit axis, $\vec u_{\mathrm r}^{2}=-e_t$ |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | the idempotents $\tfrac12(e_t\pm i\vec u_{\mathrm r})$ |
| $\vec\Pi_{\mathrm{nil},+-},\quad \vec\Pi_{\mathrm{nil},-+}$ | the mixed Peirce units $\tfrac12(\pm\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})$ |
| $\mathbb{B}_{\varsigma\varsigma'}$ | the corner $\tilde\Pi_{\mathrm{id},\varsigma}\mathbb{B}\tilde\Pi_{\mathrm{id},\varsigma'}$ |
| $S_{+}=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_{-}=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | the minimal left ideals, the $2+2$ |
| $T_{+}=\tilde\Pi_{\mathrm{id},++}\mathbb{B},\quad T_{-}=\tilde\Pi_{\mathrm{id},--}\mathbb{B}$ | the minimal right ideals |
| $A(\vec u_{\mathrm r})=\tfrac12\vec u_{\mathrm r}$ | the anti-Hermitian generator |
| $\lambda_L,\lambda_R$ | the one-sided weights, $\tfrac{\varsigma}{2}$ and $\tfrac{\varsigma'}{2}$ |
| $\lambda_{\mathrm{Ad}}$ | the two-sided weight, $\lambda_L-\lambda_R=\tfrac{\varsigma-\varsigma'}{2}$ |
| $\mathfrak{k}$ | the real vector part, the spin-one carrier |
| $V_0,V_1,V_{1/2}$ | the irreducible carriers of labels $0,1,\tfrac12$ |

## Further Reading

- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the four corners, their parity and the product rule
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the four units, the product table and the frame group
- [The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html), for the chain from the declared axis to the Peirce basis
- [The Carriers, the Representation, the Spin and the Closure](the-carriers-the-representation-the-spin-and-the-closure.html), for the three carriers, the criterion of irreducibility and the weights at a general axis
- [The Clebsch–Gordan Decomposition of the Biquaternion Algebra](the-clebsch-gordan-decomposition-of-the-biquaternion-algebra.html), for the series $\mathbb{B}=V_{1/2}\otimes V_{1/2}=V_1\oplus V_0$
- [The Spin-One Anti-Hermitian Subspace](the-spin-one-anti-hermitian-subspace.html), for the carrier $\mathfrak{k}$, the cross product and the three weights
- [The Spin-Half Biquaternion Space and the Radial Split](the-spin-half-biquaternion-space-and-the-radial-split.html), for the plane as a corner line
- [Operator Chirality on the Biquaternion Algebra](operator-chirality-on-the-biquaternion-algebra.html), for the identity $\tfrac12(\mathrm I+L_{i\vec u_{\mathrm r}})=L_{\tilde\Pi_{\mathrm{id},++}}$ and the two slots
- [The Peirce Coordinates of the Vector Part](the-peirce-coordinates-of-the-vector-part.html), for the table of a vector in this basis
