# __$\mathfrak{su}(2)$, $\mathfrak{su}(n)$ and the Anti-Hermitian Question in Biquaternion Language__

## Introduction

The question is small and it has two answers that look different. In $2\times2$ matrices, $\mathfrak{su}(2)$ is the set of anti-Hermitian traceless matrices, and the element

$$
X=\frac{i}{2}\bigl(x\sigma_1+y\sigma_2+z\sigma_3\bigr)
$$

belongs to it. In the biquaternion algebra $\mathbb{B}$, the same set is the space of real pure quaternions, and the image of $X$ is $-\tfrac12$ times a real pure quaternion. The two answers agree.

The agreement is worth writing down because four things go wrong when the translation is made in a hurry. A conjugation is mistaken for another one. A sign is invented inside the dictionary. An $i$ is rescaled away by hand. A one-dimensional subspace is named twice, once for the axis and once for the torus. Each of the four produces a statement that reads well and is false.

This article states the dictionary, proves the translation condition by condition, answers the question at $n=2$, and says exactly how much of the answer survives at $n>2$. It argues in one direction only: from the matrix statement to the biquaternion statement, with a warrant at each step.

**What is taken as known.** The base, the subspaces and the four conjugations are *Algebra and Element Conventions*. The $2\times2$ image and its forcing are *Matrix Representations Conventions*, §*The $2\times2$ Pauli Representation*. The five statements of the Lie correspondence, the constants $[T_a,T_b]=-2\varepsilon_{abc}T_c$ and the basis $T_a=i\sigma_a$ are *The Lie Correspondence for the Special Unitary Groups*. The two frames and the material coordinate are *Frame and Metric Conventions*.

**One rule of use.** The three arrays $\sigma_1,\sigma_2,\sigma_3$ appear here as a dictionary and never as objects of the algebra, in the sense of *Matrix Representations Conventions*, §*The Rule on Pauli and Gamma Matrices*. Every statement that this article asserts is a statement about $\mathbb{B}$, and each is verified on the algebra itself, not on the arrays.

## The Dictionary

The base is $e_t,\vec e_x,\vec e_y,\vec e_z$ with

$$
\vec e_x^{\,2}=\vec e_y^{\,2}=\vec e_z^{\,2}=-e_t,\qquad
\vec e_x\vec e_y=\vec e_z,\qquad \vec e_y\vec e_z=\vec e_x,\qquad \vec e_z\vec e_x=\vec e_y .
$$

A general element is

$$
\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad Q_{\imath}=q_{\imath}+iq'_{\imath}\in\mathbb{C}.
$$

### The Matrix Image

The $2\times2$ image is the map $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$ fixed by

$$
\mathsf{M}_2(e_t)=I_2,\qquad
\mathsf{M}_2(\vec e_x)=-i\sigma_1,\qquad
\mathsf{M}_2(\vec e_y)=-i\sigma_2,\qquad
\mathsf{M}_2(\vec e_z)=-i\sigma_3 ,
$$

with $\sigma_1,\sigma_2,\sigma_3$ the Pauli matrices of *Matrix Representations Conventions*, §*The Two Tensor Factors*. $\mathbb{C}$-linearity then gives the image of every element:

$$
\mathsf{M}_2(\tilde Q)=Q_tI_2-i\bigl(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3\bigr)
=\begin{pmatrix}Q_t-iQ_z & -iQ_x-Q_y\\ -iQ_x+Q_y & Q_t+iQ_z\end{pmatrix}.
$$

| unit | image | square of the image |
|---|---|---|
| $e_t$ | $I_2$ | $I_2$ |
| $\vec e_x$ | $-i\sigma_1$ | $-I_2$ |
| $\vec e_y$ | $-i\sigma_2$ | $-I_2$ |
| $\vec e_z$ | $-i\sigma_3$ | $-I_2$ |
| $i\vec e_x$ | $\sigma_1$ | $I_2$ |
| $i\vec e_y$ | $\sigma_2$ | $I_2$ |
| $i\vec e_z$ | $\sigma_3$ | $I_2$ |

**The assignment is forced, and the forcing is the reason the question has an answer.** The square $\vec e_k^{\,2}=-e_t$ requires an $i$ in each image, so no image of a vector unit is a real matrix. The product $\vec e_x\vec e_y=\vec e_z$ then fixes the relative sign, since $(-i\sigma_1)(-i\sigma_2)=+i\sigma_3$ and not $-i\sigma_3$. A global sign is not free either, because negating all three images is not multiplicative: $(-A)(-B)=AB\ne-AB$. What remains free is a unitary conjugation and the ordering of the three axes, and each of the two is a choice of frame that leaves every statement proved below unchanged.

**The fifth and sixth rows are the answer in advance.** They record that the imaginary vector units, not the real ones, are the Hermitian matrices. The whole of the anti-Hermitian question is the choice between the two blocks of rows.

### The Star Is the Dagger

The biquaternion algebra carries three involutions, and the corpus writes the Hermitian one with a star, ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ (*Algebra and Element Conventions*, §*The Conjugations*):

$$
\tilde Q^{*}=\overline{\tilde Q^{\natural}}=\bar Q_te_t-\bar Q_x\vec e_x-\bar Q_y\vec e_y-\bar Q_z\vec e_z .
$$

**Two confusions are possible here, and both are common.** Reading the star as the quaternion conjugation alone gives $\tilde Q^{\natural}=-\tilde Q$, which cuts out the vector subspace $\mathbb{B}_V$ and not $\mathfrak{su}(2)$. Reading it as the bar alone gives $\bar{\tilde Q}=\tilde Q$, which cuts out the real half $\mathbb{B}_H$ and again not $\mathfrak{su}(2)$. Only the composite cuts the anti-Hermitian subspace, and the corpus keeps the three marks separate for this reason: ${}^{\natural}$ for the quaternion conjugation, $\bar{\cdot}$ for the coefficient, ${}^{*}$ for the composite.

**Proposition.** For every $\tilde Q\in\mathbb{B}$,

$$
\mathsf{M}_2\bigl(\tilde Q^{*}\bigr)=\mathsf{M}_2(\tilde Q)^{\dagger}.
$$

**Proof.** The star conjugates the scalar coefficient and negates the three vector coefficients. On the image, the scalar coefficient multiplies $I_2$, which is Hermitian, and the vector coefficients multiply $-i\sigma_k$, whose conjugate transpose is $+i\sigma_k$. So conjugating every coefficient and swapping the sign of the three vector terms is exactly taking the conjugate transpose entry by entry:

$$
\mathsf{M}_2(\tilde Q)^{\dagger}
=\bar Q_tI_2+i\bigl(\bar Q_x\sigma_1+\bar Q_y\sigma_2+\bar Q_z\sigma_3\bigr)
=\mathsf{M}_2\bigl(\bar Q_te_t-\bar Q_x\vec e_x-\bar Q_y\vec e_y-\bar Q_z\vec e_z\bigr).
$$

The star is therefore the biquaternion name of the dagger, and the two conditions of the matrix definition translate without a factor and without a sign. Every later statement rests on this one.

## The Trace Is the Centre

The trace of the image is read off the diagonal of $\mathsf{M}_2(\tilde Q)$:

$$
\operatorname{tr}\mathsf{M}_2(\tilde Q)=(Q_t-iQ_z)+(Q_t+iQ_z)=2Q_t .
$$

So the traceless condition is a condition on one coefficient, and only one:

$$
\operatorname{tr}\mathsf{M}_2(\tilde Q)=0 \iff Q_t=0 \iff \tilde Q\in\mathbb{B}_V .
$$

**The trace direction is the centre.** The algebra splits as $\mathbb{B}=\mathbb{B}_C\oplus\mathbb{B}_V$ into the centre, the complex multiples of $e_t$, and the vector subspace (*Algebra and Element Conventions*, §*The Centre and the Vector Subspace*). The first is exactly the trace direction: the trace kills $\mathbb{B}_V$ and is twice the scalar coefficient on $\mathbb{B}_C$. So the matrix condition "traceless" is the biquaternion condition "no scalar part", and it names a subspace that the corpus already had.

**The two conditions are independent.** The star maps each of $\mathbb{B}_C$ and $\mathbb{B}_V$ onto itself, since $\bar Q_te_t$ is again a complex multiple of $e_t$ and a vector part goes to a vector part. So neither condition forces the other, and the intersection is obtained by imposing both.

## $\mathfrak{su}(2)$ as a Subspace of the Algebra

The matrix definition is

$$
\mathfrak{su}(2)=\{A\in M_2(\mathbb{C}):A^{\dagger}=-A,\ \operatorname{tr}A=0\}.
$$

Apply the two translations. The trace condition gives $Q_t=0$. The anti-Hermitian condition $A^{\dagger}=-A$ gives $\tilde Q^{*}=-\tilde Q$, and on a pure element this reads

$$
-\bar Q_x\vec e_x-\bar Q_y\vec e_y-\bar Q_z\vec e_z=-Q_x\vec e_x-Q_y\vec e_y-Q_z\vec e_z,
$$

so $\bar Q_k=Q_k$ for $k=x,y,z$, that is, each vector coefficient is real.

### The Three Descriptions of One Set

Three descriptions are current for this space, and they name the same set.

| description | condition | warrant |
|---|---|---|
| anti-Hermitian and traceless | $\tilde Q^{*}=-\tilde Q$, $Q_t=0$ | the matrix definition, translated |
| the anti-Hermitian subspace taken with the vector subspace | $\tilde Q\in\mathbb{B}_{\Phi}\cap\mathbb{B}_V$ | $\mathbb{B}_{\Phi}$ is the anti-fixed space of the star |
| the real pure quaternions | $\tilde Q=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$, $q_k\in\mathbb{R}$ | the two conditions read on the coefficients |

The identity of the first two rows is the definition of $\mathbb{B}_{\Phi}$. The identity of the second and third is the computation above: an element of $\mathbb{B}_{\Phi}\cap\mathbb{B}_V$ has no scalar part, and its three vector coefficients are fixed by the bar, hence real. So

$$
\mathfrak{su}(2)=\mathbb{B}_{\Phi}\cap\mathbb{B}_V=\mathbb{B}_H\cap\mathbb{B}_V=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}.
$$

The middle expression, $\mathbb{B}_H\cap\mathbb{B}_V$, is the same set: $\mathbb{B}_H$ is the real half, the elements with real coefficients throughout, and a pure element of the real half is a real pure quaternion.

**The dimension is three, counted over the reals.** The space is spanned by three elements, so its real dimension is at most three, and the three are independent because they are three of the four base units. The matrix count gives the same number from the other side: an anti-Hermitian $2\times2$ matrix has two real parameters on the diagonal and one complex parameter off it, so four real parameters, and the trace removes one.

**The space is not a complex subspace.** The coefficient field of $\mathbb{B}$ is $\mathbb{C}$, and $\mathfrak{su}(2)$ contains no element of the form $i\tilde Q$ with $\tilde Q\in\mathfrak{su}(2)$ and $\tilde Q\ne0$. The reason is structural and is stated once, below, in §*Why the Anti-Hermitian Choice Is Forced*: multiplication by $i$ exchanges the two sectors. A reader who counts the dimension over $\mathbb{C}$ gets $1.5$ and a contradiction, which is the correct sign that the count must be real.

### The Bracket

On the base units,

$$
[\vec e_x,\vec e_y]=\vec e_x\vec e_y-\vec e_y\vec e_x=\vec e_z-(-\vec e_z)=2\vec e_z,
$$

and cyclically, so $[\vec e_a,\vec e_b]=2\varepsilon_{abc}\vec e_c$. The three real pure quaternions are closed under the commutator, and the constants are those of the vector product, up to the factor two. So the space is a Lie algebra isomorphic to $\mathfrak{so}(3)$, which is the classical fact that Hamilton's three imaginary units, under the commutator, give the rotations.

**The correspondence with the corpus basis.** The corpus writes $T_a=i\sigma_a$ and $[T_a,T_b]=-2\varepsilon_{abc}T_c$. The dictionary gives $T_a=i\sigma_a=-\vec e_a$. Substituting into the bracket,

$$
[T_a,T_b]=[-\vec e_a,-\vec e_b]=[\vec e_a,\vec e_b]=2\varepsilon_{abc}\vec e_c=-2\varepsilon_{abc}T_c ,
$$

which is the corpus relation. The apparent sign difference between $+2\varepsilon$ and $-2\varepsilon$ is entirely the minus sign inside the dictionary, and it is the first place where a hasty translation invents a sign.

| matrix element | biquaternion element | note |
|---|---|---|
| $T_a=i\sigma_a$ | $-\vec e_a$ | the corpus basis, eigenvalues $\pm i$ |
| $J_a=\tfrac{i}{2}\sigma_a$ | $-\tfrac12\vec e_a$ | the physics normalisation |
| $[T_a,T_b]=-2\varepsilon_{abc}T_c$ | $[\vec e_a,\vec e_b]=2\varepsilon_{abc}\vec e_c$ | the same relation |
| $[J_a,J_b]=-\varepsilon_{abc}J_c$ | $[\vec e_a,\vec e_b]=2\varepsilon_{abc}\vec e_c$ | the same relation, halved |

## The Element $X$ and the Factor $i$

The element of the question is $X=\tfrac{i}{2}(x\sigma_1+y\sigma_2+z\sigma_3)$ with $x,y,z$ real. Since $\sigma_k=i\vec e_k$,

$$
X=\frac{i}{2}\bigl(x\sigma_1+y\sigma_2+z\sigma_3\bigr)
=\frac{i}{2}\cdot i\bigl(x\vec e_x+y\vec e_y+z\vec e_z\bigr)
=-\frac12\bigl(x\vec e_x+y\vec e_y+z\vec e_z\bigr).
$$

So the preimage of $X$ is

$$
\tilde Q=-\frac12\vec q,\qquad \vec q=x\vec e_x+y\vec e_y+z\vec e_z ,
$$

a real pure quaternion, with a real scalar multiple $\tfrac12$ and a global sign that belongs to the dictionary and not to the algebra.

**No rescaling is needed, and this is the second place where a hasty translation invents a factor.** A draft of this translation wrote the preimage as $\tfrac{i}{2}(x\vec e_x+y\vec e_y+z\vec e_z)$ times an unspecified inverse. There is no such factor. The $i$ of the matrix formula is the same $i$ that multiplies $\sigma_k$ in the dictionary, and the two $i$'s multiply to $-1$, which is the global sign. One line of algebra replaces the paragraph of explanation.

### The Answer

**$X$ is anti-Hermitian.** Apply the star to a real pure quaternion:

$$
\tilde Q^{*}=-\bar q_x\vec e_x-\bar q_y\vec e_y-\bar q_z\vec e_z
=-\bigl(q_x\vec e_x+q_y\vec e_y+q_z\vec e_z\bigr)=-\tilde Q ,
$$

the coefficients being real. Since the star is the dagger, $\mathsf{M}_2(\tilde Q)^{\dagger}=-\mathsf{M}_2(\tilde Q)$, and $X=\mathsf{M}_2(\tilde Q)$. In one line,

$$
\boxed{\ \tilde Q\in\mathbb{B}_{\Phi}\cap\mathbb{B}_V\ \Longrightarrow\ \mathsf{M}_2(\tilde Q)^{\dagger}=-\mathsf{M}_2(\tilde Q)\ }
$$

**The Hermitian partner.** The three Hermitian matrices $x\sigma_1+y\sigma_2+z\sigma_3$ are the image of $i\vec q$, not of $\vec q$, and $i\vec q$ is a pure *imaginary* quaternion:

$$
(i\tilde Q)^{*}=-i\,\tilde Q^{*}=-i\,(-\tilde Q)=+i\tilde Q .
$$

So the pair is clean and it is a pair of sectors:

| matrix | biquaternion element | sector | sign under the star |
|---|---|---|---|
| $x\sigma_1+y\sigma_2+z\sigma_3$ | $i\vec q$, imaginary pure | $\mathbb{B}_{\Psi}\cap\mathbb{B}_V$ | $+$ |
| $\tfrac{i}{2}(x\sigma_1+y\sigma_2+z\sigma_3)$ | $-\tfrac12\vec q$, real pure | $\mathbb{B}_{\Phi}\cap\mathbb{B}_V$ | $-$ |

The factor $i$ in front of the Hermitian Pauli matrices is exactly what converts a Hermitian generator into an anti-Hermitian one, and in biquaternion language it is the statement that $i$ exchanges the two sectors. That exchange is not a convention: it is the identity $(i\tilde Q)^{*}=-i\tilde Q^{*}$, which holds because the star is conjugate-linear.

## Why the Anti-Hermitian Choice Is Forced

The strongest objection to the boxed answer is that it merely reports a convention: one could have chosen Hermitian generators and put the $i$ in the exponential, and textbooks do. The answer is that only one of the two choices closes under the bracket, and closure is a property of the algebra and not of a convention.

### The Star Is an Anti-Automorphism

**Lemma.** For all $\tilde Q_1,\tilde Q_2\in\mathbb{B}$,

$$
(\tilde Q_1\tilde Q_2)^{*}=\tilde Q_2^{*}\tilde Q_1^{*},\qquad
(\tilde Q_1+\tilde Q_2)^{*}=\tilde Q_1^{*}+\tilde Q_2^{*},\qquad
(\lambda\tilde Q)^{*}=\bar\lambda\,\tilde Q^{*}.
$$

**Proof.** The star is the composite of the bar and the quaternion conjugation. The bar is a field automorphism of $\mathbb{C}$ extended coefficient by coefficient, hence an automorphism of $\mathbb{B}$; the quaternion conjugation of a pair $(a,\vec u)$ fixes the scalar part $ab-\vec u\cdot\vec v$ of a product and negates its vector part $a\vec v+b\vec u+\vec u\times\vec v$, so it is an anti-automorphism. A composite of an automorphism with an anti-automorphism is an anti-automorphism.

The conjugate-linearity in the third line is the entry that decides the question, and it is proved on the coefficients: the bar sends $\lambda$ to $\bar\lambda$ and the quaternion conjugation leaves the scalar coefficients alone.

**Corollary.** For all $\tilde Q_1,\tilde Q_2$,

$$
[\tilde Q_1,\tilde Q_2]^{*}=-[\tilde Q_1^{*},\tilde Q_2^{*}].
$$

**Proof.** Expand $(\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1)^{*}=\tilde Q_2^{*}\tilde Q_1^{*}-\tilde Q_1^{*}\tilde Q_2^{*}=-[\tilde Q_1^{*},\tilde Q_2^{*}]$.

**Consequence.** The anti-Hermitian subspace $\mathbb{B}_{\Phi}$ is closed under the bracket and the Hermitian subspace $\mathbb{B}_{\Psi}$ is not. If both arguments are anti-Hermitian, $\tilde Q_k^{*}=-\tilde Q_k$, and the corollary gives $[\tilde Q_1,\tilde Q_2]^{*}=-[\tilde Q_1,\tilde Q_2]$, which is the anti-Hermitian condition. If both are Hermitian, $[\tilde Q_1,\tilde Q_2]^{*}=-[\tilde Q_1,\tilde Q_2]$ as well, so the commutator of two Hermitian elements is never Hermitian unless it vanishes.

**The bracket of two Hermitian generators therefore leaves the Hermitian space.** That is the whole content of the choice. A Lie algebra of matrices with $[A,B]=AB-BA$ cannot live in $\mathbb{B}_{\Psi}$; it lives in $\mathbb{B}_{\Phi}$, and the Hermitian description survives only with an $i$ carried in the coefficients.

### The Exponential Agrees

The same conclusion is reached from the group, and the two arguments are independent. For a real parameter $t$ and an element $A$ of the algebra, the curve $\exp(tA)$ is to be unitary: $\exp(tA)^{\dagger}\exp(tA)=I_2$. Expand to first order in $t$,

$$
(I_2+tA^{\dagger})(I_2+tA)=I_2+t(A^{\dagger}+A)+O(t^2),
$$

so unitarity at first order is $A^{\dagger}=-A$. Once that holds the product is exact rather than approximate: $\exp(tA)^{\dagger}\exp(tA)=\exp(tA^{\dagger})\exp(tA)=\exp(-tA)\exp(tA)=I_2$, the two exponentials being powers of one element. In biquaternion language, the anti-Hermitian condition is what makes the exponential land in the unitary group; the Hermitian condition makes it land in the Hermitian matrices, which is not a group.

### The Hermitian Triple, and its Complexification

The corpus's own spin generator is the Hermitian triple

$$
\tilde S_k=\tfrac12 i\vec e_k,\qquad \mathsf{M}_2(\tilde S_k)=\tfrac12\sigma_k .
$$

It is a legitimate object, and it is not a basis of $\mathfrak{su}(2)$ over the reals. The bracket is

$$
[\tilde S_a,\tilde S_b]=i\varepsilon_{abc}\tilde S_c ,
$$

with the $i$ on the right-hand side, so the real span of the three is not closed: a real linear combination of $\tilde S_c$ cannot equal $i$ times one. The complex span is closed, and it is the complexification:

$$
\operatorname{span}_{\mathbb{C}}\{\tilde S_1,\tilde S_2,\tilde S_3\}
=\mathfrak{sl}(2,\mathbb{C})=\mathfrak{su}(2)\otimes_{\mathbb{R}}\mathbb{C}.
$$

The real form is recovered by multiplying by $-i$, which gives $-\tfrac12\vec e_k$, back in $\mathbb{B}_{\Phi}$.

| triple | element | sector | bracket | real span closed |
|---|---|---|---|---|
| physics, Hermitian | $\tilde S_k=\tfrac12 i\vec e_k$ | $\mathbb{B}_{\Psi}$ | $[\tilde S_a,\tilde S_b]=i\varepsilon_{abc}\tilde S_c$ | no |
| anti-Hermitian | $-\tfrac12\vec e_k$ | $\mathbb{B}_{\Phi}$ | $[-\tfrac12\vec e_a,-\tfrac12\vec e_b]=\tfrac12\varepsilon_{abc}\vec e_c$ | yes |

The Casimir of the Hermitian triple is a real number, $\sum_{k\in\{x,y,z\}}\tilde S_k^{\,2}=\tfrac34$, which is $s(s+1)$ at $s=\tfrac12$ and agrees with *Conceptual Conventions*. The anti-Hermitian generator $-\tfrac12\vec e_k$ is $i$ times the Hermitian one, so its square is minus the square of that one and its Casimir is $-\tfrac34$. The sign of the Casimir is the sign of the sector, not a sign of the algebra.

## $\mathfrak{u}(2)$ and the Central Direction

Before the trace is removed, the algebra has four real dimensions, and the biquaternion name of the whole space is short.

**$\mathbb{B}_{\Phi}$ is $\mathfrak{u}(2)$.** Its elements are $iq'_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$ with all four coefficients real, so its real dimension is four, and its matrix image is the full space of anti-Hermitian $2\times2$ matrices. Then

$$
\mathbb{B}_{\Phi}=\bigl(\mathbb{B}_{\Phi}\cap\mathbb{B}_C\bigr)\oplus\bigl(\mathbb{B}_{\Phi}\cap\mathbb{B}_V\bigr)
=\mathbb{R}(ie_t)\oplus\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\},
$$

a split of $1+3$. The first summand is the central $\mathfrak{u}(1)$, the imaginary scalar direction; the second is $\mathfrak{su}(2)$. So

$$
\mathfrak{u}(2)=\mathfrak{su}(2)\oplus\mathfrak{u}(1),\qquad
\mathfrak{u}(1)=\mathbb{R}(ie_t),
$$

and the traceless condition is the removal of the $ie_t$ line.

**The central direction is the material time direction.** On $\mathbb{B}_{\Phi}$ the corpus writes the material coordinate $Q_t=iq'_t$ with $q'_t=x_0$ real (*Frame and Metric Conventions*, §*The $\mathbb{B}_{\Phi}$ Frame*). Each generator of $\mathfrak{u}(2)$ therefore carries one of the four real coordinates of that frame: the coefficient of $ie_t$ is $q'_t=x_0$, and the coefficient of $\vec e_k$ is $q_k=x_k$. The trace is twice the scalar coefficient, $\operatorname{tr}\mathsf{M}_2(\tilde Q)=2Q_t=2ix_0$, so the trace reads the time coordinate. Removing it keeps the three space directions and drops the time direction, which is the cleanest way to see why $\mathfrak{su}(2)$ is three-dimensional.

| element of $\mathbb{B}_{\Phi}$ | matrix | coefficient | role |
|---|---|---|---|
| $ie_t$ | $iI_2$ | $q'_t=x_0$ | the central $\mathfrak{u}(1)$, the trace |
| $\vec e_x$ | $-i\sigma_1$ | $q_x=x_1$ | $\mathfrak{su}(2)$ |
| $\vec e_y$ | $-i\sigma_2$ | $q_y=x_2$ | $\mathfrak{su}(2)$ |
| $\vec e_z$ | $-i\sigma_3$ | $q_z=x_3$ | $\mathfrak{su}(2)$ |

## $\mathfrak{su}(n)$ Beyond the Algebra

The biquaternion algebra is the case $n=2$ of a matrix algebra, and $\mathfrak{su}(n)$ for $n\ge3$ is not a subspace of $\mathbb{B}$. The translation is therefore not a translation of the object but of the structure, and it has to be stated with the same care.

### The Real and Imaginary Parts

A matrix $A$ is anti-Hermitian exactly when its real part is real antisymmetric and its imaginary part is $i$ times a real symmetric matrix. Write $A=K+iS$ with $K,S$ real. Then

$$
A^{\dagger}=K^{\mathsf T}-iS^{\mathsf T}=-A=-K-iS
\iff K^{\mathsf T}=-K,\quad S^{\mathsf T}=S,
$$

and the trace condition is $\operatorname{tr}A=i\operatorname{tr}S=0$, so $S$ is traceless. Hence

$$
\mathfrak{su}(n)=\mathfrak{so}(n)\oplus i\,\mathrm{Sym}_0(n,\mathbb{R}),
$$

a direct sum of real vector spaces, with dimension $\tfrac{n(n-1)}{2}+\bigl(\tfrac{n(n+1)}{2}-1\bigr)=n^2-1$.

### The Split Is a Grading, Not a Direct Sum of Algebras

The draft of the question called this a splitting, and the word is true of vector spaces only. The bracket mixes the two summands, and the pattern is the one of a symmetric pair.

| bracket | lands in | computation |
|---|---|---|
| $[\mathfrak{so}(n),\mathfrak{so}(n)]$ | $\mathfrak{so}(n)$ | antisymmetric times antisymmetric: the commutator is antisymmetric |
| $[\mathfrak{so}(n),i\,\mathrm{Sym}_0]$ | $i\,\mathrm{Sym}_0$ | $[K,iS]=i[K,S]$, and the commutator of an antisymmetric and a symmetric matrix is symmetric |
| $[i\,\mathrm{Sym}_0,i\,\mathrm{Sym}_0]$ | $\mathfrak{so}(n)$ | $[iS_1,iS_2]=-[S_1,S_2]$, and the commutator of two symmetric matrices is antisymmetric |

So $\mathfrak{so}(n)$ is a subalgebra and is not an ideal, and $i\mathrm{Sym}_0$ is not a subalgebra. The pair is a $\mathbb{Z}_2$-grading, $\mathfrak{su}(n)=\mathfrak{k}\oplus\mathfrak{p}$ with $[\mathfrak{k},\mathfrak{k}]\subset\mathfrak{k}$, $[\mathfrak{k},\mathfrak{p}]\subset\mathfrak{p}$, $[\mathfrak{p},\mathfrak{p}]\subset\mathfrak{k}$, and the quotient $\mathrm{SU}(n)/\mathrm{SO}(n)$ is the symmetric space the grading comes from. An article that calls the sum a direct sum of Lie algebras asserts that $i\mathrm{Sym}_0$ is an ideal, which is false at every $n\ge2$.

### What the Algebra Says at $n=2$

At $n=2$ the grading is visible in biquaternion language, and it is an axis and a plane. The pure real quaternions split along any chosen unit pure quaternion $\vec u$:

$$
\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}=\mathbb{R}\vec u\oplus\bigl(\vec u^{\perp}\cap\mathbb{B}_V\cap\mathbb{B}_H\bigr),
$$

with $[\vec u,\vec u^{\perp}]\subset\vec u^{\perp}$ and $[\vec u^{\perp},\vec u^{\perp}]\subset\mathbb{R}\vec u$, since the vector product of two vectors orthogonal to $\vec u$ is parallel to $\vec u$. This is the symmetric pair of the sphere $S^2=\mathrm{SU}(2)/\mathrm{SO}(2)$, written without a matrix. With $\vec u=\vec e_y$ the two summands are $\mathbb{R}\vec e_y$ and $\mathrm{span}\{\vec e_x,\vec e_z\}$, which are the preimages of $\mathfrak{so}(2)$ and of $i\mathrm{Sym}_0(2,\mathbb{R})$.

### The Trap at $n=2$: the $i$ of $i\,\mathrm{Sym}_0$

The summand $i\mathrm{Sym}_0(2,\mathbb{R})$ is a set of matrices, and its preimages are *real* pure quaternions, not imaginary ones. The reason is that the dictionary already carries an $i$: for $b,a$ real,

$$
i\begin{pmatrix}0&b\\b&0\end{pmatrix}=i\sigma_1b=\mathsf{M}_2(-b\vec e_x),\qquad
i\begin{pmatrix}a&0\\0&-a\end{pmatrix}=i\sigma_3a=\mathsf{M}_2(-a\vec e_z).
$$

So the two summands of $\mathfrak{su}(2)$ read on the algebra are $\mathbb{R}\vec e_y$ and $\mathrm{span}_{\mathbb{R}}\{\vec e_x,\vec e_z\}$, and the "$i$" of the matrix split is absorbed by the $-i$ of the dictionary. A translation that keeps the $i$, and writes the second summand as $\mathrm{span}\{i\vec e_x,i\vec e_z\}$, puts a Hermitian space inside an anti-Hermitian algebra: it is the third place where a hasty translation invents a factor.

### What the Algebra Cannot Say at $n\ge3$

Nothing, and the reason is structural. The split $A=K+iS$ is a statement about a complex matrix and the real structure of its entries, and $\mathbb{B}$ is the algebra $M_2(\mathbb{C})$ and no other. At $n=3$ the real dimensions coincide, $8$ and $8$, and the coincidence does not help: equality of dimension is not an embedding, and $\mathfrak{su}(3)$ is simple while the real Lie algebra of $\mathbb{B}$ carries the central line $\mathbb{R}(ie_t)$. So the general-$n$ statements stay matrix statements, and $\mathbb{B}$ is used for the case $n=2$, where every one of them can be checked in the algebra.

## The Inclusion $\mathfrak{so}(n)\subset\mathfrak{su}(n)$

The inclusion is $S=0$ in $A=K+iS$: the real antisymmetric matrices are anti-Hermitian and traceless, so $\mathfrak{so}(n)\subset\mathfrak{su}(n)$, and the dimension count matches, $\tfrac{n(n-1)}{2}\le n^2-1$ for every $n\ge1$, with equality only at $n=1$, where both sides vanish.

**The inclusion is real, not complex.** This is the point the inclusion shares with the whole article. If $K$ is real antisymmetric then $iK$ is Hermitian, so $iK\in\mathfrak{su}(n)$ only when $K=0$. In biquaternion language, applied at $n=2$,

$$
\tilde Q\in\mathbb{B}_{\Phi}\ \Rightarrow\ \tilde Q^{*}=-\tilde Q
\quad\Rightarrow\quad (i\tilde Q)^{*}=-i\,\tilde Q^{*}=+i\tilde Q ,
$$

so $i\tilde Q\in\mathbb{B}_{\Psi}$ and $i\tilde Q\notin\mathfrak{su}(2)$ unless $\tilde Q=0$. The complex line through a real antisymmetric matrix leaves the algebra at the first step.

### At $n=2$ the Inclusion Is One Axis

The images of the real antisymmetric matrices are computed from the dictionary. With $t$ real,

$$
-t\vec e_y\ \mapsto\ -t(-i\sigma_2)=t\,i\sigma_2=\begin{pmatrix}0&t\\-t&0\end{pmatrix},
$$

so

$$
\mathfrak{so}(2)=\mathbb{R}\vec e_y=\mathfrak{su}(2)\cap M_2(\mathbb{R}).
$$

The identification is exact: an element of $\mathfrak{su}(2)$ whose matrix is real must have $Q_x=Q_z=0$, since $-iQ_x$ and $-iQ_z$ are real only for $Q_x=Q_z=0$, and then $Q_y$ is real. So $\mathfrak{so}(2)$ is the unique real line inside $\mathfrak{su}(2)$, and it is $\mathbb{R}\vec e_y$.

### The Axis and the Torus

Two lines are often named here, and they are different lines.

| line | image | shape of the image | entries | in $\mathfrak{so}(2)$ |
|---|---|---|---|---|
| $\mathbb{R}\vec e_y$ | $-i\sigma_2$ | off the diagonal | real, $t$ and $-t$ | yes |
| $\mathbb{R}\vec e_z$ | $-i\sigma_3$ | diagonal | purely imaginary, $-it$ and $it$ | no |

$\mathbb{R}\vec e_z$ is a Cartan subalgebra of $\mathfrak{su}(2)$: one-dimensional, diagonal, abelian, and maximal for that reason. $\mathbb{R}\vec e_y$ is also one-dimensional and abelian, and is therefore also a Cartan subalgebra. The two are conjugate by an inner automorphism — a rotation carrying $\vec e_y$ to $\vec e_z$ — so they are the same line up to the choice of axis, and the choice of axis is a choice of frame and not a statement of the algebra.

**Only one of the two is real.** $\mathbb{R}\vec e_y$ consists of real matrices and $\mathbb{R}\vec e_z$ consists of imaginary diagonal ones. So the phrase "$\mathfrak{so}(2)$ is the diagonal direction" is false, and the phrase "the diagonal torus is $\mathbb{R}\vec e_y$" is false as well. The diagonal torus is $\mathbb{R}\vec e_z$; $\mathfrak{so}(2)$ is the real line $\mathbb{R}\vec e_y$; and the two are exchanged by a rotation.

## The Objection from the Dictionary

**The objection.** The whole translation rests on one assignment of the three vector units to three matrices. Change the assignment — permute the matrices, or conjugate the whole dictionary by a unitary — and the statements about axes change, so the translation is a convention and not a theorem.

**The answer, in three parts.** First, the assignment is not free. It is forced by $\vec e_k^{\,2}=-e_t$ and $\vec e_x\vec e_y=\vec e_z$, as §*The Matrix Image* records, so the only freedom left is the ordering of the three images, and the ordering is a labelling: the algebra names the three axes and does not rank them.

Second, the statement that survives is the one about the whole space and not about its axes. The proposition "$X$ is anti-Hermitian because it is the image of a real pure quaternion" is invariant under conjugation by a unitary, since $(UAU^{\dagger})^{\dagger}=-UAU^{\dagger}$ whenever $A^{\dagger}=-A$. What such a conjugation moves is the axis inside $\mathfrak{su}(2)$ — which of $\vec e_x,\vec e_y,\vec e_z$ is the real one, which is the diagonal one — and that is a statement about a frame, not about the algebra.

Third, the sector statement is invariant in the strongest sense. The identities $\mathsf{M}_2(\tilde Q^{*})=\mathsf{M}_2(\tilde Q)^{\dagger}$ and $(i\tilde Q)^{*}=-i\tilde Q^{*}$ are proved from the definition of the star and from the conjugate-linearity of the bar. They hold for every assignment of the vector units to anti-Hermitian matrices, because every such assignment sends the bar to the entry conjugation and the quaternion conjugation to the anti-Hermitian sign. So the answer to the question depends on the ingredients that are fixed by the algebra, and on none of the ingredients that are chosen.

## The Comparison Table

The table states every step of the translation in one place. The left column is the matrix statement; the right column is the biquaternion statement, in the notation of *Algebra and Element Conventions*.

| matrix statement | biquaternion statement |
|---|---|
| $A\in\mathfrak{su}(2)$ | $\tilde Q\in\mathbb{B}_{\Phi}\cap\mathbb{B}_V$, a real pure quaternion |
| $A^{\dagger}=-A$ | $\tilde Q^{*}=-\tilde Q$ |
| $\operatorname{tr}A=0$ | $Q_t=0$, no $e_t$ component |
| $A^{\dagger}=A$ | $\tilde Q^{*}=\tilde Q$, the Hermitian subspace $\mathbb{B}_{\Psi}$ |
| basis $\{i\sigma_1,i\sigma_2,i\sigma_3\}$ | basis $\{\vec e_x,\vec e_y,\vec e_z\}$, up to the sign of the dictionary |
| $[T_a,T_b]=-2\varepsilon_{abc}T_c$ | $[\vec e_a,\vec e_b]=2\varepsilon_{abc}\vec e_c$ |
| $X=\tfrac{i}{2}(x\sigma_1+y\sigma_2+z\sigma_3)$ | $-\tfrac12(x\vec e_x+y\vec e_y+z\vec e_z)$, a real pure quaternion |
| $X$ anti-Hermitian | a real pure quaternion is anti-Hermitian under the star |
| $x\sigma_1+y\sigma_2+z\sigma_3$ Hermitian | $i(x\vec e_x+y\vec e_y+z\vec e_z)$, an imaginary pure quaternion |
| $\mathfrak{u}(2)$ | $\mathbb{B}_{\Phi}$, the anti-Hermitian subspace |
| $\mathfrak{u}(1)$ central | $\mathbb{R}(ie_t)$, the imaginary scalar line |
| $\mathfrak{so}(2)\subset\mathfrak{su}(2)$ | $\mathbb{R}\vec e_y\subset\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$ |
| the diagonal torus of $\mathfrak{su}(2)$ | $\mathbb{R}\vec e_z$, a Cartan line, not $\mathfrak{so}(2)$ |
| $iA\notin\mathfrak{su}(n)$ for real antisymmetric $A$ | $(i\tilde Q)^{*}=+i\tilde Q$, so $i\tilde Q\in\mathbb{B}_{\Psi}$ |
| $\mathfrak{su}(n)=\mathfrak{so}(n)\oplus i\,\mathrm{Sym}_0(n,\mathbb{R})$ | $\mathfrak{su}(2)=\mathbb{R}\vec e_y\oplus\operatorname{span}\{\vec e_x,\vec e_z\}$, an axis and a plane |
| the split is a vector split only | a $\mathbb{Z}_2$-grading, the symmetric pair of $\mathrm{SU}(n)/\mathrm{SO}(n)$ |

## Summary

In biquaternion language, $\mathfrak{su}(2)$ is the space of real pure quaternions, $\mathbb{B}_{\Phi}\cap\mathbb{B}_V$, and the translation is exact at every step. The trace is the centre: $\operatorname{tr}\mathsf{M}_2(\tilde Q)=2Q_t$ kills the scalar part. The dagger is the star: $\mathsf{M}_2(\tilde Q^{*})=\mathsf{M}_2(\tilde Q)^{\dagger}$. The anti-Hermitian condition is $\tilde Q^{*}=-\tilde Q$, which on a pure element forces the three vector coefficients to be real.

The element $X=\tfrac{i}{2}(x\sigma_1+y\sigma_2+z\sigma_3)$ is anti-Hermitian because it is $-\tfrac12$ times a real pure quaternion, and a real pure quaternion is anti-Hermitian under the star. The factor $i$ in front of the Hermitian Pauli matrices is the same $i$ that the dictionary carries; the two multiply to $-1$, and the $-1$ is the global sign of the dictionary. There is no further rescaling.

The Hermitian triple is the other sector: $i\vec q$, and its spin form $\tilde S_k=\tfrac12 i\vec e_k$. It satisfies $[\tilde S_a,\tilde S_b]=i\varepsilon_{abc}\tilde S_c$, so its real span is not a Lie algebra; the real form is obtained by multiplying by $-i$, which returns to $\mathbb{B}_{\Phi}$.

The anti-Hermitian choice is forced twice, by the bracket and by the exponential. The star is an anti-automorphism, so $[\tilde Q_1,\tilde Q_2]^{*}=-[\tilde Q_1^{*},\tilde Q_2^{*}]$, and $\mathbb{B}_{\Phi}$ is closed under the bracket while $\mathbb{B}_{\Psi}$ is not. And $\exp(tA)$ is unitary to first order exactly when $A^{\dagger}=-A$.

For $n\ge3$ the algebra speaks only through its structure. The statement $\mathfrak{su}(n)=\mathfrak{so}(n)\oplus i\mathrm{Sym}_0(n,\mathbb{R})$ is a direct sum of real vector spaces and a $\mathbb{Z}_2$-grading, not a direct sum of Lie algebras. At $n=2$ the grading is an axis and a plane, and the "$i$" of $i\mathrm{Sym}_0$ is absorbed by the dictionary: the summand is $\operatorname{span}\{\vec e_x,\vec e_z\}$, not $\operatorname{span}\{i\vec e_x,i\vec e_z\}$.

The inclusion $\mathfrak{so}(n)\subset\mathfrak{su}(n)$ is an inclusion of real spaces. At $n=2$ it is $\mathbb{R}\vec e_y=\mathfrak{su}(2)\cap M_2(\mathbb{R})$, and the diagonal torus $\mathbb{R}\vec e_z$ is a different line, conjugate to it by an inner automorphism.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$ |
| $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ | the generic element, $Q_{\imath}=q_{\imath}+iq'_{\imath}$ |
| $\vec Q$ | a pure element, the vector part of an element read on its own |
| $\bar{\cdot}$, ${}^{\natural}$, ${}^{*}$, ${}^{\flat}$ | the coefficient bar, the quaternion conjugation, the star ${}^{*}=\bar{\cdot}\circ{}^{\natural}$, and the anti-Hermitian sign ${}^{\flat}=-{}^{*}$ |
| $\mathbb{B}_C$, $\mathbb{B}_V$ | the centre and the vector subspace, $\mathbb{B}_C\oplus\mathbb{B}_V=\mathbb{B}$ |
| $\mathbb{B}_H$, $\mathbb{B}_{iH}$ | the quaternion and antiquaternion subspaces, the real and imaginary halves |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the Hermitian and anti-Hermitian subspaces, the fixed and anti-fixed spaces of the star |
| $\mathsf{M}_2(\tilde Q)$ | the $2\times2$ image, $Q_tI_2-i(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3)$ |
| $\sigma_1,\sigma_2,\sigma_3$ | the Pauli matrices, used as a dictionary only |
| $A^{\dagger}$ | the conjugate transpose $\overline{A}^{\mathsf T}$ |
| $\operatorname{tr}$, $I_2$ | the trace and the $2\times2$ identity |
| $T_a=i\sigma_a$ | the corpus basis of $\mathfrak{su}(2)$, equal to $-\vec e_a$ |
| $J_a=\tfrac{i}{2}\sigma_a$ | the physics basis, equal to $-\tfrac12\vec e_a$ |
| $\tilde S_k=\tfrac12 i\vec e_k$ | the spin generator, Hermitian, with image $\tfrac12\sigma_k$ |
| $\mathfrak{su}(n)$, $\mathfrak{u}(n)$ | the anti-Hermitian traceless, and the anti-Hermitian, $n\times n$ matrices |
| $\mathrm{Sym}_0(n,\mathbb{R})$ | the real symmetric traceless $n\times n$ matrices |
| $\varepsilon_{abc}$ | the Levi-Civita symbol, $\varepsilon_{123}=+1$ |
| $\vec u$ | a unit pure quaternion, the axis of a rotation |

## Further Reading

- *Algebra and Element Conventions*, for the base, the six subspaces and the four conjugations.
- *Matrix Representations Conventions*, for the $2\times2$ image, its forcing, and the rule on the Pauli matrices.
- *The Lie Correspondence for the Special Unitary Groups: $\mathfrak{su}(n)\leftrightarrow\mathrm{SU}(n)$*, for the five statements, the basis $T_a=i\sigma_a$ and the Killing form.
- *The Special Unitary Groups: $\mathrm{SU}(1)$, $\mathrm{SU}(2)$, $\mathrm{SU}(3)$, $\mathrm{SU}(4)$, $\mathrm{SU}(5)$, $\mathrm{SU}(6)$, $\mathrm{SU}(7)$, $\mathrm{SU}(8)$, $\mathrm{SU}(n)$*, for the normal forms, the ladder and the centre.
- *The Lie Correspondence for the Rotations*, for the same correspondence over $\mathbb{R}$, where the algebra is $\mathfrak{so}(n)$.
- *Frame and Metric Conventions*, for the $\mathbb{B}_{\Phi}$ frame, the coordinate $Q_t=iq'_t$ and the material real coordinate.
- *Conceptual Conventions*, for the spin $\tilde S_k=\tfrac12 i\vec e_k$, the Casimir $s(s+1)$ and the rule on the Pauli matrices.
- *The Hermitian Element: An Inventory of the Real Scalar and the Imaginary Vector*, for the sector split $\tilde Q=\tilde Q_{\Psi}+\tilde Q_{\Phi}$ at work.

## Verification

Scratch scripts under `/tmp/su2chk/`, outside the repository, recompute the claims on samples of twenty to one hundred elements. Each entry is a printed residual; a residual of zero is an exact zero in floating point, which happens because the entries are small integers or because the identity is structural.

| claim | computation | result |
|---|---|---|
| $\mathsf{M}_2$ is multiplicative | $50$ random pairs | $4.0\times10^{-15}$ |
| $\mathsf{M}_2(\tilde Q^{*})=\mathsf{M}_2(\tilde Q)^{\dagger}$ | $100$ random elements | $0$ |
| $\operatorname{tr}\mathsf{M}_2(\tilde Q)=2Q_t$ | $100$ random elements | $4.6\times10^{-16}$ |
| a real pure quaternion is anti-Hermitian | $30$ random samples | $0$ |
| a real pure quaternion is scalar-free | the same $30$ | $0$ |
| $[\vec e_a,\vec e_b]=2\varepsilon_{abc}\vec e_c$ | all nine brackets | $0$ |
| $\mathfrak{su}(2)$ is closed under the bracket | $25$ pairs | $0$ |
| the Hermitian pure space is not closed | $25$ pairs | the bracket is anti-Hermitian to $0$ and Hermitian to no closer than $1.05$ |
| $\mathbb{B}_{\Phi}$ is closed under the bracket | $25$ pairs | $0$ |
| $(i\tilde Q)^{*}=-i\tilde Q^{*}$ | $100$ elements from both sectors | $0$ |
| $i\mathfrak{su}(2)$ is Hermitian | $25$ elements | $0$ |
| $\mathsf{M}_2\bigl(-\tfrac12\vec q\bigr)=X$ | $50$ random $(x,y,z)$ | $0$ |
| the sign is minus, not plus | the same $50$ with $+\tfrac12\vec q$ | fails by $2.78$ |
| $[J_a,J_b]=-\varepsilon_{abc}J_c$ | all nine brackets | $0$ |
| $\mathsf{M}_2\bigl(-\tfrac12\vec e_a\bigr)=J_a$ | the three units | $0$ |
| $\mathsf{M}_2(-t\vec e_y)$ is the real antisymmetric matrix of the plane | $20$ random $t$ | $0$ |
| only $\mathbb{R}\vec e_y$ is real inside $\mathfrak{su}(2)$ | $100$ random elements; then $-t\vec e_y$ and $-t\vec e_z$ | $0$ of $100$ have a real matrix; $\vec e_y$ real to $0$, $\vec e_z$ imaginary |
| $\mathsf{M}_2(\tilde S_k)=\tfrac12\sigma_k$ | the three generators | $0$ |
| $[\tilde S_a,\tilde S_b]=i\varepsilon_{abc}\tilde S_c$ | all nine brackets | $0$ |
| the Casimir $\sum_{k\in\{x,y,z\}}\tilde S_k^{\,2}$ | the sum | $0.750+0.000i$ |
| the real dimensions | $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$, $\mathbb{B}_V$, $\mathbb{B}_C$, the two scalar-free halves, $\mathbb{B}_{\Phi}\cap\mathbb{B}_C$ | $4,4,6,2,3,3,1$ |
| $\mathbb{B}_{\Phi}=(\mathbb{B}_{\Phi}\cap\mathbb{B}_C)\oplus(\mathbb{B}_{\Phi}\cap\mathbb{B}_V)$ | the intersection ranks | $1+3=4$ |
| $\mathfrak{su}(n)=\mathfrak{so}(n)\oplus i\mathrm{Sym}_0$ grades | $n=2,3,4$, one pair each | $[\mathfrak{k},\mathfrak{k}]$, $[\mathfrak{k},\mathfrak{p}]$, $[\mathfrak{p},\mathfrak{p}]$ all in their targets, defect $0$ |
| $\dim_{\mathbb{R}}\mathfrak{su}(n)=n^2-1$ | $n=2,3,4$ | $3,8,15$ |
