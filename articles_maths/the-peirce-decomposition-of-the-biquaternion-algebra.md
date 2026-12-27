# __Peirce Decompositions of the Biquaternion Algebra__

## Introduction

The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ has complex dimension four. A complete orthogonal family of two nonzero idempotents, an element pair $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ with

$$
\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_{t},
$$

cuts $\mathbb{B}$ into four complex lines

$$
\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t},\qquad s,t\in\{+,-\}.
$$

The family is the only input. The signs are labels of the pair. No element of a mixed line is chosen, and no basis is chosen. Each such family gives its own Peirce decomposition, and the algebra carries as many as it carries families; the plural in the title records this, and the article keeps the family as the variable throughout.

The article defines the family and the four lines, proves that each line is one-dimensional and that the lines sum directly, computes their multiplication rule, reads the two indices that the family assigns to each line, identifies the two mixed components, splits each of them into a Hermitian and an anti-Hermitian half, records the parity of the cut, and says what the cut does not give. The choice of an element in each line and its frame group are *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*; the coordinates and the ideals are *The Polarized Module of the Biquaternion Algebra*. An example is given at the end.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article — the axis, the ordered completion, the oriented orthonormal basis and the Peirce basis — is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article defines its object for its own sake and needs no declared direction; the reader who wants the chain reads it there.

## The Family

**Definition.** A family $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ is **complete, orthogonal and idempotent** when

$$
\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_{t}.
$$

It is **nondegenerate** when $\tilde\Pi_{\mathrm{id},++}\ne0,\quad \tilde\Pi_{\mathrm{id},--}\ne0$. The signs $+$ and $-$ are the two labels of the pair; exchanging them exchanges the two indices everywhere and leaves the unordered family unchanged.

**The family is not canonical.** The algebra carries no preferred family. Different families give different cuts of the same algebra.

## From One Idempotent to Its Complement

**Proposition.** Let $\tilde Q_{\mathrm{id}}\in\mathbb{B}$ be an idempotent with $\tilde Q_{\mathrm{id}}\ne0$ and $\tilde Q_{\mathrm{id}}\ne e_{t}$. Put $\tilde Q_{\mathrm{id}}'=e_{t}-\tilde Q_{\mathrm{id}}$. Then $\tilde Q_{\mathrm{id}}'$ is idempotent, nonzero, orthogonal to $\tilde Q_{\mathrm{id}}$, and $\tilde Q_{\mathrm{id}}+\tilde Q_{\mathrm{id}}'=e_{t}$. Conversely every nondegenerate complete family of two idempotents is obtained in this way from either of its members.

**Proof.** $(\tilde Q_{\mathrm{id}}')^{2}=e_{t}-2\tilde Q_{\mathrm{id}}+\tilde Q_{\mathrm{id}}^{2}=e_{t}-\tilde Q_{\mathrm{id}}=\tilde Q_{\mathrm{id}}'$, and $\tilde Q_{\mathrm{id}}\tilde Q_{\mathrm{id}}'=\tilde Q_{\mathrm{id}}-\tilde Q_{\mathrm{id}}^{2}=0=\tilde Q_{\mathrm{id}}'\tilde Q_{\mathrm{id}}$. The member $\tilde Q_{\mathrm{id}}'$ is nonzero because $\tilde Q_{\mathrm{id}}\ne e_{t}$, and $\tilde Q_{\mathrm{id}}$ is nonzero by hypothesis. The converse is the computation $e_{t}-\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},--}$ and $e_{t}-\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},++}$.

The proposition says that the family is the same data as a nontrivial idempotent, together with the choice of which member carries the label $+$. The Peirce corners of the pair are

$$
\mathbb{B}_{++}=\tilde Q_{\mathrm{id}}\mathbb{B}\tilde Q_{\mathrm{id}},\qquad
\mathbb{B}_{+-}=\tilde Q_{\mathrm{id}}\mathbb{B}\tilde Q_{\mathrm{id}}',\qquad
\mathbb{B}_{-+}=\tilde Q_{\mathrm{id}}'\mathbb{B}\tilde Q_{\mathrm{id}},\qquad
\mathbb{B}_{--}=\tilde Q_{\mathrm{id}}'\mathbb{B}\tilde Q_{\mathrm{id}}'.
$$

## The Peirce Decompositions

**Definition.** For $s,t\in\{+,-\}$ the **Peirce line** is $\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}$.

**Lemma.** Let $A$ be a simple unital algebra, and let $e,f\in A$ be nonzero idempotents. Then $eAf\ne0$.

**Proof.** Suppose $eAf=0$. Then $e(AfA)=0$. The set $AfA$ is stable under multiplication on the left and on the right by $A$ and contains $f=f^{2}$, hence it is nonzero; by simplicity $AfA=A$. So $eA=0$, and then $e=e^{2}=0$, against the hypothesis.

**Theorem.** Each $\mathbb{B}_{st}$ is a complex line, and

$$
\mathbb{B}=\mathbb{B}_{++}\oplus\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}\oplus\mathbb{B}_{--}.
$$

**Proof.** The sum is direct: if $\sum_{s,t}Q_{st}=0$ with $Q_{st}\in\mathbb{B}_{st}$, then multiplying on the left by $\tilde\Pi_{\mathrm{id},s}$ and on the right by $\tilde\Pi_{\mathrm{id},t}$ gives $Q_{st}=0$. It is all of $\mathbb{B}$ because

$$
\tilde Q=(\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})\tilde Q(\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})
=\sum_{s,t}\tilde\Pi_{\mathrm{id},s}\tilde Q\tilde\Pi_{\mathrm{id},t}
$$

for every $\tilde Q\in\mathbb{B}$. Each corner is nonzero: the diagonal corner contains $\tilde\Pi_{\mathrm{id},s}$, and the mixed corners are nonzero by the lemma, since $\mathbb{B}$ is simple (*The Plain Bilinear Product*). The algebra has complex dimension four, the sum is direct, and it has four nonzero summands; hence each summand is one-dimensional.

### The Biquaternion Case

The four lines are the whole content of the cut. The diagonal lines are

$$
\mathbb{B}_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++},\qquad
\mathbb{B}_{--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--},
$$

and the two mixed lines are nilpotent lines: every element of $\mathbb{B}_{+-}$ or of $\mathbb{B}_{-+}$ squares to zero. The idempotents $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ are primitive, because their corners are lines. The coarse split by the single idempotent $\tilde\Pi_{\mathrm{id},++}$ and the fine split by the pair have the same four corners.

**The family has four real parameters.** Under the matrix model $\mathbb{B}\cong M_{2}(\mathbb{C})$, a nontrivial idempotent is a rank-one projection: its image is a line in $\mathbb{C}^{2}$ and its kernel is a complementary line. The image is a point of $\mathbb{P}^{1}$, of one complex parameter, and the kernel is a point of $\mathbb{P}^{1}$ different from the image, of one complex parameter. The family therefore has complex dimension two, that is real dimension four. The labels $+$ and $-$ are discrete and do not change the dimension.

## The Multiplication Rule

**Theorem.** For $s,t,u,v\in\{+,-\}$,

$$
\mathbb{B}_{st}\mathbb{B}_{uv}\subseteq\delta_{tu}\mathbb{B}_{sv}.
$$

**Proof.** For $\tilde Q,\tilde Q'\in\mathbb{B}$,

$$
(\tilde\Pi_{\mathrm{id},s}\tilde Q\tilde\Pi_{\mathrm{id},t})(\tilde\Pi_{\mathrm{id},u}\tilde Q'\tilde\Pi_{\mathrm{id},v})
=\tilde\Pi_{\mathrm{id},s}\tilde Q(\tilde\Pi_{\mathrm{id},t}\tilde\Pi_{\mathrm{id},u})\tilde Q'\tilde\Pi_{\mathrm{id},v}
=\delta_{tu}\,\tilde\Pi_{\mathrm{id},s}\tilde Q\tilde Q'\tilde\Pi_{\mathrm{id},v},
$$

which lies in $\mathbb{B}_{sv}$ when $t=u$ and is zero otherwise.

The right index of the first factor must equal the left index of the second; the product runs from the left index of the first to the right index of the second. The mixed lines are square-zero, and the diagonal lines are the two idempotent lines.

## The Two Indices

**The left and right indices are the two idempotents that act as the identity.** For $\tilde Q\in\mathbb{B}_{st}$,

$$
\tilde\Pi_{\mathrm{id},s}\tilde Q=\tilde Q,\qquad \tilde Q\tilde\Pi_{\mathrm{id},t}=\tilde Q.
$$

Conversely, if both equations hold, then

$$
\tilde Q=\tilde\Pi_{\mathrm{id},s}\tilde Q\tilde\Pi_{\mathrm{id},t}\in\mathbb{B}_{st}.
$$

| Corner | Left index | Right index |
|---|---|---|
| $\mathbb{B}_{++}$ | $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},++}$ |
| $\mathbb{B}_{+-}$ | $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},--}$ |
| $\mathbb{B}_{-+}$ | $\tilde\Pi_{\mathrm{id},--}$ | $\tilde\Pi_{\mathrm{id},++}$ |
| $\mathbb{B}_{--}$ | $\tilde\Pi_{\mathrm{id},--}$ | $\tilde\Pi_{\mathrm{id},--}$ |

The diagonal lines have equal indices and the mixed lines have different indices. The two indices are the Peirce indices.

## The Two Mixed Components

**Proposition.** Let $u\in\mathbb{B}_{+-}$ be nonzero. Left multiplication by $u$ is an isomorphism from $\mathbb{B}_{-+}$ onto $\mathbb{B}_{++}$, maps $\mathbb{B}_{--}$ onto $\mathbb{B}_{+-}$, and kills $\mathbb{B}_{++}$ and $\mathbb{B}_{+-}$. Let $v\in\mathbb{B}_{-+}$ be nonzero. Left multiplication by $v$ is an isomorphism from $\mathbb{B}_{++}$ onto $\mathbb{B}_{-+}$, maps $\mathbb{B}_{+-}$ onto $\mathbb{B}_{--}$, and kills $\mathbb{B}_{-+}$ and $\mathbb{B}_{--}$.

**Proof.** The corner rule gives $u\mathbb{B}_{-+}\subseteq\mathbb{B}_{++}$, $u\mathbb{B}_{++}=0$, $u\mathbb{B}_{--}\subseteq\mathbb{B}_{+-}$ with $u\tilde\Pi_{\mathrm{id},--}=u\ne0$, and $u\mathbb{B}_{+-}=0$. The product $\mathbb{B}_{+-}\mathbb{B}_{-+}$ is nonzero by the lemma of §*The Peirce Decompositions*, and $\mathbb{B}_{-+}$ is a line, so $u\mathbb{B}_{-+}\ne0$ for every nonzero $u$. A nonzero linear map between two lines is an isomorphism. The same argument with the signs exchanged gives the statement for $v$, and $v\tilde\Pi_{\mathrm{id},++}=v\ne0$ is the direct witness.

The two isomorphisms are inverse up to the normalization of the pair. If $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}$ and $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}$ satisfy

$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},
$$

then left multiplication by $\vec\Pi_{\mathrm{nil},-+}$ is the inverse of left multiplication by $\vec\Pi_{\mathrm{nil},+-}$ on $\mathbb{B}_{-+}$, and the two maps are inverse isomorphisms between $\mathbb{B}_{-+}$ and $\mathbb{B}_{++}$. Without the normalization, the pair is defined only up to reciprocal scale, and that scale is the frame group treated in *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*. No basis of either line is fixed by the family.

## The Hermitian Halves of a Mixed Corner

**A nilpotent splits into one element of each half.**

$$
\tfrac12\bigl(\vec\Pi_{\mathrm{nil},+-}+\vec\Pi_{\mathrm{nil},-+}\bigr)=\tfrac12\,i\vec u_{\mathrm r3}\qquad(\text{Hermitian}),\qquad
\tfrac12\bigl(\vec\Pi_{\mathrm{nil},+-}-\vec\Pi_{\mathrm{nil},-+}\bigr)=\tfrac12\,\vec u_{\mathrm r2}\qquad(\text{anti-Hermitian}).
$$

The first is Hermitian because $i\vec u_{\mathrm r3}$ is a real axis dressed by the central $i$; the second is anti-Hermitian because a real pure element is. This is the mirror relation $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$ inside a single corner: one corner element, two halves, one in each sector. The map is invertible,

$$
\vec\Pi_{\mathrm{nil},+-}=\Phi_3+\Phi_2,\qquad \vec\Pi_{\mathrm{nil},-+}=\Phi_3-\Phi_2,
\qquad
\Phi_3:=\tfrac12\bigl(\vec\Pi_{\mathrm{nil},+-}+\vec\Pi_{\mathrm{nil},-+}\bigr),\quad \Phi_2:=\tfrac12\bigl(\vec\Pi_{\mathrm{nil},+-}-\vec\Pi_{\mathrm{nil},-+}\bigr),
$$

so the two halves are a change of coordinates on the same two real dimensions: no freedom is removed and none is added. What they change is **type** — $\Phi_3$ is Hermitian and $\Phi_2$ anti-Hermitian — and that is the only reason the pair looks more natural than the nilpotents themselves.

**The anti-Hermitian half exchanges the idempotents.**

$$
\tfrac12\bigl(\vec\Pi_{\mathrm{nil},+-}-\vec\Pi_{\mathrm{nil},-+}\bigr)\,\tilde\Pi_{\mathrm{id},++}
=\tilde\Pi_{\mathrm{id},--}\,\tfrac12\bigl(\vec\Pi_{\mathrm{nil},+-}-\vec\Pi_{\mathrm{nil},-+}\bigr).
$$

So the operation that carries one value of an element into the other is the anti-Hermitian half of a nilpotent, and its direction is a real transverse axis: the generator is transverse, the transverse plane is two-dimensional, and every direction in it is an equally good generator. Which one is used is a choice of frame and not a property of the algebra.

**Both halves are transverse.** Neither $\vec u_{\mathrm r2}$ nor $\vec u_{\mathrm r3}$ has a component along $\vec u_{\mathrm r}$; both lie in $\vec u_{\mathrm r}^{\perp}$. The nilpotents carry nothing about the axis itself, only about the plane perpendicular to it. The whole of the axis is in the idempotents, which is also why

$$
\vec u_{\mathrm r}\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}\vec u_{\mathrm r}=- i\tilde\Pi_{\mathrm{id},++},
\qquad
\vec u_{\mathrm r}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\vec u_{\mathrm r}=+ i\tilde\Pi_{\mathrm{id},--},
$$

so that the idempotents are the eigenlines of the axis.

**Under a rotation of the transverse frame the halves rotate with it.** With $\vec u_{\mathrm r2}'=\cos\theta_{\mathrm{rot}}\,\vec u_{\mathrm r2}+\sin\theta_{\mathrm{rot}}\,\vec u_{\mathrm r3}$ and $\vec u_{\mathrm r3}'=-\sin\theta_{\mathrm{rot}}\,\vec u_{\mathrm r2}+\cos\theta_{\mathrm{rot}}\,\vec u_{\mathrm r3}$,

$$
\tfrac12\bigl(\vec\Pi_{\mathrm{nil},+-}'+\vec\Pi_{\mathrm{nil},-+}'\bigr)=\tfrac12\,i\vec u_{\mathrm r3}',
\qquad
\tfrac12\bigl(\vec\Pi_{\mathrm{nil},+-}'-\vec\Pi_{\mathrm{nil},-+}'\bigr)=\tfrac12\,\vec u_{\mathrm r2}',
$$

*Proof.* The primed nilpotents are $e^{- i\theta_{\mathrm{rot}}}\vec\Pi_{\mathrm{nil},+-},\quad e^{+ i\theta_{\mathrm{rot}}}\vec\Pi_{\mathrm{nil},-+}$, so

$$
\tfrac12\bigl(e^{-i\theta_{\mathrm{rot}}}\vec\Pi_{\mathrm{nil},+-}+e^{i\theta_{\mathrm{rot}}}\vec\Pi_{\mathrm{nil},-+}\bigr)
=\tfrac14\Bigl[\vec u_{\mathrm r2}\bigl(e^{-i\theta_{\mathrm{rot}}}-e^{i\theta_{\mathrm{rot}}}\bigr)+i\vec u_{\mathrm r3}\bigl(e^{-i\theta_{\mathrm{rot}}}+e^{i\theta_{\mathrm{rot}}}\bigr)\Bigr]
=\tfrac12\bigl(-i\sin\theta_{\mathrm{rot}}\,\vec u_{\mathrm r2}+i\cos\theta_{\mathrm{rot}}\,\vec u_{\mathrm r3}\bigr)=\tfrac12\,i\vec u_{\mathrm r3}',
$$

and the difference gives $\tfrac14\bigl[2\cos\theta_{\mathrm{rot}}\,\vec u_{\mathrm r2}+2\sin\theta_{\mathrm{rot}}\,\vec u_{\mathrm r3}\bigr]=\tfrac12\vec u_{\mathrm r2}'$ in the same way.

So the Hermitian half of the corner is canonical up to a sign of the axis $\vec u_{\mathrm r3}$, and its direction is a point of the frame circle of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*The Indefinite Form*: what the frame adds to the axis is exactly the phase that rotates the two halves in the transverse plane.

## The Decomposition as a Grading

**The diagonal lines form a subalgebra, and the mixed part is stable under it on both sides.** Put

$$
A_{0}=\mathbb{B}_{++}\oplus\mathbb{B}_{--},\qquad
A_{1}=\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}.
$$

The product rule reads

$$
A_{0}A_{0}\subseteq A_{0},\qquad
A_{0}A_{1}\subseteq A_{1},\qquad
A_{1}A_{0}\subseteq A_{1},\qquad
A_{1}A_{1}\subseteq A_{0}.
$$

Here $A_{0}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}$ is the commutative algebra $\mathbb{C}\times\mathbb{C}$ with unit $e_{t}$, and $A_{1}$ is the sum of the two mixed lines. The parity of a corner $\mathbb{B}_{st}$ is the product $st$, which is $+1$ on the diagonal and $-1$ on the mixed lines. The parity is a consequence of the two-term family; it is not an extra input.

**The corners are eigenspaces, and the index is a weight.** The corners are not only the blocks of the product rule. Each is the joint eigenspace of the two multipliers by the imaginary axis,

$$
L_{i\vec u_{\mathrm r}}X=\varsigma X,\qquad R_{i\vec u_{\mathrm r}}X=\varsigma' X\qquad \bigl(X\in\mathbb{B}_{\varsigma\varsigma'}\bigr),
$$

because $i\vec u_{\mathrm r}\tilde\Pi_{\mathrm{id},\varsigma}=\varsigma\tilde\Pi_{\mathrm{id},\varsigma}$ on the left and $\tilde\Pi_{\mathrm{id},\varsigma'}i\vec u_{\mathrm r}=\varsigma'\tilde\Pi_{\mathrm{id},\varsigma'}$ on the right. So the index pair is exactly the pair of eigenvalues of the two multipliers, and in the weights of the rotor group the corner carries $\lambda_L=\tfrac{\varsigma}{2}$ and $\lambda_R=\tfrac{\varsigma'}{2}$, with the conjugation reading their difference $\tfrac{\varsigma-\varsigma'}{2}$. **The parity $st$ is the sign of that difference:** the diagonal corners carry the weight $0$ and the mixed ones $\pm1$. This is the reason the decomposition is a spectral decomposition of the algebra and not only a block decomposition, and it is worked out unit by unit, with the two one-sided readings, in [The Peirce Index as a Pair of Weights](the-peirce-index-as-a-pair-of-weights.html).

## The Factorisation of the Non-Pure Zero Divisors

**Theorem.** Every non-pure zero divisor of the plain product is a scalar multiple of a product of two nilpotents. More precisely, let $\tilde Q$ be a non-pure zero divisor and $\tilde Q_{\mathrm{id}}=\tilde Q/(2Q_t)$ its idempotent. Then the mixed corners contain elements
$$
u\in\tilde Q_{\mathrm{id}}\mathbb{B}(e_t-\tilde Q_{\mathrm{id}}),\qquad
w\in(e_t-\tilde Q_{\mathrm{id}})\mathbb{B}\tilde Q_{\mathrm{id}},
$$
normalised so that $uw=\tilde Q_{\mathrm{id}}$, both square-zero, and
$$
\tilde Q=2Q_t\,uw,\qquad u^2=w^2=0.
$$

*Proof.* A non-pure zero divisor has $\langle\tilde Q\rangle_{\natural}=0$ and $Q_t\neq0$; the idempotent $\tilde Q_{\mathrm{id}}=\tilde Q/(2Q_t)$ is non-trivial. The mixed corners $\mathbb{B}_{+-}=\tilde Q_{\mathrm{id}}\mathbb{B}(e_t-\tilde Q_{\mathrm{id}})$ and $\mathbb{B}_{-+}=(e_t-\tilde Q_{\mathrm{id}})\mathbb{B}\tilde Q_{\mathrm{id}}$ are complex lines, by the theorem of §*The Peirce Decompositions*. Choose nonzero $u\in\mathbb{B}_{+-}$ and $w\in\mathbb{B}_{-+}$. Each is square-zero because a product of two mixed corners in the same order vanishes, $u^2\in\mathbb{B}_{+-}\mathbb{B}_{+-}=0$ and $w^2\in\mathbb{B}_{-+}\mathbb{B}_{-+}=0$. The product $uw$ lies in $\mathbb{B}_{++}=\mathbb{C}\tilde Q_{\mathrm{id}}$ and is nonzero: if $uw=0$, then $\mathbb{B}u\mathbb{B}$ is the whole simple algebra $\mathbb{B}$ because $u\neq0$, and $\mathbb{B}u\mathbb{B}w=0$ would force $\mathbb{B}w=0$, against $w\neq0$. Hence $uw=\alpha\tilde Q_{\mathrm{id}}$ with $\alpha\neq0$. Replacing $u$ by $u/\alpha$ and $w$ by $w$ gives $uw=\tilde Q_{\mathrm{id}}$; equivalently, the reciprocal rescaling $\tilde\Pi_{\mathrm{nil},+-}\mapsto\mu\tilde\Pi_{\mathrm{nil},+-}$, $\tilde\Pi_{\mathrm{nil},-+}\mapsto\mu^{-1}\tilde\Pi_{\mathrm{nil},-+}$ fixes the normalisation used in the stratum articles. Then $2Q_t\,uw=2Q_t\tilde Q_{\mathrm{id}}=\tilde Q$, and $u,w$ are nilpotent.

## What the Decomposition Does Not Give

The family gives the four lines and their multiplication. It gives no element of a mixed line, no basis and no frame freedom. The diagonal lines have canonical vectors, the idempotents. The mixed lines do not: each is a complex line with its zero element removed, and the choice of a point in it is an extra datum. That datum, and the freedom that remains after it, are *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*.

**When the family is the pair of a root of $+1$, the extra datum is computed and not chosen.** The root $\tilde{Ζ}$ is the datum: it fixes the two idempotents, and its coefficients fix a pair of elements whose sum and difference are the two mixed units. The basis is then written in closed form, with one form at a purely imaginary root and one at a non-Hermitian root, and the frame group is read off the root. The construction is *The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra*.

**The pair of the two trivial roots is the one family that carries no basis.** At $\tilde{Ζ}=\pm e_t$ one idempotent of the pair is $0$, two of the four lines vanish with it, and the surviving diagonal line is the whole algebra: there is no mixed line to carry an element. The degenerate family is therefore the image of the two central roots, and it is the only one the halving map produces.

**No decomposition relative to a nilpotent.** A Peirce decomposition relative to an element $\tilde Q$ would be a complete pair of idempotents commuting with $\tilde Q$, with $\tilde Q$ in the diagonal corners. A non-zero nilpotent commutes only with its centraliser $\mathbb{C}[\tilde Q]=\{ae_t+b\tilde Q\}$, whose only idempotents are $0$ and $e_t$; hence no Peirce decomposition relative to a nilpotent exists. A nilpotent can be placed wholly in a mixed corner of a pair that does not commute with it. The cases are worked out in [The Peirce Data of the N-Null Non-Radial Stratum](the-peirce-data-of-the-n-null-non-radial-stratum.html).

## Example: The Standard Family

The standard family is

$$
\tilde\Pi_{\mathrm{id},++}=\frac{e_{t}+i\vec e_{z}}{2},\qquad
\tilde\Pi_{\mathrm{id},--}=\frac{e_{t}-i\vec e_{z}}{2}.
$$

It is complete, orthogonal and idempotent: the two squares are the two idempotents, the product is zero, and the sum is $e_{t}$. The four lines are spanned by

$$
\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},+-}=\frac{i\vec e_{x}-\vec e_{y}}{2},\qquad
\vec\Pi_{\mathrm{nil},-+}=\frac{i\vec e_{x}+\vec e_{y}}{2},\qquad
\tilde\Pi_{\mathrm{id},--},
$$

with $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}$ and $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}$. The products are

$$
\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},+-}=\vec\Pi_{\mathrm{nil},+-}=\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++},
$$

$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}^{2}=\vec\Pi_{\mathrm{nil},-+}^{2}=0,
$$

and the other four products vanish. The standard family is Hermitian; it is one family among the four-real-parameter family of nontrivial idempotents, not a preferred one.

## Summary

A nondegenerate complete family $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ of two idempotents gives the four complex lines $\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}$, each of dimension one, with the product rule $\mathbb{B}_{st}\mathbb{B}_{uv}\subseteq\delta_{tu}\mathbb{B}_{sv}$. The diagonal lines are spanned by the idempotents and the mixed lines are nilpotent lines. The left and right Peirce indices are the two idempotents acting as the identity, and the mixed lines have different indices. The diagonal part is the subalgebra $\mathbb{C}\times\mathbb{C}$ and the two mixed lines are stable under multiplication by it on both sides; the cut carries a parity. The family has four real parameters and is not canonical. It fixes the four lines but no element inside a mixed line, no basis and no frame freedom. One family gives one Peirce decomposition, and the algebra carries one for each family it carries.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra |
| $e_{t},\vec e_{x},\vec e_{y},\vec e_{z}$ | The quaternion units |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | The two idempotents of the family |
| $\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}$ | A Peirce line |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | Nonzero elements of the mixed lines |
| $A_{0},A_{1}$ | The diagonal and mixed parts |

## Further Reading

- [The Biquaternion Algebra](the-plain-bilinear-product.html), for the units, the product table, the centre and simplicity.
- [Idempotents](the-two-idempotents-of-a-root-of-one.html), for the classification of the idempotents and the standard pair.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the choice of an element in each line and the frame group.
- [The Polarized Module of the Biquaternion Algebra](the-polarized-module-of-the-biquaternion-algebra.html), for the elements of the two ideals; the matrix form of the cut.
- [The Peirce Decomposition in $n$ Dimensions](the-peirce-decomposition-in-n-dimensions.html), for the general family.
- [Complementary Idempotents and the Peirce Decomposition](complementary-idempotents-and-the-peirce-decomposition.html), for the complement and the general corner rule.
