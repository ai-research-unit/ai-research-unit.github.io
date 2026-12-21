# __Hermitian Idempotents and the Peirce Decomposition__

## Introduction

An idempotent is an element equal to its own square, and a single idempotent of an associative algebra with a unit splits the algebra into four pieces: two **corners**, where the idempotent or its complement acts on both sides, and two **mixed** spaces, where one acts on the left and the other on the right. This splitting is the **Peirce decomposition**, and it carries a multiplication table that records which pieces may be multiplied together. The present article reads that decomposition through the involution of a sesqualgebra.

The involution does two things to the decomposition. It singles out the idempotents it fixes, the **Hermitian idempotents** $e^{*} = e$, and it exchanges the two mixed spaces of such an idempotent while carrying each corner to itself. And when the sesquilinear product is read as the derived operation $x \star y = xy^{*}$ of the algebra, the Peirce table of the derived product is the **transpose** of the table of the algebra product: the two indices that must agree sit on the right in the sesquilinear table, whereas they sit in the middle in the ordinary one. This reflection is the mark that the conjugate-linear slot leaves on the decomposition.

**Setting.** Throughout, $A$ is an associative $R$-algebra with a unit $1$, $\varsigma$ is an involution of $R$, and $*$ is a $\varsigma$-semilinear involution of $A$; the derived operation $\star$, $x \star y = xy^{*}$, makes $A$ a sesqualgebra in the sense of *Sesqualgebras*, and it is the sesquilinear product of this article. The algebra product is written by juxtaposition and the derived product with $\star$, so that $x \star y = xy^{*}$ holds throughout and $e^{2} = e$ refers to the algebra product. The Peirce decomposition itself, with its table, is *Unital Algebras*, §*Idempotents and the Peirce Decomposition*; the involution and the derived product are those of *Hermitian and Anti-Hermitian Elements* and *Invertibles and the Unitary Elements*; and the $*$-subalgebras are those of *Subalgebras and the Involution*.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article — the axis, the ordered completion, the oriented orthonormal basis and the Peirce basis — is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article defines its object for its own sake and needs no declared direction; the reader who wants the chain reads it there.

## Idempotents and Hermitian Idempotents

### The Definition

**Definition.** An element $e \in A$ is an **idempotent** when $e^{2} = e$, and a **Hermitian idempotent** when $e^{2} = e$ and $e^{*} = e$. Since the sesquilinear product of this article is the derived operation, $e \star e = ee^{*}$, and the theorem below identifies the two notions: the elements with $e \star e = e$, called the **$\star$-idempotents**, are exactly the Hermitian idempotents, so the derived operation of the model has no idempotent of its own beyond them.

**Remark.** The elements $0$ and $1$ are idempotents of the algebra, and both are Hermitian, the unit because $1^{*} = 1$ by *Invertibles and the Unitary Elements*. In a division algebra they are the only idempotents: if $e^{2} = e$ with $e \neq 0$ then $e = 1$ after multiplying by $e^{-1}$. A Hermitian idempotent different from $0$ and $1$ is therefore neither an invertible element nor nilpotent, and it exists only when the algebra is not a division algebra.

### The Involution on the Idempotents

**Proposition.** If $e$ is an idempotent then $e^{*}$ is an idempotent, so the involution permutes the idempotents, and the map $e \mapsto e^{*}$ is an involution of the set of idempotents whose fixed points are the Hermitian idempotents.

**Proof.** Since $*$ is anti-multiplicative and of order two, $(e^{*})(e^{*}) = (ee)^{*} = e^{*}$; hence $e^{*}$ is idempotent, and applying the same computation to $e^{*}$ returns $e$. The fixed points are by definition the elements with $e^{*} = e$, which are the Hermitian idempotents.

### The Idempotents of the Derived Operation

**Theorem.** Let $A$ be an associative $R$-algebra with a $\varsigma$-semilinear involution $*$ and let $\star$ be the derived operation $x \star y = xy^{*}$. An element $e \in A$ satisfies $e \star e = e$ if and only if $e^{2} = e$ and $e^{*} = e$.

**Proof.** One has $e \star e = ee^{*}$. If $ee^{*} = e$, applying the involution gives $(ee^{*})^{*} = e^{*}$, that is $e e^{*} = e^{*}$ because $(e^{*})^{*} = e$, so $e = ee^{*} = e^{*}$ and $e$ is Hermitian; then $e^{2} = ee^{*} = e$. Conversely if $e^{2} = e$ and $e^{*} = e$ then $e \star e = ee^{*} = e^{2} = e$.

**Remark.** The theorem is the reason the article is about Hermitian idempotents: the derived operation of the model has no $\star$-idempotent other than them. An idempotent of the algebra that the involution moves is an idempotent of the algebra product and not of the sesquilinear one. In $M_2(k)$ with the transpose, for instance, the element

$$
e = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}
$$

satisfies $e^{2} = e$ and is not symmetric, and $e \star e = ee^{\mathrm{T}} = 2E_{11} \neq e$. In a general sesqualgebra, where the product and the involution are independent, an element with $e \star e = e$ need not be fixed by $*$; for a derived operation that cannot happen, and the derived operation is the model treated here.

## The Peirce Decomposition

### The Classical Splitting

**Theorem (recalled, *Unital Algebras*).** Let $e$ be an idempotent and put $f = 1 - e$. Then $f$ is an idempotent orthogonal to $e$, the algebra splits as a direct sum of the four **Peirce spaces**

$$
A = eAe \oplus eAf \oplus fAe \oplus fAf ,
$$

and, writing $e_{1} = e$ and $e_{2} = f$, the products of the spaces obey

$$
(e_i A e_j)(e_k A e_l) \subseteq \delta_{jk}\, e_i A e_l .
$$

The **corners** $eAe$ and $fAf$ are subalgebras with units $e$ and $f$, and the **mixed spaces** $eAf$ and $fAe$ are bimodules over the two corners, carrying no unit and with identically vanishing product, so that they are subalgebras only in that degenerate sense.

**Proof.** This is the Peirce decomposition of *Unital Algebras*, §*Idempotents and the Peirce Decomposition*, and it is recalled here in the notation of the present article. The expansion $a = (e + f)a(e + f) = eae + eaf + fae + faf$ gives the sum, the annihilation $e_{j}e_{k} = \delta_{jk}e_{j}$ gives the table, and the two corners are closed because $eAe \cdot eAe \subseteq e^{2}Ae^{2} = eAe$, with $e$ acting as their unit.

### The Role of the Unit

**Remark.** The decomposition uses an invertible element, and it is the unit of the algebra rather than an invertible element of the sesquilinear product. For a general $\varsigma$-sesquilinear product a two-sided unit would force $(\lambda - \varsigma(\lambda))A = 0$ for every $\lambda$: applied to $x = 1$ and $y = \lambda a$ the second scalar rule gives $1 \cdot (\lambda a) = \varsigma(\lambda)\,a$, while the left unit gives $1 \cdot (\lambda a) = \lambda a$, so $\lambda a = \varsigma(\lambda) a$. Over $(\mathbb{C}, \varsigma)$ with $\lambda = i$ this forces $A = 0$, so a genuinely sesquilinear product carries at most a one-sided unit. This is the collapse of *Sesqualgebras*, §*The Collapse at the Identity*, read at the unit: there the same scalar identity is shown to make an associative or a commutative product of full type bilinear, $\varsigma = \mathrm{id}$. The derived operation of the model carries $1$ as a right unit only, $a \star 1 = a 1^{*} = a$, and it is the algebra unit $1$ that the Peirce decomposition reads.

## The Involution on the Peirce Spaces

### The Exchange of the Mixed Spaces

**Theorem (the exchange).** Let $e$ be a Hermitian idempotent and $f = 1 - e$. Then $f$ is a Hermitian idempotent and the involution exchanges the two indices of each Peirce space,

$$
\boxed{\;(e_i A e_j)^{*} = e_j A e_i\;} ,
$$

so the two corners $eAe$ and $fAf$ are carried to themselves and the involution exchanges the two mixed spaces, $(eAf)^{*} = fAe$ and $(fAe)^{*} = eAf$.

**Proof.** For the complement, $f^{*} = (1 - e)^{*} = 1 - e^{*} = 1 - e = f$, so $f$ is Hermitian. For the spaces, $(e_i a e_j)^{*} = e_j^{*} a^{*} e_i^{*} = e_j a^{*} e_i$ by the anti-multiplicativity of $*$ and the Hermitian character of the two idempotents, and $a^{*}$ runs over $A$ with $a$, so $(e_i A e_j)^{*} = e_j A e_i$.

**Corollary (the corners are $*$-subalgebras).** For a Hermitian idempotent the corners $eAe$ and $fAf$ are stable under the involution, so each is a $*$-subalgebra of $A$, and the restriction of $*$ to it is a $\varsigma$-semilinear involution.

**Proof.** They are subalgebras by the classical theorem and $(eAe)^{*} = eAe$, $(fAf)^{*} = fAf$ by the exchange; the restriction of $*$ is additive, of order two, anti-multiplicative, and $\varsigma$-semilinear on the same scalars.

**Remark.** Writing $A_{ij} = e_i A e_j$, the theorem says $A_{ij}^{*} = A_{ji}$: the involution acts on the four spaces as the transposition of their two indices. This is the algebraic form of the statement that conjugation reverses the order of a product, read on the decomposition.

### Why the Hermitian Condition is Needed

**Remark.** The classical decomposition holds for every idempotent, but the exchange holds only for the Hermitian ones. For a general idempotent $e$ and $f = 1 - e$ the same computation gives

$$
(eAf)^{*} = f^{*} A e^{*} ,
$$

which is $fAe$ when $e$ is Hermitian, since then $f$ is too, and which need not be $fAe$ for a general idempotent. In $M_2(k)$ with the transpose and the non-symmetric idempotent $e$ above one has $f^{*}Ae^{*} \neq fAe$, so the conjugate of the mixed space $eAf$ is not the other mixed space $fAe$. The Hermitian condition is therefore what makes the involution exchange the two mixed spaces.

## The Projectors of a Hermitian Root

**The notation of this section.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, the unit is $e_t$, and the star is the Hermitian adjoint. Take $\tilde Z=i\vec u$ with $\vec u$ a real unit vector, so that $\tilde Z^{2}=e_t$ and $\tilde Z^{*}=\tilde Z$, and set

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+\tilde Z\bigr)=\tfrac12\bigl(e_t+ i\vec u\bigr).
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t-\tilde Z\bigr)=\tfrac12\bigl(e_t- i\vec u\bigr).
$$

This is the halving map $\tilde Z\mapsto\tfrac12(e_t+\tilde Z)$ of *The Square Roots of One in the Biquaternion Algebra and The Idempotents of the Biquaternion Algebra* read on the Hermitian root; they are the $e$ and $f$ of the previous sections, and $e+f=e_t$.

**The six properties.** Each is a statement about the pair, and each is one line.

| property | identity | why |
|---|---|---|
| idempotent | $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--}$ | $\tfrac14(e_t\pm2\tilde Z+\tilde Z^{2})=\tfrac12(e_t\pm\tilde Z)$ |
| orthogonal | $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}$ | $\tfrac14(e_t-\tilde Z^{2})=0$ |
| complete | $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ | the $\tilde Z$ terms cancel |
| Hermitian | $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$ | $\tilde Z^{*}=\tilde Z$ |
| trace one | $2\,\mathrm{Sc}\,\tilde\Pi_{\mathrm{id},++}=1,\quad 2\,\mathrm{Sc}\,\tilde\Pi_{\mathrm{id},--}=1$ | $\mathrm{Sc}\,\tilde Z=0$ |
| minimal | $\dim_{\mathbb{R}}\mathbb{B}\tilde\Pi_{\mathrm{id},++}=4,\quad \dim_{\mathbb{R}}\mathbb{B}\tilde\Pi_{\mathrm{id},--}=4$ | trace one, idempotent, $\mathbb{C}^{2}$ of complex dimension two |

**The Hermitian row is the one that matters here.** Every Hermitian root gives Hermitian projectors, for every point of $S^{2}$ and independently of any frame, so the halving map carries the sphere of imaginary roots onto a family of Hermitian idempotents and nothing has to be checked case by case. Since $\mathbb{B}_{\Psi}$ is by definition the $+1$ eigenspace of the star, both projectors lie in $\mathbb{B}_{\Psi}$, and so does the root they come from.

**The matrix image, and the two angles it prints.** In the standard display $e_t\mapsto\mathrm{I}$ and $i\vec e_{\imath}\mapsto\sigma_{\imath}$, so with $\vec u=(\sin\theta\cos\varphi,\ \sin\theta\sin\varphi,\ \cos\theta)$,

$$
\tilde\Pi_{\mathrm{id},++}\ \mapsto\ \tfrac12
\begin{pmatrix}
1+\cos\theta & \sin\theta\,e^{-i\varphi}\\[2pt]
\sin\theta\,e^{i\varphi} & 1-\cos\theta
\end{pmatrix},
$$

the spectral projector of $\vec u\cdot\vec\sigma$. The diagonal split prints the polar angle and the phase of the off-diagonal entry prints the azimuth, so one idempotent carries the whole direction. At the equator $\theta=\pi/2$ the off-diagonal entry has modulus one and the projector is $\tfrac12\begin{pmatrix}1&e^{-i\varphi}\\ e^{i\varphi}&1\end{pmatrix}$, the rank-one projector of a pure state with the phase of $\vec u$ as its interference term.

**The two conjugations act differently.** The star fixes each projector; the quaternion conjugation exchanges them, $\tilde\Pi_{\mathrm{id},++}^{\natural}=\tilde\Pi_{\mathrm{id},--}$, so

$$
N(\tilde\Pi_{\mathrm{id},++})=\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},++}^{\natural}=\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0 .
,\qquad 
N(\tilde\Pi_{\mathrm{id},--})=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},--}^{\natural}=\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0 .
$$

The quaternionic norm vanishes on the whole family: the projectors are Non-Regular, and no statement about them can be a statement about a norm.

## The Mixed Elements of a Hermitian Peirce Basis

**Answer: neither Hermitian nor anti-Hermitian, and never, unless the element vanishes.** The involution of §*The Involution on the Peirce Spaces* exchanges the two mixed spaces; the two propositions below say what that exchange excludes.

**Lemma (the two mixed corners are disjoint).** If $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0= \tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}$, then $\mathbb{B}_{+-}\cap\mathbb{B}_{-+}=\{0\}$.

*Proof.* Let $\tilde Q=\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde Q\tilde\Pi_{\mathrm{id},++}$. Then

$$
\tilde Q=\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--}
=\tilde\Pi_{\mathrm{id},++}\bigl(\tilde\Pi_{\mathrm{id},--}\tilde Q\tilde\Pi_{\mathrm{id},++}\bigr)\tilde\Pi_{\mathrm{id},--}
=\bigl(\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}\bigr)\tilde Q\bigl(\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}\bigr)=0 .
$$

**Proposition.** Let $\tilde Z^{2}=e_t$ with $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde Z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde Z)$ both Hermitian, and let $\tilde Q\in\mathbb{B}_{+-}$ with $\tilde Q\neq0$. Then $\tilde Q^{*}\in\mathbb{B}_{-+}$ and $\tilde Q\neq\tilde Q^{*}$, $\tilde Q\neq-\tilde Q^{*}$.

*Proof.* First $\tilde Q^{2}=\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--}=0$, using $\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$: every nonzero element of a mixed corner is a nilpotent. Next, the star reverses products and fixes both projectors, so

$$
\tilde Q^{*}=\bigl(\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--}\bigr)^{*}
=\tilde\Pi_{\mathrm{id},--}\tilde Q^{*}\tilde\Pi_{\mathrm{id},++}\ \in\ \mathbb{B}_{-+}.
$$

If $\tilde Q=\tilde Q^{*}$ then $\tilde Q\in\mathbb{B}_{+-}\cap\mathbb{B}_{-+}$ and the lemma gives $\tilde Q=0$; if $\tilde Q=-\tilde Q^{*}$ then $-\tilde Q\in\mathbb{B}_{+-}\cap\mathbb{B}_{-+}$ and again $\tilde Q=0$. Both contradict $\tilde Q\neq0$.

**Nothing in the proof depends on the axis.** It uses $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ and $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$ only: the first holds for every complete orthogonal pair, the second is the Hermiticity of the idempotents. So the conclusion holds at every Hermitian root, not only at the purely imaginary ones, and it is the reason the star-stable normalization $\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},+-}^{*}$ of a Peirce basis cannot be read as a Hermiticity condition on either element.

**What the star does instead: it exchanges the two corners.**

$$
{}^{*}:\ \mathbb{B}_{+-}\longrightarrow\mathbb{B}_{-+},\qquad
\vec\Pi_{\mathrm{nil},+-}\longmapsto\vec\Pi_{\mathrm{nil},-+},\qquad\text{and back.}
$$

The pair is stable under the star, each element of the pair is not, and the two statements are not in tension: it is the pair, not the element, that the conjugation fixes as a set. The reason is structural — a decomposition of a real algebra into two complementary subspaces exchanged by an antilinear involution cannot hold a nonzero fixed element of one of them, since an element of $\mathbb{B}_{+-}$ fixed by the star would lie in $\mathbb{B}_{-+}$ as well.

### Why: Equal Weights in the Two Sectors

**The normal form of a nilpotent.** Write $\tilde Q=Q_te_t+\vec Q$. The square of a pure element is $\vec Q^{2}=-(\vec Q,\vec Q)e_t$ for the complex bilinear form $(\cdot,\cdot)$, so

$$
\tilde Q^{2}=0\iff Q_t=0\ \text{and}\ (\vec Q,\vec Q)=0 .
$$

With $\vec Q=\vec u_2+i\vec u_3$ and $\vec u_2,\vec u_3$ real, the second condition is the pair of real equations

$$
(\vec u_2,\vec u_2)=(\vec u_3,\vec u_3),\qquad (\vec u_2,\vec u_3)=0 .
$$

So **the real and imaginary parts of a nilpotent are orthogonal real vectors of equal length**, and conversely any such pair gives a nilpotent. Up to scale this is $\tfrac12(\vec u_2+i\vec u_3)$, parametrised by a direction, an orientation in the plane perpendicular to it, and a length; the family is the nilpotent cone of *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*.

**Why equal lengths forbid both.** With $(\vec u_2,\vec u_3)=0$ and $(\vec u_2,\vec u_2)=(\vec u_3,\vec u_3)\neq0$, and with real pure elements anti-Hermitian,

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\vec u_2+i\vec u_3),\qquad
\vec\Pi_{\mathrm{nil},+-}^{*}=\tfrac12(-\vec u_2+i\vec u_3),
$$

so

$$
\vec\Pi_{\mathrm{nil},+-}=\vec\Pi_{\mathrm{nil},-+}^{*}\iff \vec u_2=0\iff\vec\Pi_{\mathrm{nil},+-}=0,
\qquad
\vec\Pi_{\mathrm{nil},+-}=-\vec\Pi_{\mathrm{nil},-+}^{*}\iff \vec u_3=0\iff\vec\Pi_{\mathrm{nil},+-}=0 .
$$

Hermiticity would require the real part to vanish, anti-Hermiticity the imaginary part, and nilpotence says the two parts have equal length: each condition kills the element. **A nilpotent is a mixed-sector element of equal weight in $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$**, and that equal weight is exactly why its square vanishes — the two sectors cancel.

**The shape of the conjugate, since it is easy to get wrong.** The pair of nilpotents of one Peirce basis is not $\tfrac12(\vec u_2\pm i\vec u_3)$. It is

$$
\tfrac12(\vec u_2+i\vec u_3)\quad\text{and}\quad \tfrac12(-\vec u_2+i\vec u_3),
$$

that is, the two elements share the imaginary part and carry opposite real parts; the conjugate of the first is the second, and it is the *negative* of the other sign choice.

### The Five Observables of a Frame

**The count is five, the dimension is four.** The Hermitian half is $\mathbb{B}_{\Psi}=\{h_te_t+i\vec h\}$ with $h_t\in\mathbb{R}$ and $\vec h$ real, of real dimension four; the unit and the three axes are a basis of it. The two projectors are *not* two further directions: $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ and $\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}=i\vec u$, so

$$
\operatorname{rank}_{\mathbb{R}}\bigl\{i\vec u,\ \tilde\Pi_{\mathrm{id},++},\ \tilde\Pi_{\mathrm{id},--}\bigr\}=2 .
$$

With an oriented pair $\vec u_2,\vec u_3$ completing the axis, five Hermitian elements are named by the construction:

| element | spectrum | trace | where it comes from |
|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $\{0,1\}$ | $1$ | the diagonal corner $\mathbb{B}_{++}$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $\{0,1\}$ | $1$ | the diagonal corner $\mathbb{B}_{--}$ |
| $\tfrac12 i\vec u$ | $\{-\tfrac12,+\tfrac12\}$ | $0$ | the difference of the two projectors |
| $\tfrac12 i\vec u_2$ | $\{-\tfrac12,+\tfrac12\}$ | $0$ | $i$ times the antisymmetric part of the mixed corners |
| $\tfrac12 i\vec u_3$ | $\{-\tfrac12,+\tfrac12\}$ | $0$ | the symmetric part of the mixed corners |

The spectra follow from two lines: $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--}$ with $\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++})=\tfrac12,\quad \mathrm{Sc}(\tilde\Pi_{\mathrm{id},--})=\tfrac12$ gives trace $1$ and spectrum $\{0,1\}$, and $\bigl(\tfrac12 i\vec u_k\bigr)^{2}=\tfrac14e_t$ with $\mathrm{Sc}\bigl(\tfrac12i\vec u_k\bigr)=0$ gives trace $0$ and spectrum $\{\mp\tfrac12\}$.

**One relation, and it is the identity.** Since

$$
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,\qquad
\tfrac12 i\vec u=\tfrac12\bigl(\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}\bigr),
$$

one has

$$
\operatorname{rank}_{\mathbb{R}}\Bigl\{\tilde\Pi_{\mathrm{id},++},\ \tilde\Pi_{\mathrm{id},--},\ \tfrac12i\vec u,\ \tfrac12i\vec u_2,\ \tfrac12i\vec u_3\Bigr\}=4=\dim_{\mathbb{R}}\mathbb{B}_{\Psi},
$$

with exactly one relation. **The projectors do not add the axis; they add the identity.** The axis is already among the five, and the two projectors re-express it together with $e_t$. The decomposition is therefore

$$
\mathbb{B}_{\Psi}=\mathbb{R}e_t\ \oplus\ \mathbb{R}\tfrac12i\vec u\ \oplus\ \mathbb{R}\tfrac12i\vec u_2\ \oplus\ \mathbb{R}\tfrac12i\vec u_3,
$$

one trace direction and three traceless ones, and the five named observables are those four directions under a redundant presentation.

**The three traceless directions are a Pauli triple.** With $h_k:=\tfrac12i\vec u_k$ and the orientation $\vec u\times\vec u_2=\vec u_3$,

$$
h_k^{2}=\tfrac14e_t,\qquad \{h_j,h_k\}=0\ (j\neq k),\qquad [h_1,h_2]=i\,h_3,\quad [h_2,h_3]=i\,h_1,\quad [h_3,h_1]=i\,h_2,
$$

the relations of $\mathfrak{su}(2)$ with Hermitian generators; the right-hand side carries the $i$ because the commutator of two Hermitian elements is anti-Hermitian. No two of the three commute, and no two are jointly diagonal.

**Populations and coherences.** $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ are the diagonal corners: Hermitian, idempotent, spectrum $\{0,1\}$, exclusive and exhaustive. The mixed corners hold the coherences: off-diagonal, nilpotent, and by the proposition of §*The Mixed Elements of a Hermitian Peirce Basis* never Hermitian, so never observables. The two Hermitian combinations of the mixed corners are $\tfrac12i\vec u_3$ and $\tfrac12i\vec u_2$, and their expectation vanishes on either projector, because

$$
\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}\bigr)=0
,\qquad 
\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},+-}\bigr)=0
$$

on both signs: one of the two corner products vanishes and the other is the nilpotent itself, whose scalar part is zero. So the weight of either coherence in either population vanishes — a coherence is not a population.

**The antisymmetric half generates the exchange.** The anti-Hermitian $\tfrac12\vec u_2$ generates the rotation by $\pi$ about $\vec u_2$, whose conjugation exchanges the two projectors,

$$
\vec u_2\,\tilde\Pi_{\mathrm{id},++}\,\vec u_2^{*}=\tilde\Pi_{\mathrm{id},--},
,\qquad 
\vec u_2\,\tilde\Pi_{\mathrm{id},--}\,\vec u_2^{*}=\tilde\Pi_{\mathrm{id},++},
$$

so the difference of the two nilpotents, read as a generator, is exactly the operation that swaps the two corners; read as an observable after the central $i$, it is the second transverse direction. The passage between the two readings is the bridge $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$ of *The Two Halves over $\mathbb{C}$: Hermitian and Anti-Hermitian*, §*The Triple of an Axis, Dressed Twice*.

## Orthogonality and the Partial Order

### Orthogonal Hermitian Idempotents

**Definition.** Two idempotents $e$ and $f$ are **orthogonal** when $ef = fe = 0$.

**Proposition.** For Hermitian idempotents, $ef = 0$ if and only if $fe = 0$.

**Proof.** For Hermitian $e$ and $f$, $(ef)^{*} = f^{*}e^{*} = fe$, so $fe = (ef)^{*}$ and one of the two products vanishes exactly when the conjugate of the other does.

**Remark.** For Hermitian idempotents one has $e \star f = ef^{*} = ef$ and $f \star e = fe$, so the two notions of orthogonality, for the algebra product and for the derived product, coincide on Hermitian idempotents.

### The Sum of Two Hermitian Idempotents

**Theorem.** Suppose $A$ associative and $2$ invertible in $R$, and let $e$ and $f$ be Hermitian idempotents. Then $e + f$ is an idempotent if and only if $ef = fe = 0$.

**Proof.** If $ef = fe = 0$ then $(e + f)^{2} = e^{2} + ef + fe + f^{2} = e + f$, so $e + f$ is an idempotent, and this direction uses neither associativity nor $2$. Conversely if $(e + f)^{2} = e + f$ then $e^{2} + ef + fe + f^{2} = e + f$, that is $ef + fe = 0$. Multiplying that relation on the left by $e$ gives $ef + efe = 0$ and on the right by $e$ gives $efe + fe = 0$, whence $ef = fe = -efe$; then $ef = fe$ and $2ef = ef + fe = 0$. As $2$ is invertible, $ef = 0$, and $fe = ef = 0$.

**Remark.** Both hypotheses are used in the forward direction: the multiplication by $e$ on either side is associativity, and the deduction $ef = 0$ from $2ef = 0$ is the invertibility of $2$. The second cannot be dropped. Over $\mathbb{F}_{2}$ the Hermitian idempotents $e = E_{22}$ and $f = 1$ of $M_2(\mathbb{F}_{2})$ with the transpose satisfy $e + f = E_{11}$, an idempotent, because $1 = E_{11} + E_{22}$ in characteristic two, while $ef = E_{22} \neq 0$. The Hermitian hypothesis is carried for the rest of the section, where the equivalence of $ef = 0$ and $fe = 0$ does use it; the implication proved here does not.

### The Partial Order

**Definition.** For Hermitian idempotents write $e \preceq f$ when $ef = fe = e$.

**Proposition.** The relation $\preceq$ is a partial order on the Hermitian idempotents, and $0 \preceq e \preceq 1$ for every Hermitian idempotent $e$.

**Proof.** It is reflexive because $e^{2} = e$. It is antisymmetric: if $e \preceq f$ and $f \preceq e$ then $e = ef = f$. It is transitive: if $e \preceq f$ and $f \preceq g$ then $ef = e$ and $fg = f$, so

$$
eg = (ef)g = e(fg) = ef = e, \qquad ge = g(fe) = (gf)e = fe = e ,
$$

and $e \preceq g$; both chains use associativity. Finally $0 \preceq e$ because $0e = e0 = 0$, and $e \preceq 1$ because $e1 = 1e = e$.

**Proposition.** If $e \preceq f$ then $g = f - e$ is a Hermitian idempotent orthogonal to $e$ with $f = e + g$. Conversely if $g$ is a Hermitian idempotent orthogonal to $e$ then $e \preceq e + g$.

**Proof.** If $e \preceq f$ then $fe = ef = e$, so $g^{*} = f^{*} - e^{*} = f - e = g$ and

$$
g^{2} = (f - e)^{2} = f^{2} - fe - ef + e^{2} = f - e - e + e = f - e = g ,
$$

while $eg = ef - e^{2} = e - e = 0$ and $ge = fe - e^{2} = 0$. Conversely if $g$ is Hermitian and $eg = ge = 0$ then $e(e + g) = e^{2} + eg = e$ and $(e + g)e = e^{2} + ge = e$, so $e \preceq e + g$.

**Proposition (the join of orthogonal idempotents).** If $e$ and $f$ are orthogonal Hermitian idempotents then $e + f$ is their least upper bound for $\preceq$.

**Proof.** The element $e + f$ is a Hermitian idempotent because the two are Hermitian and $ef = fe = 0$, with no hypothesis on $2$. One has $e(e + f) = e^{2} + ef = e$ and $(e + f)e = e^{2} + fe = e$, so $e \preceq e + f$, and symmetrically $f \preceq e + f$. If $e \preceq g$ and $f \preceq g$ then $eg = ge = e$ and $fg = gf = f$, so

$$
(e + f)g = eg + fg = e + f, \qquad g(e + f) = ge + gf = e + f ,
$$

and $e + f \preceq g$. Hence $e + f$ is the least upper bound.

**Remark.** The Hermitian idempotents carry the operations that a Boolean algebra carries: $0$ is the least element and $1$ the greatest, $f - e$ is the complement of $e$ inside $f$, and a pair of orthogonal idempotents has a join. The analogy stops short of the Boolean laws because two Hermitian idempotents need not be comparable or orthogonal, and the complement is available only inside a larger idempotent rather than in the algebra as a whole.

## The Corner as a Sesqualgebra

**Theorem.** Let $e$ be a Hermitian idempotent. Then the corner $eAe$ is stable under the involution and under the derived product, it contains $e$, and with the restricted product $\star$ and the restricted involution it is a sesqualgebra. The element $e$ is a right $\star$-unit of it, and the corner is again the derived operation of an associative algebra with a unit, namely of $eAe$ itself with the restricted product and the unit $e$.

**Proof.** For $u = eae$ and $v = ebe$ in $eAe$ one has $v^{*} = eb^{*}e \in eAe$ by the exchange, so

$$
u \star v = uv^{*} = (eae)(eb^{*}e) = e\,(ae b^{*})\,e \in eAe ,
$$

and the corner is closed under the derived product; it is stable under $*$ and contains $e$. The two scalar rules are inherited from $A$, and the restriction of $*$ is an additive, anti-multiplicative involution of order two with the same $\varsigma$-semilinearity, so $eAe$ is a sesqualgebra. In it the element $e$ acts on the right, $u \star e = u e^{*} = ue = u$, and not on the left in general, so $e$ is a right $\star$-unit. The restricted juxtaposition is the product of the subalgebra $eAe$, whose unit is $e$, and the restricted $\star$ is by definition its derived operation.

**Remark.** The corner is an object of the same kind as the algebra it comes from, so the theory of this article applies to it in turn: its Hermitian idempotents are the elements of $eAe$ with $g^{2} = g$ and $g^{*} = g$, and its Hermitian elements are $H(eAe) = eAe \cap H(A)$.

## The Sesquilinear Peirce Table

### The Transposed Table

**Theorem.** Let $e$ be a Hermitian idempotent, $f = 1 - e$, and write $A_{ij} = e_i A e_j$ with $e_{1} = e$ and $e_{2} = f$. For the derived product,

$$
\boxed{\;A_{ij} \star A_{kl} \subseteq \delta_{jl}\, A_{ik}\;} .
$$

So the two indices that must agree are the right index $j$ of the first factor and the right index $l$ of the second, while the outer indices of the result are the two left indices $i$ and $k$. In the table of the algebra product it is instead the right index of the first factor and the left index of the second that must agree, $(e_i A e_j)(e_k A e_l) \subseteq \delta_{jk} e_i A e_l$; the sesquilinear table is the transpose of the ordinary one.

**Proof.** For $u = e_i a e_j$ and $v = e_k b e_l$ in the two spaces, the conjugate of $v$ is $v^{*} = e_l b^{*} e_k$ by the exchange of the Peirce spaces, so

$$
u \star v = u v^{*} = e_i a\,(e_j e_l)\,b^{*} e_k = \delta_{jl}\, e_i a e_j b^{*} e_k ,
$$

and the last element lies in $e_i A e_k = A_{ik}$ because $e_j b^{*} e_k$ is an element of $A$. The ordinary table is the classical one of *Unital Algebras*.

### The Products of the Derived Table

**Corollary.** With the notation above: $A_{ij} \star A_{kl} = 0$ unless $j = l$; $A_{ij} \star A_{kj} \subseteq A_{ik}$; and $A_{ij} \star A_{ij} \subseteq A_{ii}$. In particular each diagonal corner is closed under $\star$, and the two mixed spaces annihilate in the reversed order, $A_{12} \star A_{21} = 0$, whereas $A_{12}A_{21} \subseteq A_{11}$ for the algebra product.

**Proof.** The first statement is the general rule; the second is the rule with $l = j$; the third is the rule with $l = j$ and $k = i$. For the mixed spaces, $A_{12} \star A_{21} \subseteq \delta_{21}A_{11} = 0$, while $A_{12}A_{21} \subseteq \delta_{22}A_{11} = A_{11}$ in the ordinary table.

**Remark (the reading).** The mechanism is the exchange: the involution swaps the two indices of the second factor and sends $A_{kl}$ to $A_{lk}$, and then the classical table is applied to the first factor and to that conjugate, its agreeing indices $j$ and $l$ now both on the right. The reflection is exactly the transposition of the table, and it is the mark that the conjugate-linear slot leaves on the decomposition.

## The Two-Sided Decomposition

**Definition.** A family $e_{1}, \dots, e_{n}$ of Hermitian idempotents is **orthogonal** when $e_{i}e_{j} = 0$ for $i \neq j$, and **complete** when $e_{1} + \cdots + e_{n} = 1$.

**Theorem.** Let $e_{1}, \dots, e_{n}$ be an orthogonal complete family of Hermitian idempotents. Then

$$
\boxed{\;A = \bigoplus_{i,j} e_i A e_j\;} ,
$$

the table of the algebra product is $(e_i A e_j)(e_k A e_l) \subseteq \delta_{jk} e_i A e_l$, and the table of the derived product is $(e_i A e_j) \star (e_k A e_l) \subseteq \delta_{jl} e_i A e_k$. The diagonal sum $\bigoplus_{i} e_i A e_i$ is a $*$-subalgebra with unit $1$, each $e_i A e_i$ is a corner with unit $e_i$, and the off-diagonal sum is a bimodule over the diagonal.

**Proof.** Since $\sum_{i} e_{i} = 1$ acts as an invertible element, $a = \bigl(\sum_{i} e_{i}\bigr) a \bigl(\sum_{j} e_{j}\bigr) = \sum_{i,j} e_i a e_j$, which gives the sum. It is direct: a relation $\sum x_{ij} = 0$ with $x_{ij} \in e_i A e_j$, multiplied on the left by $e_{i'}$ and on the right by $e_{j'}$, leaves $x_{i'j'} = 0$ because $e_{i'} e_i = \delta_{i'i} e_{i'}$ and $e_j e_{j'} = \delta_{jj'} e_j$. For the two tables, the orthogonality $e_i e_j = \delta_{ij} e_i$ of the family gives

$$
(e_i A e_j)(e_k A e_l) = e_i A (e_j e_k) A e_l \subseteq \delta_{jk}\, e_i A e_l ,
$$

and, conjugating the second factor by the exchange so that it lies in $e_l A e_k$,

$$
(e_i A e_j) \star (e_k A e_l) = e_i A (e_j e_l) A e_k \subseteq \delta_{jl}\, e_i A e_k .
$$

The diagonal sum is closed under the product, since $e_i A e_i \cdot e_j A e_j \subseteq \delta_{ij}\, e_i A e_i$, and under $*$, and it contains $1 = \sum e_i$; the off-diagonal sum is carried into itself by multiplication on either side by the diagonal sum, because $e_i A e_i \cdot e_j A e_k \subseteq \delta_{ij}\, e_i A e_k$ with $j \neq k$, and symmetrically, so it is a two-sided bimodule over the diagonal sum.

**Remark.** The case $n = 2$ is the one-idempotent theorem read with $e_{1} = e$ and $e_{2} = f = 1 - e$, and the two statements are the same. There the off-diagonal sum is the two mixed spaces and its square lands in the diagonal sum, $e_1 A e_2 \cdot e_2 A e_1 \subseteq e_1 A e_1$ and $e_2 A e_1 \cdot e_1 A e_2 \subseteq e_2 A e_2$, the other products of two off-diagonal spaces being zero. For $n \geq 3$ that last statement fails: with three distinct indices $e_1 A e_2 \cdot e_2 A e_3 \subseteq e_1 A e_3$ is again off-diagonal, so only the bimodule statement survives in general. The family form is the one that a coordinate decomposition of a matrix algebra produces.

## The 2×2 Matrix Model

### The Complex Matrices

**Example.** Let $A = M_n(\mathbb{C})$ with the conjugate transpose and the derived operation $S \star T = ST^{*}$. The Hermitian idempotents are the matrices $P$ with $P^{2} = P = P^{*}$, and by the theorem on the derived operation they are exactly the $\star$-idempotents. For such a $P$ the four Peirce spaces are the four blocks that $P$ cuts out: the corner $PAP$, the two mixed spaces $PA(1 - P)$ and $(1 - P)AP$, and the complementary corner $(1 - P)A(1 - P)$. When $P$ is diagonal with $0$ and $1$ on the diagonal, the corner $PAP$ is the algebra of the matrices supported on the coordinates where the diagonal entry is $1$, and it is isomorphic to $M_k(\mathbb{C})$ with $k = \operatorname{tr} P$, while the two mixed spaces are the two off-diagonal blocks.

### Two-by-Two Cases

**Example (a diagonal idempotent).** For $A = M_2(\mathbb{C})$ with $P = E_{11}$ and $Q = 1 - P = E_{22}$ the four Peirce spaces are the four lines $\mathbb{C}E_{11}$, $\mathbb{C}E_{12}$, $\mathbb{C}E_{21}$ and $\mathbb{C}E_{22}$. The corner $PAP = \mathbb{C}E_{11}$ is a copy of $\mathbb{C}$ with the product $z \star w = z\bar w$, and the derived table reads

$$
E_{11} \star E_{11} = E_{11}, \qquad E_{12} \star E_{12} = E_{11}, \qquad E_{21} \star E_{21} = E_{22}, \qquad E_{11} \star E_{12} = 0 ,
$$

with $E_{12} \star E_{21} = E_{21} \star E_{12} = 0$ in agreement with the general rule, against $E_{12}E_{21} = E_{11}$ for the algebra product. The difference between the two tables is visible in the pair $E_{12}, E_{21}$: the ordinary product of the two mixed lines is the corner, while the derived product vanishes.

**Example (a non-diagonal idempotent).** For $A = M_2(\mathbb{C})$ and

$$
P = \frac{1}{2}\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} ,
$$

a real symmetric matrix, so that $P^{2} = P = P^{*}$, the corner $PAP = \mathbb{C}P$ is again a copy of $\mathbb{C}$ with $P$ as its unit, and the two mixed spaces are $PA(1 - P)$ and $(1 - P)AP$.

### The Field and the Quaternions

**Example.** For $A = \mathbb{C}$ with the conjugation and $x \star y = x\bar y$, an idempotent is a solution of $e\bar e = e$. Writing $e = a + bi$ with real $a$ and $b$, the product $e\bar e = a^{2} + b^{2}$ is real, so $b = 0$ and $a^{2} = a$, whence $e$ is $0$ or $1$. The only idempotents are therefore $0$ and $1$ and the Peirce decomposition is the trivial one. The quaternion algebra $\mathbb{H}$ with the quaternion conjugation is a division algebra, so its only idempotents are $0$ and $1$ as well, and its Peirce decomposition is trivial; the biquaternion algebra $\mathbb{B} \cong M_2(\mathbb{C})$ falls under the matrix model.

### A Central Idempotent that is Not Hermitian

**Example.** In $A = R \times R$ with the involution that exchanges the two factors, the element $e = (1,0)$ is a central idempotent, and it is not Hermitian, since $e^{*} = (0,1) \neq e$. The classical Peirce decomposition applies to it, but the corner $eAe = R \times 0$ is not stable under the involution, its conjugate being $0 \times R$; the two mixed spaces are both $0$ here, since $eAf = fAe = 0$, so the failure is visible only at the corner. Centrality and the Hermitian condition are therefore independent: the unit is central and Hermitian, the element $(1,0)$ is central and not Hermitian, and a non-central Hermitian idempotent is $E_{11}$ in $M_n(\mathbb{C})$ with the conjugate transpose.

## Summary

A Hermitian idempotent of a sesqualgebra is an idempotent fixed by the involution. For the derived operation $x \star y = xy^{*}$ of an associative algebra with a unit and a $\varsigma$-semilinear involution, the $\star$-idempotents are exactly the Hermitian idempotents of the algebra, since $e \star e = ee^{*}$ and $e \star e = e$ already force $e^{*} = e$. The Peirce decomposition of the algebra, recalled from *Unital Algebras*, splits $A = eAe \oplus eAf \oplus fAe \oplus fAf$ with $f = 1 - e$, and the involution acts on it by the exchange $(e_i A e_j)^{*} = e_j A e_i$: it carries the two corners to themselves and exchanges the two mixed spaces. That exchange is exactly what fails for a non-Hermitian idempotent, for which $(eAf)^{*} = f^{*}Ae^{*}$ need not be $fAe$. Two Hermitian idempotents are orthogonal when $ef = 0$, equivalently $fe = 0$, and, when $2$ is invertible, $e + f$ is an idempotent exactly when they are orthogonal; the two hypotheses are used in the forward direction, and over $\mathbb{F}_2$ the implication fails, as $e = E_{22}$ and $f = 1$ in $M_2(\mathbb{F}_2)$ show. The Hermitian idempotents carry the partial order $e \preceq f$ defined by $ef = fe = e$, under which $f - e$ is the complement of $e$ in $f$ and the sum of orthogonal idempotents is their join. A corner of a Hermitian idempotent is a $*$-stable subalgebra and, with the restricted product and involution, a sesqualgebra of the same kind, with $e$ as a right $\star$-unit. Finally the derived product obeys the transposed Peirce table $A_{ij} \star A_{kl} \subseteq \delta_{jl}A_{ik}$, whose two agreeing indices are on the right, against the classical table $(e_i A e_j)(e_k A e_l) \subseteq \delta_{jk}e_i A e_l$ whose agreeing indices are in the middle; the transposition is the mark of the conjugate-linear slot and it separates the two tables, for instance $A_{12} \star A_{21} = 0$ against $A_{12}A_{21} \subseteq A_{11}$. A complete orthogonal family of Hermitian idempotents gives the two-sided decomposition $A = \bigoplus_{i,j} e_i A e_j$, whose diagonal sum is a $*$-subalgebra with unit $1$. The model is $M_n(\mathbb{C})$ with the conjugate transpose, where the Hermitian idempotents are the matrices with $P^{2} = P = P^{*}$, the Peirce spaces of a diagonal idempotent are the four blocks, and the corner is a matrix algebra $M_k(\mathbb{C})$ with $k = \operatorname{tr} P$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $e^{2} = e$ | an idempotent of the associative algebra |
| $e^{*} = e$ | the Hermitian condition; a Hermitian idempotent satisfies both |
| $x \star y = xy^{*}$ | the derived operation, the sesquilinear product of the article |
| $e \star e = e$ | a $\star$-idempotent, equivalently a Hermitian idempotent |
| $f = 1 - e$ | the complementary idempotent, Hermitian when $e$ is |
| $eAe$, $eAf$, $fAe$, $fAf$ | the four Peirce spaces of $e$ |
| $A_{ij} = e_i A e_j$ | the Peirce spaces in the two-index notation, $e_1 = e$, $e_2 = f$ |
| $(e_i A e_j)^{*} = e_j A e_i$ | the exchange of the Peirce spaces by the involution |
| $ef = fe = 0$ | orthogonality of two Hermitian idempotents |
| $A_{ij} \star A_{kl} \subseteq \delta_{jl}A_{ik}$ | the transposed Peirce table of the derived product |
| $e \preceq f \iff ef = fe = e$ | the partial order of the Hermitian idempotents |
| $e_{1}, \dots, e_{n}$ | an orthogonal complete family, $\sum e_i = 1$ |
| $\bigoplus_{i,j} e_i A e_j$ | the two-sided Peirce decomposition |

## Further Reading

- Richard S. Pierce, *Associative Algebras* (Graduate Texts in Mathematics 88, Springer, 1982), for the idempotents, the Peirce decomposition of an associative algebra, and the corner algebras that a family of orthogonal idempotents produces.
- T. Y. Lam, *A First Course in Noncommutative Rings* (Graduate Texts in Mathematics 131, Springer, 2001), for the idempotents and the Peirce decomposition in the theory of rings and modules.
- I. N. Herstein, *Rings with Involution* (University of Chicago Press, 1976), for the Hermitian elements and the fixed idempotents of an involution and the corners they cut out.
- Max-Albert Knus, Alexander Merkurjev, Markus Rost and Jean-Pierre Tignol, *The Book of Involutions* (American Mathematical Society Colloquium Publications 44, 1998), for the Hermitian idempotents of an algebra with involution and the self-adjoint idempotents of the classical matrix case.
- Nathan Jacobson, *Structure and Representations of Jordan Algebras* (American Mathematical Society, 1968), for the Peirce decomposition of a Jordan algebra, where a single middle space replaces the two mixed spaces of the associative case.
