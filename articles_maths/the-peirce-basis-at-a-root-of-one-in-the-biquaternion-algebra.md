# __The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra__

## Introduction

**The question.** A root of $+1$ in $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ carries the pair of idempotents $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde{Ζ})$, the pair map is a bijection from the roots onto the ordered complete orthogonal pairs, and the pair cuts the algebra into the four Peirce lines $\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}$. The lines are *Peirce Decompositions of the Biquaternion Algebra*. This article asks the next question: does the family carried by a root admit a Peirce basis, and which elements does the basis have?

**The answer.** At the two central roots $\pm e_t$ one idempotent of the pair vanishes, two of the four corners vanish with it, and no basis exists. At every other root the pair is nondegenerate, the four corners are complex lines, a basis exists, and its two mixed elements are written in closed form from the coefficients of the root alone. There are two forms, one at a purely imaginary root and one at a non-Hermitian root, and both are instances of one criterion on a pair of elements.

**What is cited, and what is added.** The pair, the halving map, the corners, the corner rule, the abstract existence theorem and the frame group are cited. Three things are added. First, a criterion: a pair $\tilde A,\tilde B$ read off the root, subject to four algebraic conditions, produces a basis, and the proof is a computation of five lines. Second, the two closed forms, one for each pure family, obtained by applying the criterion. Third, a transport: a single element of the algebra carries the basis at a purely imaginary root to the basis at any non-Hermitian root with that root's imaginary direction, so the second form is the first one conjugated.

**The names.** The corpus calls the roots $\pm i\vec u$ the *purely imaginary* roots, and the note this article comes from calls them *Hermitian*; the two words name the same family, and this article uses the corpus word, with the identification made once here. The roots $\pm e_t$ are the *trivial* roots.

**The spectral roots.** Two uses of a Peirce basis at a nontrivial root are the spectral bases. The spectral root $\vec{Ζ}=-i\vec Q/B$ of a Radial biquaternion ($B^2\neq0$) carries the pair whose Peirce basis is the eigenbasis (*The Eigenbasis of a Radial Biquaternion*). For a Non-Radial element with $\vec Q^2=0$, $\vec Q\neq0$, a root compatible with the nilpotent part, $\tilde\zeta\vec Q=\vec Q$ and $\vec Q\tilde\zeta=-\vec Q$, carries the adapted pair whose Peirce basis is the Jordan basis (*The Jordan Basis of a Non-Radial Biquaternion*). The comparison is *The Spectral Bases as Peirce Bases*.

**The plan.** §*The Pair of a Root* collects the data a root carries and the one exceptional family. §*The Degenerate Pair at $\pm e_t$* states the failure. §*The Criterion of the Two Elements* proves the criterion. §*The Basis at a Purely Imaginary Root* and §*The Basis at a Non-Hermitian Root* apply it. §*The Transport* conjugates one into the other. §*The Frame at a Root* counts the freedom. §*The Matrix Reading of the Peirce Pair* reads the two forms as two diagonalisations of one complex reflection. The worked examples are in §*Worked Examples* below.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article — the axis, the ordered completion, the oriented orthonormal basis and the Peirce basis — is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article defines its object for its own sake and needs no declared direction; the reader who wants the chain reads it there.

## The Pair of a Root

**Proposition (the pair of a root is a complete orthogonal family).** Let $\tilde{Ζ}$ satisfy $\tilde{Ζ}^{2}=e_t$ and put $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde{Ζ})$. Then $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--}$,

$$
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=\tfrac14(e_t-\tilde{Ζ}^{2})=0,\qquad \tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,
$$

and $\tilde\Pi_{\mathrm{id},++}\ne0$ exactly when $\tilde{Ζ}\ne-e_t$, $\tilde\Pi_{\mathrm{id},--}\ne0$ exactly when $\tilde{Ζ}\ne e_t$.

**Proof.** The square is $\tfrac14(e_t+2\tilde{Ζ}+\tilde{Ζ}^{2})=\tfrac14(2e_t+2\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++},\quad \tfrac14(e_t-2\tilde{Ζ}+\tilde{Ζ}^{2})=\tfrac14(2e_t-2\tilde{Ζ})=\tilde\Pi_{\mathrm{id},--}$, the orthogonality is the difference of two squares, and the sum is immediate. If $\tilde\Pi_{\mathrm{id},++}=0$ then $\tilde{Ζ}=-e_t$, and conversely; the same with the signs exchanged.

**Proposition (the root is read on the pair).** $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$, so the pair determines the root and the map $\tilde{Ζ}\mapsto(\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--})$ is injective; it is surjective onto the ordered complete orthogonal pairs by *The Two Idempotents of a Root of One*, §*The Correspondence with the Roots of One*.

**Proof.** $\tfrac12(e_t+\tilde{Ζ})-\tfrac12(e_t-\tilde{Ζ})=\tilde{Ζ}$. The rest is the cited theorem.

**The four corners of a root.** For a root other than $\pm e_t$ the family is nondegenerate, so the four corners are complex lines, the two diagonal ones spanned by the idempotents. The mixed corners are the products

$$
\mathbb{B}_{+-}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},--},\qquad
\mathbb{B}_{-+}=\tilde\Pi_{\mathrm{id},--}\mathbb{B}\tilde\Pi_{\mathrm{id},++},
$$

and their product is nonzero by *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*Existence: The Nilpotent Route*: a vanishing product would give $\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},--}=0$, and since the two-sided ideal $\mathbb{B}\tilde\Pi_{\mathrm{id},--}\mathbb{B}$ is the whole algebra, the idempotent $\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}^{2}$ would be a sum of vanishing terms. The corner rule is that article's §*Definition*: each mixed element is invariant under the idempotent on its own side and annihilated by the other.

**The three families read on the pair.**

| Root family | $\tilde{Ζ}$ | $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},--}$ | Pair | Basis |
|---|---|---|---|---|---|
| Trivial | $\pm e_t$ | $e_t$ or $0$ | $0$ or $e_t$ | degenerate | none |
| Purely imaginary | $i\vec u$, $\lvert\vec u\rvert=1$ | $\tfrac12(e_t+i\vec u)$ | $\tfrac12(e_t-i\vec u)$ | nondegenerate, Hermitian | §*The Basis at a Purely Imaginary Root* |
| Non-Hermitian | $\vec\zeta+i\vec\zeta'$, $\vec\zeta\ne0$ | $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$ | $\tfrac12(e_t-\vec\zeta-i\vec\zeta')$ | nondegenerate, not Hermitian | §*The Basis at a Non-Hermitian Root* |

The two columns of idempotents are the reason the two pure cases are treated apart. At a purely imaginary root both idempotents are Hermitian and the two mixed corners are the two isotropic lines of the complexified plane orthogonal to $\vec u$; at a non-Hermitian root neither idempotent is Hermitian, and the plane carrying the mixed corners is not real.

## The Degenerate Pair at $\pm e_t$

**Proposition (no basis at the trivial roots).** Let $\tilde{Ζ}=\pm e_t$. Then one member of the pair is $0$, the two mixed corners built on it vanish, and the family has no Peirce basis.

**Proof.** At $\tilde{Ζ}=e_t$ the pair is $(e_t,0)$, so $\mathbb{B}_{+-}=e_t\mathbb{B}0=0$ and $\mathbb{B}_{-+}=0\mathbb{B}e_t=0$; at $\tilde{Ζ}=-e_t$ the pair is $(0,e_t)$ and the same two corners vanish. A Peirce basis requires a nonzero element in each mixed corner, and there is none. The diagonal corner of the surviving idempotent is $\mathbb{B}_{++}=\mathbb{B}$, the whole algebra, so not a line either.

**The failure is the degenerate one, and the principle behind it is general.** *The Peirce Basis in $n$ Dimensions*, §*What the Basis Is Not*, states the principle: a basis exists only when the components are lines, and a component of dimension greater than one carries a whole space of elements, no single one of which spans it. Here the surviving diagonal corner is the whole algebra. *The Peirce Basis of the Split-Complex Algebra* gives the other degenerate instance, where the two mixed lines vanish and only the two idempotents can be chosen. The pair of a root is the family that passes through both regimes: nondegenerate at every root other than $\pm e_t$, degenerate at the two central ones.

**The two roots are not a defect of the construction.** Every solution of the idempotent equation of the algebra is $\tfrac12(e_t+\tilde{Ζ})$ for a root, and the two trivial roots carry the scalar solutions $0$ and $e_t$; these are excluded from the potency idempotent class, so every potency idempotent comes from a nontrivial root. The halving map is a bijection, so the degenerate pairs are exactly two, and they are the images of the two central roots. The Peirce basis exists on the complement, which is the subject of the rest of the article.

## The Criterion of the Two Elements

**Lemma (the criterion).** Let $\tilde{Ζ}$ satisfy $\tilde{Ζ}^{2}=e_t$ and $\tilde{Ζ}\ne\pm e_t$, and let $\tilde A,\tilde B\in\mathbb{B}$ satisfy

$$
\tilde A^{2}=e_t,\qquad \tilde B^{2}=-e_t,\qquad \tilde A\tilde B+\tilde B\tilde A=0,\qquad \tilde A\tilde B-\tilde B\tilde A=-2\tilde{Ζ}.
$$

Then

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde{Ζ}),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\tilde A+\tilde B),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(\tilde A-\tilde B)
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde{Ζ}),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\tilde A+\tilde B),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(\tilde A-\tilde B)
$$

is a Peirce basis of the pair.

**Proof.** *Nilpotence.* $(\tilde A\pm\tilde B)^{2}=\tilde A^{2}+\tilde B^{2}\pm(\tilde A\tilde B+\tilde B\tilde A)=e_t-e_t=0$, so the two mixed elements are nilpotents. *The two products.* $(\tilde A+\tilde B)(\tilde A-\tilde B)=\tilde A^{2}-\tilde B^{2}-(\tilde A\tilde B-\tilde B\tilde A)=2e_t+2\tilde{Ζ}$, hence $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$; the same expansion with the signs exchanged gives $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$. *The corner actions.* The two relations read $\tilde A\tilde B=-\tilde B\tilde A=-\tilde{Ζ}$, hence $\tilde{Ζ}=-\tilde A\tilde B$, and then $\tilde{Ζ}\tilde A=-\tilde A\tilde B\tilde A=\tilde B$ and $\tilde{Ζ}\tilde B=-\tilde A\tilde B^{2}=\tilde A$, using $\tilde A\tilde B\tilde A=-\tilde B\tilde A^{2}=-\tilde B$. Therefore

$$
\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},+-}=\tfrac14\bigl(\tilde A+\tilde B+\tilde{Ζ}\tilde A+\tilde{Ζ}\tilde B\bigr)=\tfrac14(\tilde A+\tilde B+\tilde B+\tilde A)=\tfrac12(\tilde A+\tilde B),
$$

and the three other actions follow by the exchanges $\tilde A\mapsto-\tilde A$ and $\tilde B\mapsto-\tilde B$. The vanishing products are the complements of these; for instance

$$
\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}=\tfrac14\bigl(\tilde A-\tilde B+\tilde{Ζ}\tilde A-\tilde{Ζ}\tilde B\bigr)=\tfrac14(\tilde A-\tilde B+\tilde B-\tilde A)=0,
$$

and the three others follow by symmetry. *Non-vanishing.* If $\vec\Pi_{\mathrm{nil},+-}=0$ then $\tilde A=-\tilde B$ and $\tilde A^{2}=\tilde B^{2}$, that is $e_t=-e_t$, which fails in characteristic zero; the idempotents are nonzero because $\tilde{Ζ}\ne\mp e_t$. *Independence.* A vanishing combination

$$
\alpha\tilde\Pi_{\mathrm{id},++}+\beta\vec\Pi_{\mathrm{nil},+-}+\gamma\vec\Pi_{\mathrm{nil},-+}+\delta\tilde\Pi_{\mathrm{id},--}=0,
$$

multiplied on the left by $\tilde\Pi_{\mathrm{id},++}$ and on the right by $\tilde\Pi_{\mathrm{id},--}$, gives $\beta\vec\Pi_{\mathrm{nil},+-}=0$, hence $\beta=0$, and the three other coefficients follow by the same multiplication with the other three corner pairs.

**Why the criterion is worth having.** The existence theorem of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*Existence: The Nilpotent Route*, proves that a basis exists, by the simplicity of $\mathbb{B}$ and the nonvanishing of $u\mathbb{B}_{-+}$; it does not produce one element. The criterion produces both elements at once, from two elements whose squares and products are known, and it is the route from the coefficients of a root to the basis. The cost is the fourth hypothesis, which says that the commutator of the pair is the root: the root is the obstruction to the two elements commuting, and the two closed forms below are two ways of splitting it.

## The Basis at a Purely Imaginary Root

**Theorem.** Let $\tilde{Ζ}=i\vec u$ with $\vec u$ a real unit vector. Choose a real unit vector $\vec v$ orthogonal to $\vec u$ and put $\vec w=\vec u\times\vec v$. Then

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec v-\vec w),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec v+\vec w)
$$

is a Peirce basis of the pair $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u)$.

**Proof.** Apply the criterion with $\tilde A=i\vec v$ and $\tilde B=-\vec w$. Then $\tilde A^{2}=i^{2}\vec v^{2}=e_t$ and $\tilde B^{2}=\vec w^{2}=-e_t$; the pair $\vec v,\vec w$ is orthonormal, so $\{\tilde A,\tilde B\}=-i\{\vec v,\vec w\}=0$; and

$$
\tilde A\tilde B-\tilde B\tilde A=-i(\vec v\vec w-\vec w\vec v)=-2i(\vec v\times\vec w)=-2i\vec u=-2\tilde{Ζ},
$$

because orthogonal pure vectors satisfy $\vec v\vec w=-\vec w\vec v=\vec v\times\vec w$ and $\vec v\times\vec w=\vec u$ by the definition of $\vec w$. The four hypotheses hold and the criterion gives the basis.

**The construction uses the transverse plane twice.** Left multiplication by $i\vec u$ is a complex structure on the real plane orthogonal to $\vec u$; the cross product with $\vec u$ is the quarter turn of the same plane. The two mixed units are the two isotropic lines spanned by $i\vec v-\vec w$ and $i\vec v+\vec w$ in the complexified plane, and the only choice is the pair, that is a point of the circle of unit vectors orthogonal to $\vec u$.

**The axis basis is this basis at $\mu=-i$.** *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*The Basis at an Axis*, writes the basis at the same root as $\tfrac12(\vec u_{\mathrm r,2}+i\vec u_{\mathrm r,3})$ and $\tfrac12(-\vec u_{\mathrm r,2}+i\vec u_{\mathrm r,3})$ over an orthonormal pair $\vec u_{\mathrm r,2},\vec u_{\mathrm r,3}$ in the transverse plane. With $\vec u_{\mathrm r,2}=\vec v$ and $\vec u_{\mathrm r,3}=\vec w$ the two bases differ by the frame parameter,

$$
\vec\Pi_{\mathrm{nil},+-}=i\cdot\tfrac12(\vec v+i\vec w),\qquad
\vec\Pi_{\mathrm{nil},-+}=-i\cdot\tfrac12(-\vec v+i\vec w),
$$

which is the replacement $\vec\Pi_{\mathrm{nil},+-}\mapsto\mu\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}\mapsto\mu^{-1}\vec\Pi_{\mathrm{nil},-+}$ of §*The Frame at a Root* at $\mu=-i$. The two conventions are one basis read in two frames, and the identity is exact.

## The Basis at a Non-Hermitian Root

**Theorem.** Let $\tilde{Ζ}$ be a non-Hermitian root, written in the hyperbolic normal form $\tilde{Ζ}=\sinh t\,\vec e_3+i\cosh t\,\vec e_2$ over its normal frame, and put

$$
\tilde A=i\vec e_1,\qquad \tilde B=\cosh t\,\vec e_3+i\sinh t\,\vec e_2 .
$$

Then

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\tilde A+\tilde B),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(\tilde A-\tilde B)
$$

is a Peirce basis of the pair $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde{Ζ})$.

**Proof.** Apply the criterion. First $\tilde A^{2}=i^{2}\vec e_1^{2}=e_t$ and

$$
\tilde B^{2}=\cosh^{2}t\,\vec e_3^{2}+\sinh^{2}t\,(i\vec e_2)^{2}+i\cosh t\sinh t\,(\vec e_3\vec e_2+\vec e_2\vec e_3)=-\cosh^{2}t+\sinh^{2}t=-e_t,
$$

the cross term vanishing because distinct frame vectors anticommute. Second, $\{\tilde A,\tilde B\}=i\cosh t\{\vec e_1,\vec e_3\}+i\cdot i\sinh t\{\vec e_1,\vec e_2\}=0$. Third,

$$
\tilde A\tilde B=i\cosh t\,\vec e_1\vec e_3+i\cdot i\sinh t\,\vec e_1\vec e_2=-i\cosh t\,\vec e_2-\sinh t\,\vec e_3,
$$

because $\vec e_1\vec e_3=-\vec e_2$ and $\vec e_1\vec e_2=\vec e_3$; hence $\tilde A\tilde B-\tilde B\tilde A=2\tilde A\tilde B=-2(\sinh t\,\vec e_3+i\cosh t\,\vec e_2)=-2\tilde{Ζ}$. The four hypotheses hold and the criterion gives the basis.

**The form in the coefficients.** With $r=\lvert\vec\zeta\rvert=\sinh t$, $s=\lvert\vec\zeta'\rvert=\cosh t$, $\vec e_3=\vec\zeta/r$, $\vec e_2=\vec\zeta'/s$ and $\vec e_1=\vec e_2\times\vec e_3$, the two elements are

$$
\vec\Pi_{\mathrm{nil},+-}=\frac12\Bigl[\,i\,\frac{\vec\zeta'\times\vec\zeta}{rs}+s\,\frac{\vec\zeta}{r}+i\,r\,\frac{\vec\zeta'}{s}\Bigr],
$$

and $\vec\Pi_{\mathrm{nil},-+}$ is the same bracket with the signs of the second and third terms reversed. No frame is chosen in this display: the three vectors are the coefficients of the root divided by their lengths.

**The two forms are not the same form.** The root carries $\sinh t$ on $\vec e_3$ and $\cosh t$ on $\vec e_2$, while $\tilde B$ carries $\cosh t$ on $\vec e_3$ and $\sinh t$ on $\vec e_2$. The two placements are exchanged and are not interchangeable: the root squares to $+e_t$ and $\tilde B$ to $-e_t$, and swapping either assignment leaves a residual of $2$ in the identity it is meant to satisfy. The pair $\tilde A,\tilde B$ is not symmetric in the two frame vectors, and a form that treats them symmetrically satisfies the first three hypotheses and fails the fourth.

## The Transport

**Proposition.** Put $\tilde w=\cosh\tfrac t2-i\sinh\tfrac t2\,\vec e_1$, an element with $\langle\tilde w\rangle_{\natural}=1$ and inverse $\tilde w^{\natural}=\cosh\tfrac t2+i\sinh\tfrac t2\,\vec e_1$. Conjugation by $\tilde w$ carries

$$
\vec e_3\longmapsto\tilde B,\qquad i\vec e_2\longmapsto\tilde{Ζ},\qquad i\vec e_1\longmapsto i\vec e_1,
$$

so it carries the root $i\vec e_2$ to $\tilde{Ζ}$, the pair of $i\vec e_2$ to the pair of $\tilde{Ζ}$, and the axis basis of §*The Basis at a Purely Imaginary Root* at $i\vec e_2$ to the normal-frame basis of §*The Basis at a Non-Hermitian Root*, with no frame parameter.

**Proof.** The first two conjugations are computed from $\tilde w\vec e_3\tilde w^{-1}$, with $\tilde w^{-1}=\tilde w^{\natural}$ because $\langle\tilde w\rangle_{\natural}=1$: expanding $\tilde w\vec e_3\tilde w^{\natural}=(\cosh\tfrac t2-i\sinh\tfrac t2\vec e_1)\vec e_3(\cosh\tfrac t2+i\sinh\tfrac t2\vec e_1)$ and using $\vec e_1\vec e_3=-\vec e_2$, $\vec e_2\vec e_1=-\vec e_3$, gives $\cosh t\,\vec e_3+i\sinh t\,\vec e_2=\tilde B$; multiplying by $i$ gives $\tilde{Ζ}$; and the third is immediate because $\tilde w$ and $\vec e_1$ commute. Since conjugation by an invertible element is an algebra automorphism, it carries idempotents to idempotents, corners to corners and a basis of one family to a basis of the image family. At $i\vec e_2$ the axis basis is $\tfrac12(\vec e_3+i\vec e_1)$ and $\tfrac12(-\vec e_3+i\vec e_1)$, and its image is $\tfrac12(\tilde B+i\vec e_1)$ and $\tfrac12(-\tilde B+i\vec e_1)$, which is the normal-frame basis of §*The Basis at a Non-Hermitian Root*.

**The transport element is not unitary.** $\tilde w$ is Hermitian, $\tilde w^{*}=\tilde w$, and $\langle\tilde w\rangle_{\natural}=1$; its star norm is $\langle\tilde w\rangle_{*}=\cosh^{2}\tfrac t2+\sinh^{2}\tfrac t2>1$ for $t>0$, so $\tilde w$ is not in $\mathrm{U}(\mathbb{B})$ and is not the rotor of *The Special Decomposition of a Biquaternion under a Peirce Basis*, Lemma A, which is unitary. The word *unit* here is the algebraic one, an element of quaternionic norm one, and the distinction matters at the only place the element is used: conjugation by a unitary preserves the star norm $\langle\cdot\rangle_{*}$, and conjugation by $\tilde w$ does not. Under $\mathsf M_2$ its image has trace $2\cosh\tfrac t2$ and determinant $1$, so its eigenvalues are $e^{\pm t/2}$: it is a hyperbolic element of $SL_2(\mathbb{C})$, and the transport is a boost of the basis, not a rotation.

**The reading.** A non-Hermitian root is the complexified rotation of its purely imaginary shadow, and the basis travels with the root. The second closed form is therefore not a second construction: it is the first one conjugated, and the invariance of the corner structure under an algebra automorphism is what makes the transport well defined.

## The Frame at a Root

**Proposition (the freedom at a root).** Every Peirce basis of the pair of a non-trivial root is obtained from either form above by

$$
\vec\Pi_{\mathrm{nil},+-}\longmapsto\mu\,\vec\Pi_{\mathrm{nil},+-},\qquad
\vec\Pi_{\mathrm{nil},-+}\longmapsto\mu^{-1}\vec\Pi_{\mathrm{nil},-+},\qquad \mu\in\mathbb{C}^{\times},
$$

with the idempotents unchanged.

**Proof.** This is the frame group of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*The Indefinite Form*, read at a family that comes from a root: each mixed element of a basis is a nonzero multiple of the corresponding element of another, say $c_{+}$ and $c_{-}$, and the product normalization $c_{+}c_{-}=1$ writes $c_{+}=\mu$ and $c_{-}=\mu^{-1}$.

**The representative and the residual freedom.**

| Family | Representative | Remaining freedom | Parameters |
|---|---|---|---|
| Trivial | none | — | — |
| Purely imaginary | $\tfrac12(i\vec v-\vec w)$, $\tfrac12(i\vec v+\vec w)$ | the unit vector $\vec v$ in the transverse circle; the axis basis is $\mu=-i$ | two for the axis, one for the phase |
| Non-Hermitian | $\tfrac12(i\vec e_1+\tilde B)$, $\tfrac12(i\vec e_1-\tilde B)$ | none: the frame is read off the root and fixes $\mu=1$ | four for the root |

**The non-Hermitian representative is canonical and the purely imaginary one is not.** At a non-Hermitian root the frame $\vec e_1,\vec e_2,\vec e_3$ is determined by the two coefficients, so the form fixes $\mu=1$ and the basis is canonical. At a purely imaginary root the transverse pair $(\vec v,\vec w)$ is a point of the circle, and the replacement $\vec v\mapsto\cos\theta\,\vec v+\sin\theta\,\vec w$ rotates the pair and multiplies $\vec\Pi_{\mathrm{nil},+-}$ by $e^{-i\theta}$ and $\vec\Pi_{\mathrm{nil},-+}$ by $e^{i\theta}$: the circle of choices is exactly the unimodular part $\lvert\mu\rvert=1$ of the frame group. The two statements are one statement about the stabilizer, which is trivial at the non-Hermitian root and the circle at the purely imaginary one.

**The count agrees with the ladder.** The purely imaginary count is the three of the ladder of §*The Ladder of Uniqueness* of the basis article — the axis two and the phase one — read at a root instead of at an axis; a non-Hermitian root carries a fourth parameter, the rapidity, and its basis carries none, so the ladder closes at the top rung.

## The Matrix Reading of the Peirce Pair

**Under $\mathsf M_2$ the pair is a projection and its complement.** With $\mathsf M_2(\tilde Q)=Q_t\mathrm I_2-i(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3)$ the idempotents $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ go to a rank-one projection and its complement, and the two mixed units go to the two elementary matrices of a diagonalisation. The lemma's pair $\tilde A,\tilde B$ is the pair whose sum and difference are those elementary matrices, and the two closed forms are two choices of that pair.

**The two forms are two diagonalisations.** At a purely imaginary root the matrices are a complex reflection $A$ with $A^{2}=I_2$, $\operatorname{tr}A=0$ and $\det A=-1$, and the Hermitian form diagonalises it by a unitary of $U(2)$. At a non-Hermitian root the same reflection is diagonalised by the image of $\tilde w$, which is a hyperbolic element of $SL_2(\mathbb{C})$ rather than a unitary. The reflection is the same in the two cases, because a root of $+1$ is a complex reflection whenever it is not central; the difference is the conjugating element, unitary on one side of the root set and hyperbolic on the other. The reading of the root itself, with the eigenvalues and the determinant, is §*The Matrix Reading* of *The Square Roots of a Complex Scalar in the Biquaternion Algebra* (case $q=+1$), and *The Two Idempotents of a Root of One*.

## Worked Examples

This section computes the Peirce basis of eleven roots of $+1$ and checks the result. Six roots are purely imaginary and five are non-Hermitian, and for each the two mixed units are written in full and the twenty-two conditions of §*The Checks* are evaluated. The two closed forms are §*The Basis at a Purely Imaginary Root* and §*The Basis at a Non-Hermitian Root* above.

### The Two Closed Forms

**At a purely imaginary root.** For $\tilde{Ζ}=i\vec u$ with $\vec u$ a real unit vector, choose a real unit vector $\vec v$ orthogonal to $\vec u$ and put $\vec w=\vec u\times\vec v$. Then

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec v-\vec w),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec v+\vec w).
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec v-\vec w),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec v+\vec w).
$$

**At a non-Hermitian root.** For $\tilde{Ζ}=\vec\zeta+i\vec\zeta'$ with $\vec\zeta\ne0$ and the two real conditions, put $r=\lvert\vec\zeta\rvert$, $s=\lvert\vec\zeta'\rvert$, $\vec e_3=\vec\zeta/r$, $\vec e_2=\vec\zeta'/s$, $\vec e_1=\vec e_2\times\vec e_3$, and $\tilde B=\cosh t\,\vec e_3+i\sinh t\,\vec e_2$ with $t=\operatorname{arsinh}r$. Then

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde{Ζ}),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_1+\tilde B),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_1-\tilde B).
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde{Ζ}),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_1+\tilde B),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_1-\tilde B).
$$

**The convention that is easy to lose.** The root carries $\sinh t$ on $\vec e_3$ and $\cosh t$ on $\vec e_2$; $\tilde B$ carries them the other way, $\cosh t$ on $\vec e_3$ and $\sinh t$ on $\vec e_2$. Both assignments are used below and they are not interchangeable: a root squares to $+e_t$ and $\tilde B$ to $-e_t$, and exchanging the two leaves a residual of $2$.

### The Checks

**The twenty-two conditions.** For each root the four elements $\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--}$ are tested on the following list. The first eighteen are residual identities, written as differences that must vanish; the last four are the non-vanishing of the four basis elements.

| # | Condition |
|---|---|
| 1 | $\tilde{Ζ}^{2}-e_t$ |
| 2, 3 | $\tilde\Pi_{\mathrm{id},++}^{2}-\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{2}-\tilde\Pi_{\mathrm{id},--}$ |
| 4, 5 | $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}$ |
| 6 | $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}-e_t$ |
| 7, 8 | $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}-\tilde\Pi_{\mathrm{id},++}$, $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}-\tilde\Pi_{\mathrm{id},--}$ |
| 9, 10 | $\vec\Pi_{\mathrm{nil},+-}^{2}$, $\vec\Pi_{\mathrm{nil},-+}^{2}$ |
| 11–14 | $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},+-}-\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},--}-\vec\Pi_{\mathrm{nil},+-}$, $\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},-+}-\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}-\vec\Pi_{\mathrm{nil},-+}$ |
| 15–18 | $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},--}$ |
| 19–22 | $\lvert\tilde\Pi_{\mathrm{id},++}\rvert$, $\lvert\vec\Pi_{\mathrm{nil},+-}\rvert$, $\lvert\vec\Pi_{\mathrm{nil},-+}\rvert$, $\lvert\tilde\Pi_{\mathrm{id},--}\rvert$ are nonzero |

**The arithmetic and the threshold.** All arithmetic is double-precision complex, on the four coefficients $Q_t,Q_x,Q_y,Q_z$ with $\vec e_x\vec e_y=\vec e_z$. A residual below $10^{-10}$ counts as zero; the numbers reported are the largest coefficient of the residual, in absolute value, and not a norm.

### Six Purely Imaginary Roots

Each row gives the root, the transverse unit vector $\vec v$ used, and $\vec w=\vec u\times\vec v$.

| $\tilde{Ζ}$ | $\vec v$ | $\vec w$ |
|---|---|---|
| $i\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
| $i\vec e_y$ | $\vec e_z$ | $\vec e_x$ |
| $i\vec e_z$ | $\vec e_x$ | $\vec e_y$ |
| $\frac{i}{\sqrt2}(\vec e_x+\vec e_y)$ | $\frac{1}{\sqrt2}(\vec e_x-\vec e_y)$ | $-\vec e_z$ |
| $\frac{i}{\sqrt3}(\vec e_x+\vec e_y+\vec e_z)$ | $\frac{1}{\sqrt2}(\vec e_x-\vec e_y)$ | $\frac{1}{\sqrt6}(\vec e_x+\vec e_y-2\vec e_z)$ |
| $\frac{i}{3}(\vec e_x+2\vec e_y+2\vec e_z)$ | $\frac{1}{\sqrt5}(2\vec e_x-\vec e_y)$ | $\frac{1}{3\sqrt5}(2\vec e_x+4\vec e_y-5\vec e_z)$ |

**The last two rows are the interesting ones.** For the fifth root the transverse plane is not spanned by coordinate vectors, and for the sixth the transverse pair is rational over $\sqrt5$ while the normalization is over $3\sqrt5$; the two choices are the ones that keep the entries short, and neither is canonical. The first three rows are the three axes, each read with the transverse pair of the two coordinate directions it does not use.

### Five Non-Hermitian Roots

The columns are the root, the normal frame $\vec e_3,\vec e_2,\vec e_1$, and the two numbers $r=\sinh t$, $s=\cosh t$.

| $\tilde{Ζ}$ | $\vec e_3$ | $\vec e_2$ | $\vec e_1$ | $r$ | $s$ |
|---|---|---|---|---|---|
| $\vec e_x+i\sqrt2\,\vec e_y$ | $\vec e_x$ | $\vec e_y$ | $-\vec e_z$ | $1$ | $\sqrt2$ |
| $2\vec e_z+i\sqrt5\,\vec e_x$ | $\vec e_z$ | $\vec e_x$ | $-\vec e_y$ | $2$ | $\sqrt5$ |
| $\vec e_x+\vec e_y+\frac{i\sqrt3}{\sqrt2}(\vec e_x-\vec e_y)$ | $\frac{1}{\sqrt2}(\vec e_x+\vec e_y)$ | $\frac{1}{\sqrt2}(\vec e_x-\vec e_y)$ | $\vec e_z$ | $\sqrt2$ | $\sqrt3$ |
| $3\vec e_x+i\sqrt{10}\,\vec e_y$ | $\vec e_x$ | $\vec e_y$ | $-\vec e_z$ | $3$ | $\sqrt{10}$ |
| $\frac{3}{\sqrt2}(\vec e_x+\vec e_y)+i\sqrt{10}\,\vec e_z$ | $\frac{1}{\sqrt2}(\vec e_x+\vec e_y)$ | $\vec e_z$ | $\frac{1}{\sqrt2}(\vec e_y-\vec e_x)$ | $3$ | $\sqrt{10}$ |

**Each root satisfies the two real conditions, read on the columns.** The first condition is $s^{2}-r^{2}=1$, which the last two columns show; the second is $\vec\zeta\cdot\vec\zeta'=rs\,\vec e_3\cdot\vec e_2=0$, which holds because the frame is orthonormal. The frame is right-handed by construction, $\vec e_1=\vec e_2\times\vec e_3$, and the sign of $\vec e_1$ in each row is the one the cross product gives: for an axis-aligned root with $\vec e_3=\vec e_x$ and $\vec e_2=\vec e_y$ it is $-\vec e_z$, not $+\vec e_z$.

### Their Peirce Data

The two mixed units of the eleven roots, computed from the two closed forms. In each row $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$.

| $\tilde{Ζ}$ | $\vec\Pi_{\mathrm{nil},+-}$ | $\vec\Pi_{\mathrm{nil},-+}$ |
|---|---|---|
| $i\vec e_x$ | $\tfrac12(i\vec e_y-\vec e_z)$ | $\tfrac12(i\vec e_y+\vec e_z)$ |
| $i\vec e_y$ | $\tfrac12(i\vec e_z-\vec e_x)$ | $\tfrac12(i\vec e_z+\vec e_x)$ |
| $i\vec e_z$ | $\tfrac12(i\vec e_x-\vec e_y)$ | $\tfrac12(i\vec e_x+\vec e_y)$ |
| $\frac{i}{\sqrt2}(\vec e_x+\vec e_y)$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_x-\vec e_y)+\vec e_z\bigr]$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_x-\vec e_y)-\vec e_z\bigr]$ |
| $\frac{i}{\sqrt3}(\vec e_x+\vec e_y+\vec e_z)$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_x-\vec e_y)-\frac{1}{\sqrt6}(\vec e_x+\vec e_y-2\vec e_z)\bigr]$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_x-\vec e_y)+\frac{1}{\sqrt6}(\vec e_x+\vec e_y-2\vec e_z)\bigr]$ |
| $\frac{i}{3}(\vec e_x+2\vec e_y+2\vec e_z)$ | $\tfrac12\bigl[\frac{i}{\sqrt5}(2\vec e_x-\vec e_y)-\frac{1}{3\sqrt5}(2\vec e_x+4\vec e_y-5\vec e_z)\bigr]$ | $\tfrac12\bigl[\frac{i}{\sqrt5}(2\vec e_x-\vec e_y)+\frac{1}{3\sqrt5}(2\vec e_x+4\vec e_y-5\vec e_z)\bigr]$ |
| $\vec e_x+i\sqrt2\,\vec e_y$ | $\tfrac12(\sqrt2\,\vec e_x+i\vec e_y-i\vec e_z)$ | $\tfrac12(-\sqrt2\,\vec e_x-i\vec e_y-i\vec e_z)$ |
| $2\vec e_z+i\sqrt5\,\vec e_x$ | $\tfrac12(2i\vec e_x-i\vec e_y+\sqrt5\,\vec e_z)$ | $\tfrac12(-2i\vec e_x-i\vec e_y-\sqrt5\,\vec e_z)$ |
| $\vec e_x+\vec e_y+\frac{i\sqrt3}{\sqrt2}(\vec e_x-\vec e_y)$ | $\tfrac12\bigl[i\vec e_z+\sqrt{\tfrac32}(\vec e_x+\vec e_y)+i(\vec e_x-\vec e_y)\bigr]$ | $\tfrac12\bigl[i\vec e_z-\sqrt{\tfrac32}(\vec e_x+\vec e_y)-i(\vec e_x-\vec e_y)\bigr]$ |
| $3\vec e_x+i\sqrt{10}\,\vec e_y$ | $\tfrac12(\sqrt{10}\,\vec e_x+3i\vec e_y-i\vec e_z)$ | $\tfrac12(-\sqrt{10}\,\vec e_x-3i\vec e_y-i\vec e_z)$ |
| $\frac{3}{\sqrt2}(\vec e_x+\vec e_y)+i\sqrt{10}\,\vec e_z$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_y-\vec e_x)+\sqrt5(\vec e_x+\vec e_y)+3i\vec e_z\bigr]$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_y-\vec e_x)-\sqrt5(\vec e_x+\vec e_y)-3i\vec e_z\bigr]$ |

**The first six rows are the axis form and the last five the normal-frame form.** In each of the last five rows the two units share the term $\tfrac12 i\vec e_1$ and differ in the sign of $\tfrac12\tilde B$, which is the content of $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\tilde A+\tilde B),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(\tilde A-\tilde B)$. The number of coordinate terms of $\tilde B$ is two in rows $7$, $8$ and $10$, where $\vec e_2$ and $\vec e_3$ are coordinate directions, and four in row $9$, where both are oblique. Row $11$ is between the two regimes: $\vec e_3$ is oblique and $\vec e_2$ is a coordinate direction, so $\tilde B$ has three coordinate terms.

### Three Roots in Full

**The elementary purely imaginary root.** For $\tilde{Ζ}=i\vec e_z$ the pair is $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ and the units are $\tfrac12(i\vec e_x-\vec e_y)$ and $\tfrac12(i\vec e_x+\vec e_y)$. Then

$$
(i\vec e_x-\vec e_y)(i\vec e_x+\vec e_y)=-\vec e_x^{2}+i\vec e_x\vec e_y-i\vec e_y\vec e_x-\vec e_y^{2}=e_t+i\vec e_z+i\vec e_z+e_t=2(e_t+i\vec e_z),
$$

so the product of the units is $2\tilde\Pi_{\mathrm{id},++}$ before the factor $\tfrac14$, and the product in the other order gives $2\tilde\Pi_{\mathrm{id},--}$. Each unit is nilpotent:

$$
(i\vec e_x\mp\vec e_y)^{2}=-\vec e_x^{2}\mp i(\vec e_x\vec e_y+\vec e_y\vec e_x)+\vec e_y^{2}=e_t-e_t=0,
$$

the cross term vanishing because distinct pure units anticommute. The four elements are the matrix units of the standard frame.

**The smallest non-Hermitian root.** For $\tilde{Ζ}=\vec e_x+i\sqrt2\,\vec e_y$ the normal frame is $\vec e_3=\vec e_x$, $\vec e_2=\vec e_y$, $\vec e_1=-\vec e_z$, with $t=\operatorname{arsinh}1$. The theorem gives $\tilde A=-i\vec e_z$ and $\tilde B=\sqrt2\,\vec e_x+i\vec e_y$, hence

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\sqrt2\,\vec e_x+i\vec e_y-i\vec e_z),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(-\sqrt2\,\vec e_x-i\vec e_y-i\vec e_z).
$$

The hypotheses are read on the two elements: $\tilde A^{2}=i^{2}\vec e_z^{2}=e_t$; $\tilde B^{2}=2\vec e_x^{2}+(i\vec e_y)^{2}=-2+1=-1$; and

$$
\tilde A\tilde B=(-i\vec e_z)(\sqrt2\,\vec e_x+i\vec e_y)=-i\sqrt2\,\vec e_y-\vec e_x,
$$

so $\tilde B\tilde A=i\sqrt2\,\vec e_y+\vec e_x=-\tilde A\tilde B$ and $\tilde A\tilde B-\tilde B\tilde A=-2\vec e_x-2i\sqrt2\,\vec e_y=-2\tilde{Ζ}$.

**A skew non-Hermitian root.** For $\tilde{Ζ}=\vec e_x+\vec e_y+\frac{i\sqrt3}{\sqrt2}(\vec e_x-\vec e_y)$ the frame is $\vec e_3=\frac{1}{\sqrt2}(\vec e_x+\vec e_y)$, $\vec e_2=\frac{1}{\sqrt2}(\vec e_x-\vec e_y)$, $\vec e_1=\vec e_z$, with $r=\sqrt2$ and $s=\sqrt3$. Here $\tilde A=i\vec e_z$ and $\tilde B=\sqrt{\tfrac32}(\vec e_x+\vec e_y)+i(\vec e_x-\vec e_y)$. The square is

$$
\tilde B^{2}=\tfrac32(\vec e_x+\vec e_y)^{2}-(\vec e_x-\vec e_y)^{2}=-3+2=-1,
$$

because each real combination has square $-2$ and the symmetrised cross term vanishes, and $\{\tilde A,\tilde B\}=0$ because $\tilde B$ is supported on $\vec e_x,\vec e_y$. The theorem gives

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12\bigl[i\vec e_z+\sqrt{\tfrac32}(\vec e_x+\vec e_y)+i(\vec e_x-\vec e_y)\bigr],
$$

with the two signs reversed in the partner. The root is neither axis-aligned nor purely imaginary, and the basis is still read off the coefficients.

### The Count

**The protocol.** Ninety-one roots were tested on the twenty-two conditions of §*The Checks*: the eleven explicit roots of this section, forty random purely imaginary roots and forty random non-Hermitian roots. The random roots were drawn from a generator seeded at $11$; the axis of a purely imaginary root was a standard normal triple normalized to unit length, the transverse vector a standard normal triple projected orthogonal to the axis and normalized, and a non-Hermitian root was built from a standard normal vector $\vec\zeta$, a standard normal vector projected orthogonal to it and normalized for $\vec e_2$, and $s=\sqrt{1+\lvert\vec\zeta\rvert^{2}}$.

**The result.** All pass, with a largest residual of $2.7\times10^{-15}$; the eleven explicit roots of §*Six Purely Imaginary Roots* and §*Five Non-Hermitian Roots* give $1.8\times10^{-15}$ on the same list. The three computations of §*Three Roots in Full* were re-evaluated from their coefficients in the same arithmetic and agree.

**Two roots are excluded, and their exclusion is the theorem.** The roots $\pm e_t$ have no basis: one idempotent vanishes, the mixed corners vanish, and conditions $19$–$22$ fail by construction, because two of the four elements are zero. They are not part of the protocol, and the failure is the statement of the proposition at the trivial roots, not an exception to it.

## Summary

A root of $+1$ carries the pair $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde{Ζ})$, and the pair is a complete orthogonal family of the algebra. At the two trivial roots $\pm e_t$ one idempotent of the pair vanishes, the two mixed corners built on it vanish, and no Peirce basis exists; the surviving diagonal corner is the whole algebra, which is the coarse-family failure of *The Peirce Basis in $n$ Dimensions*. At every other root the pair is nondegenerate, the corners are complex lines, and a basis exists.

The basis is produced by a criterion: two elements $\tilde A,\tilde B$ with $\tilde A^{2}=e_t$, $\tilde B^{2}=-e_t$, vanishing symmetrised product and commutator $-2\tilde{Ζ}$ give $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\tilde A+\tilde B),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(\tilde A-\tilde B)$. At a purely imaginary root $\tilde A=i\vec v$ and $\tilde B=-\vec w$ over a transverse orthonormal pair, and the basis is $\tfrac12(i\vec v\mp\vec w)$; at a non-Hermitian root $\tilde A=i\vec e_1$ and $\tilde B=\cosh t\,\vec e_3+i\sinh t\,\vec e_2$, and the basis is read off the coefficients as an explicit bracket. The two forms are one form under the transport $\tilde w=\cosh\tfrac t2-i\sinh\tfrac t2\vec e_1$, which conjugates the root $i\vec e_2$ to $\tilde{Ζ}$ and the axis basis to the normal-frame basis; $\tilde w$ has quaternionic norm one and is not unitary.

The basis is unique up to the frame group $\mathbb{C}^{\times}$. The non-Hermitian form fixes the frame at $\mu=1$ and is canonical; the purely imaginary form sweeps the unimodular sub-torsor $\lvert\mu\rvert=1$, and the axis basis of the basis article is the same basis at $\mu=-i$. Under $\mathsf M_2$ the pair is a rank-one projection and its complement, and the two forms are two diagonalisations of one complex reflection, unitary at a purely imaginary root and hyperbolic at a non-Hermitian one.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | The quaternion units, $\vec e_x\vec e_y=\vec e_z$ |
| $\tilde{Ζ}$ | A root of $+1$, $\tilde{Ζ}^{2}=e_t$ |
| $\vec\zeta,\vec\zeta'$ | The real vectors of a non-Hermitian root, $\tilde{Ζ}=\vec\zeta+i\vec\zeta'$ |
| $r,s$ | $r=\lvert\vec\zeta\rvert=\sinh t$, $s=\lvert\vec\zeta'\rvert=\cosh t$ |
| $\vec e_1,\vec e_2,\vec e_3$ | The normal frame, $\vec e_3=\vec\zeta/r$, $\vec e_2=\vec\zeta'/s$, $\vec e_1=\vec e_2\times\vec e_3$ |
| $\vec v,\vec w$ | A transverse orthonormal pair at a purely imaginary root, $\vec w=\vec u\times\vec v$ |
| $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde{Ζ})$ | The two idempotents of the root |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | The mixed units of a basis |
| $\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}$ | A Peirce line |
| $\tilde A,\tilde B$ | The two elements of the criterion |
| $\tilde w$ | The transport element, $\cosh\tfrac t2-i\sinh\tfrac t2\vec e_1$ |
| $\mu$ | The frame parameter, $\mathbb{C}^{\times}$ |
| $\langle\tilde Q\rangle_{\natural}$ | The quaternionic norm, $\tilde Q\tilde Q^{\natural}$ |

## Further Reading

- [The Square Roots of a Complex Scalar in the Biquaternion Algebra](the-square-roots-of-a-complex-scalar-in-the-biquaternion-algebra.html), §*The Case $q=+1$: Roots of One*, for the classification of the roots, the halving map, the hyperbolic normal form and the matrix reading of a root.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the definition of a basis, the existence theorem, the axis basis and the frame group.
- [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html), for the eigenbasis at the spectral root and the Jordan basis at a chosen adapted root.
- [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), for the Peirce basis at the spectral root $\vec{Ζ}=-i\vec Q/B$.
- [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), for the Peirce basis at a chosen adapted root.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the family, the four corners and the corner rule.
- [The Peirce Basis in $n$ Dimensions](the-peirce-basis-in-n-dimensions.html), for the coarse family that has no basis.
- [The Peirce Basis of the Split-Complex Algebra](the-peirce-basis-of-the-split-complex-algebra.html), for the other degenerate instance.
- [The Special Decomposition of a Biquaternion under a Peirce Basis](the-special-decomposition-of-a-biquaternion-under-a-peirce-basis.html), for the unitary rotor and the polar form at a purely imaginary root.
- [Biquaternion Versors and the Orthogonal Group](biquaternion-versors-and-the-orthogonal-group.html), for the rotor whose three parameters are the axis and the phase.
- [The Peirce Basis as a Morita Context of the Biquaternion Algebra](the-peirce-basis-as-a-morita-context-of-the-biquaternion-algebra.html), for the reduced-biquaternion diagonal, the two duo-complex carriers and their Morita-context gluing.
