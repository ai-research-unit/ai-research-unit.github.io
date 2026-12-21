# __The Polarized Module of the Biquaternion Algebra__

## Introduction

**The subject.** The carrier of the left action of $\mathbb{B}$ is four complex dimensional and splits into two planes in many ways and canonically in none; *The Unpolarized Module of the Biquaternion Algebra* established that, and this article makes one choice and reads what the choice yields. A **polarization** of the carrier is a pair of distinct points of its projective line, that is an unordered pair of complementary minimal left ideals. Once such a pair is named, the carrier is the direct sum of two submodules of dimension two, each carrying a copy of the simple module $S$, and every statement the corpus makes about a spinor, a Weyl component or a Peirce coordinate is written in this chart.

**What the choice buys.** The two halves are left ideals, they are minimal, and every minimal left ideal is one of their kind: $\mathbb{B}\tilde Q_{\mathrm{id}}$ for a primitive idempotent $\tilde Q_{\mathrm{id}}$. The algebra is their direct sum as a left module, and the whole family of minimal left ideals is a projective line, so the choice made here is one point of a family and not a structure of the algebra. Inside one half the Peirce family splits the space canonically into a diagonal line and a mixed line; a Peirce basis chooses a generator of the mixed line and gives the adapted coordinates; the frame group is the freedom that remains; the ladder is left multiplication by the mixed units; and the intrinsic data of a single spinor are the diagonal coefficient and the element of the mixed line.

**What the choice costs.** The choice is a point of a projective line, so a statement proved in it is a statement about the point until its invariance is shown, and a change of point destroys exactly the statements that are not invariant. The cost is paid once and stated here rather than in each section: the adapted bases, the coordinates and the frame group are chart data.

**What the choice does not buy.** The polarization is **not** a chirality. The two halves are both copies of $S$, so the pair is a **copy index**: it distinguishes the halves and does not distinguish their nature, and an automorphism of the module carries one pair of points into any other. The word chirality belongs to the conjugate pair, which is not a splitting of this carrier at all and is treated in *The Unpolarized Module of the Biquaternion Algebra*, §*The Conjugate Pair*. A reader who takes the Peirce pair for the two graded halves counts a choice of basis as a structure of the algebra, which is the error the three-article arrangement is meant to prevent.

**Boundaries.** The regular module, its left and right actions, its two-sided ideals and the embedding of the ideals among the subspaces are *The Regular Module in the Biquaternion Algebra*; the carrier with no point chosen, the projective line of all polarizations, the trace form and the conjugate pair are *The Unpolarized Module of the Biquaternion Algebra*; the one point that the Pauli display chooses silently, and the tensor notation it brings, are *The Pauli Module of the Biquaternion Algebra*; the classification of all modules is *The Category of Modules in the Biquaternion Algebra*. The family of idempotents and the four Peirce lines are *The Peirce Decomposition of the Biquaternion Algebra*; the choice of one element in each line is *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*; right multiplication as an operator is *Operator Chirality on the Biquaternion Algebra*.

**Conventions.** The algebra and the notation are those of *The Unpolarized Module of the Biquaternion Algebra*, §*Introduction*: $\mathbb{B}$ with basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$, the central $i$, and $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ the standard pair of a complete family. The word *spinor* is the name of an element of one of the two carriers and carries no physical claim.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article — the axis, the ordered completion, the oriented orthonormal basis and the Peirce basis — is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article defines its object for its own sake and needs no declared direction; the reader who wants the chain reads it there.

## The Two Minimal Left Ideals

**The two spinor spaces are left ideals, they are minimal, and the algebra is their direct sum as a left module.**

A **minimal left ideal** is a nonzero left ideal containing no nonzero proper left ideal.

The two spinor spaces $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and $S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ are left ideals, because $\mathbb{B}S_+=\mathbb{B}\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{B}\tilde\Pi_{\mathrm{id},++}=S_+,\quad \mathbb{B}S_-=\mathbb{B}\mathbb{B}\tilde\Pi_{\mathrm{id},--}=\mathbb{B}\tilde\Pi_{\mathrm{id},--}=S_-$. Their sum is direct by §*The Two Spinor Spaces* below, so

$$
\mathbb{B}=S_+\oplus S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{B}\tilde\Pi_{\mathrm{id},--}
$$

as a left module. Each summand has complex dimension two and real dimension four.

**Minimality.** Let $0\neq J\subseteq S_+$ be a left ideal. In the $M_2(\mathbb{C})$ model $S_+$ is the first column, and a nonzero element of the column has a nonzero entry. Left multiplication by a matrix unit selects that entry and produces $E_{11}$ or $E_{21}$, so the ideal generated by the element is the whole column. Hence $J=S_+$, and $S_+$ is minimal. The same argument with the second column gives $S_-$.

The minimality is the primitive character of the pair. A nonzero idempotent is primitive when it is not a sum of two nonzero orthogonal idempotents, and in a finite-dimensional semisimple algebra the left ideal generated by a primitive idempotent is minimal (*Primitive Idempotents and Minimal Left Ideals*, §*The division ring criterion*). The idempotents $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ are primitive by *The Square Roots of One and the Idempotents of the Biquaternion Algebra*, §*The Classification of the Idempotents*.

## All Minimal Left Ideals

**Every left ideal is a direct sum of minimal left ideals, every minimal left ideal is $\mathbb{B}\tilde Q_{\mathrm{id}}$ for a primitive idempotent $\tilde Q_{\mathrm{id}}$, and all are isomorphic.**

Over $\mathbb{C}$ the algebra $\mathbb{B}\cong M_2(\mathbb{C})$ is semisimple (*The Regular Module in the Biquaternion Algebra*, §*Artinian, Semisimple, and Length Two*), so every left ideal is a direct sum of minimal ones (*Simple and Semisimple Modules*, §*Semisimple Algebras and Wedderburn–Artin*).

Every minimal left ideal is of the form $\mathbb{B}\tilde Q_{\mathrm{id}}$ for a primitive idempotent $\tilde Q_{\mathrm{id}}$ (*Primitive Idempotents and Minimal Left Ideals*). The examples are $S_+$ and $S_-$ above.

All minimal left ideals are isomorphic as left $\mathbb{B}$-modules. A general one is $\mathbb{B}\tilde Q_{\mathrm{id}}$ with $\tilde Q_{\mathrm{id}}$ a primitive idempotent, and $\tilde Q_{\mathrm{id}}$ is the image of $\tilde\Pi_{\mathrm{id},++}$ under an inner automorphism of $\mathbb{B}$ (*The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*Systems of Matrix Units*), which carries $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ to $\mathbb{B}\tilde Q_{\mathrm{id}}$. There is therefore one isomorphism class of simple left modules and, dually, one of simple right modules.

Being nonzero proper one-sided ideals, none is two-sided; this is the abundance of one-sided ideals that the simplicity of *The Regular Module in the Biquaternion Algebra*, §*The Two-Sided Ideals* permits.

## The Simple Module

**The simple module is $\mathbb{C}^2$, the central imaginary acts on it as the scalar $i$, and its endomorphisms are the complex scalars.**

With the basis $\mathcal{C}_+=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-})$ the left module $S_+$ is $\mathbb{C}^2$ and the central element $i$ acts as the scalar $i$:

$$
i\,(\alpha\tilde\Pi_{\mathrm{id},++}+\beta\vec\Pi_{\mathrm{nil},+-})=(i\alpha)\tilde\Pi_{\mathrm{id},++}+(i\beta)\vec\Pi_{\mathrm{nil},+-} .
$$

So the simple module underlying each minimal left ideal is the standard two-dimensional one, with $i$ acting by the identity matrix.

By Schur's lemma the endomorphisms of the simple module are the scalars, $\operatorname{End}_{\mathbb{B}}(S_+)=\mathbb{C}$ (*Simple and Semisimple Modules*, §*Schur's lemma*). The general classification of the modules, the multiplicity and the Morita equivalence are *The Category of Modules in the Biquaternion Algebra*.

## The Two Spinor Spaces

**Definition.** The two **spinor spaces** of the family are

$$
S_{+}=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\qquad S_{-}=\mathbb{B}\tilde\Pi_{\mathrm{id},--}.
$$

They are the two Peirce columns of the family: $S_{+}=\mathbb{B}_{++}\oplus\mathbb{B}_{-+}$ and $S_{-}=\mathbb{B}_{+-}\oplus\mathbb{B}_{--}$.

**Proposition.** $\mathbb{B}=S_{+}\oplus S_{-}$.

**Proof.** Every $\tilde Q\in\mathbb{B}$ is

$$
\tilde Q=\tilde Q(\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})=\tilde Q\tilde\Pi_{\mathrm{id},++}+\tilde Q\tilde\Pi_{\mathrm{id},--}\in S_{+}+S_{-}.
$$

If $\zeta\in S_{+}\cap S_{-}$, then $\zeta=\eta_{+}\tilde\Pi_{\mathrm{id},++}=\eta_{-}\tilde\Pi_{\mathrm{id},--}$; multiplying on the right by $\tilde\Pi_{\mathrm{id},++}$ gives $\zeta=\eta_{+}\tilde\Pi_{\mathrm{id},++}=\eta_{-}\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$. So the sum is direct.

**The left action.** Left multiplication by any $\tilde Q\in\mathbb{B}$ preserves each $S_{\pm}$, because $\tilde Q(\zeta\tilde\Pi_{\mathrm{id},++})=(\tilde Q\zeta)\tilde\Pi_{\mathrm{id},++},\quad \tilde Q(\zeta\tilde\Pi_{\mathrm{id},--})=(\tilde Q\zeta)\tilde\Pi_{\mathrm{id},--}$. This is the action of the algebra on the spinor spaces. It is the algebra product.

## The Minimal Left Ideals and the Hermitian Sector

**The two spaces are not nested, and each meets the Hermitian half in one real dimension.** Both $S_{\pm}$ and $\mathbb{B}_{\Psi}$ have real dimension four, and

$$
S_{+}\cap\mathbb{B}_{\Psi}=\mathbb{R}\,\tilde\Pi_{\mathrm{id},++},\qquad
S_{+}\cap\mathbb{B}_{\Phi}=\mathbb{R}\,i\tilde\Pi_{\mathrm{id},++},
,\qquad 
S_{-}\cap\mathbb{B}_{\Psi}=\mathbb{R}\,\tilde\Pi_{\mathrm{id},--},\qquad
S_{-}\cap\mathbb{B}_{\Phi}=\mathbb{R}\,i\tilde\Pi_{\mathrm{id},--},
$$

so the projector itself is the whole Hermitian part of its own spinor space, and the anti-Hermitian part is its $i$-multiple — the same line, moved across the split by the central $i$.

**Proof.** An element of $S_{+}$ is $X=\alpha\tilde\Pi_{\mathrm{id},++}+\beta\vec\Pi_{\mathrm{nil},-+}$ with $\alpha,\beta\in\mathbb{C}$. Its star is $X^{*}=\bar\alpha\tilde\Pi_{\mathrm{id},++}+\bar\beta\vec\Pi_{\mathrm{nil},+-}$, since the star fixes the projector and exchanges the two mixed units. The three elements $\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ are independent, so $X^{*}=X$ forces $\beta=0$ and $\bar\alpha=\alpha$, and $X^{*}=-X$ forces $\beta=0$ and $\bar\alpha=-\alpha$. The same argument with the signs exchanged gives $S_{-}$.

**The consequence for the reading of the algebra.** $\mathbb{B}_{\Psi}$ holds the observables and the generators of the spinor spaces, and the spinor spaces themselves straddle both halves equally. The honest form of the statement is two-part: the idempotents that build $S_{\pm}$ are elements of $\mathbb{B}_{\Psi}$, and the spaces they build are not subspaces of it. Everything a measurement can be is Hermitian; everything a state vector is, is not.

## The Canonical Splitting

**Proposition.** The family splits each spinor space into a diagonal line and a mixed line:

$$
S_{+}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{B}_{-+},\qquad
S_{-}=\mathbb{B}_{+-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}.
$$

**Proof.** For $Ξ_{\mathrm{wfn},+}\in S_{+}$, insert $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_{t}$ on the left:

$$
Ξ_{\mathrm{wfn},+}=(\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})Ξ_{\mathrm{wfn},+}=\tilde\Pi_{\mathrm{id},++}Ξ_{\mathrm{wfn},+}+\tilde\Pi_{\mathrm{id},--}Ξ_{\mathrm{wfn},+}.
$$

The first term lies in $\mathbb{B}_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ and the second in $\mathbb{B}_{-+}$. The sum is direct because the two lines have different left indices. The proof for $S_{-}$ is the same with the signs exchanged.

**The intrinsic form of a spinor.** Every positive spinor has a unique form

$$
Ξ_{\mathrm{wfn},+}=a\tilde\Pi_{\mathrm{id},++}+\nu_{+},\qquad a\in\mathbb{C},\quad \nu_{+}\in\mathbb{B}_{-+},
$$

and every negative spinor has a unique form

$$
Ξ_{\mathrm{wfn},-}=\nu_{-}+d\tilde\Pi_{\mathrm{id},--},\qquad \nu_{-}\in\mathbb{B}_{+-},\quad d\in\mathbb{C}.
$$

The coefficient $a$ is the scalar such that $\tilde\Pi_{\mathrm{id},++}Ξ_{\mathrm{wfn},+}=a\tilde\Pi_{\mathrm{id},++}$, and $\nu_{+}=Ξ_{\mathrm{wfn},+}-a\tilde\Pi_{\mathrm{id},++}$ is the nilpotent part. The coefficient $d$ is the scalar such that $\tilde\Pi_{\mathrm{id},--}Ξ_{\mathrm{wfn},-}=d\tilde\Pi_{\mathrm{id},--}$, and $\nu_{-}=Ξ_{\mathrm{wfn},-}-d\tilde\Pi_{\mathrm{id},--}$ is the nilpotent part. The coefficients and the elements $\nu_{\pm}$ are intrinsic; the coordinates of $\nu_{\pm}$ in a chosen mixed line are not.

**The adapted bases.** A Peirce basis $\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--}$ gives the bases

$$
(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})\ \text{of}\ S_{+},\qquad
(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})\ \text{of}\ S_{-}.
$$

In these bases,

$$
Ξ_{\mathrm{wfn},+}=a\tilde\Pi_{\mathrm{id},++}+\digamma_{-+}\vec\Pi_{\mathrm{nil},-+},\qquad
Ξ_{\mathrm{wfn},-}=b\vec\Pi_{\mathrm{nil},+-}+d\tilde\Pi_{\mathrm{id},--}.
$$

The numbers $a,\digamma_{-+}$ and $b,d$ are the Peirce coordinates of the two spinors in the adapted basis. The basis is not canonical; the family is.

## The Ladder

**Proposition.** Let $\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},-+}$ be the mixed units of a Peirce basis. Left multiplication by $\vec\Pi_{\mathrm{nil},+-}$ maps $S_{+}$ onto $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ and annihilates $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$; left multiplication by $\vec\Pi_{\mathrm{nil},-+}$ maps $S_{+}$ onto $\mathbb{B}_{-+}$ and annihilates $\mathbb{B}_{-+}$. On coordinates,

$$
\vec\Pi_{\mathrm{nil},+-}Ξ_{\mathrm{wfn},+}=\vec\Pi_{\mathrm{nil},+-}(a\tilde\Pi_{\mathrm{id},++}+\digamma_{-+}\vec\Pi_{\mathrm{nil},-+})=\digamma_{-+}\tilde\Pi_{\mathrm{id},++},
$$

$$
\vec\Pi_{\mathrm{nil},-+}Ξ_{\mathrm{wfn},+}=\vec\Pi_{\mathrm{nil},-+}(a\tilde\Pi_{\mathrm{id},++}+\digamma_{-+}\vec\Pi_{\mathrm{nil},-+})=a\vec\Pi_{\mathrm{nil},-+}.
$$

**Proof.** The corner rule gives $\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},++}=0$, $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$, $\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}=\vec\Pi_{\mathrm{nil},-+}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},-+}=0$. The two displayed formulas follow.

**The composites are the projections.** Using the products of the basis,

$$
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}.
$$

Therefore left multiplication by $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$ is the projection of $S_{+}$ onto $\mathbb{B}_{-+}$, and left multiplication by $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}$ is the projection of $S_{+}$ onto $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$. Each composite is idempotent; neither is the identity on $S_{+}$. The two maps are the two steps of the ladder.

**The normalization is the frame group.** Without the product normalization, the two maps are defined only up to reciprocal scale: if $\vec\Pi_{\mathrm{nil},+-}$ is replaced by $\lambda\vec\Pi_{\mathrm{nil},+-}$, the first map is multiplied by $\lambda$ and the second by $\lambda^{-1}$. The ladder is therefore canonical on the family and frame dependent on the basis, as it must be.

## The Indefinite Form

**The action on coordinates.** Under the basis change of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*,

$$
\vec Q_{\mathrm{nil}}'{}_{+}=t^{-1}\vec\Pi_{\mathrm{nil},+-},\qquad
\vec Q_{\mathrm{nil}}'{}_{-}=t\vec\Pi_{\mathrm{nil},-+},\qquad t\in\mathbb{C}^{\times},
$$

the coordinates transform by

$$
a'=a,\qquad \digamma_{-+}'=t^{-1}\digamma_{-+},\qquad b'=tb,\qquad d'=d.
$$

The diagonal coefficients are frame invariant; the mixed coefficients carry the reciprocal factors. The spinor element is unchanged; only its coordinates change.

**The frame group is not a symmetry of the spinor.** The frame group is a change of basis of the same family. It does not move the spinor in the algebra; it moves the coordinate description. A statement about a spinor is frame covariant when it is independent of $t$.

**The Hermitian frame group.** If the family and the basis are Hermitian, $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$ and $\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},+-}^{*}$, then the allowed frame group is $|t|=1$. The Hermitian norm of a positive spinor is

$$
\mathrm{Sc}(Ξ_{\mathrm{wfn},+}Ξ_{\mathrm{wfn},+}^{*})
=\frac12\bigl(|a|^{2}+|\digamma_{-+}|^{2}\bigr),
$$

and the norm of a negative spinor is

$$
\mathrm{Sc}(Ξ_{\mathrm{wfn},-}Ξ_{\mathrm{wfn},-}^{*})
=\frac12\bigl(|b|^{2}+|d|^{2}\bigr).
$$

The formulas are invariant under the circle $|t|=1$. They are positive definite and vanish only at the zero spinor.

## The Invariants of a Single Spinor

**The intrinsic data.** Fix the family. The canonical splitting of §*The Canonical Splitting* gives, for a positive spinor,

$$
Ξ_{\mathrm{wfn},+}=a\tilde\Pi_{\mathrm{id},++}+\nu_{+},\qquad
a\in\mathbb{C},\quad \nu_{+}\in\mathbb{B}_{-+},
$$

with $a$ and $\nu_{+}$ intrinsic. The coordinate $\digamma_{-+}$ in a chosen basis is not intrinsic: $\nu_{+}=\digamma_{-+}\vec\Pi_{\mathrm{nil},-+}$ and $\digamma_{-+}$ is multiplied by $t^{-1}$ under the frame group.

**The invariant conditions.** The following conditions are independent of the basis:

- $a=0$: the spinor is a nilpotent, $Ξ_{\mathrm{wfn},+}=\nu_{+}$.
- $\nu_{+}=0$: the spinor is pure, $Ξ_{\mathrm{wfn},+}=a\tilde\Pi_{\mathrm{id},++}$.
- $a=0$ and $\nu_{+}=0$: the spinor is zero.
- $a\ne0$: the spinor has a nonzero diagonal part; the ratio $\digamma_{-+}/a$ is a coordinate on the mixed line and is not invariant, since it is multiplied by $t^{-1}$.

**What is not invariant.** The pair $(a,\digamma_{-+})$ is not invariant; only $a$ and the element $\nu_{+}$ are. The vanishing of $\digamma_{-+}$ is invariant, because $\digamma_{-+}=0$ exactly when $\nu_{+}=0$; the value of a nonzero $\digamma_{-+}$ is not. In the Hermitian frame group the norm $\frac12(|a|^{2}+|\digamma_{-+}|^{2})$ is invariant; it is not an invariant of the frame group $\mathbb{C}^{\times}$ without the Hermitian condition.

**The negative spinor.** The same statements hold for $Ξ_{\mathrm{wfn},-}=\nu_{-}+d\tilde\Pi_{\mathrm{id},--}$, with $d$ and $\nu_{-}$ intrinsic and $b$ frame dependent: $b'=tb$.

## The Peirce Index

**Right multiplication by the idempotents.** For $Ξ_{\mathrm{wfn},+}\in S_{+}$,

$$
Ξ_{\mathrm{wfn},+}\tilde\Pi_{\mathrm{id},++}=Ξ_{\mathrm{wfn},+},\qquad
Ξ_{\mathrm{wfn},+}\tilde\Pi_{\mathrm{id},--}=0.
$$

For $Ξ_{\mathrm{wfn},-}\in S_{-}$,

$$
Ξ_{\mathrm{wfn},-}\tilde\Pi_{\mathrm{id},--}=Ξ_{\mathrm{wfn},-},\qquad
Ξ_{\mathrm{wfn},-}\tilde\Pi_{\mathrm{id},++}=0.
$$

So $S_{+}$ is the image of right multiplication by $\tilde\Pi_{\mathrm{id},++}$ and the kernel of right multiplication by $\tilde\Pi_{\mathrm{id},--}$, and $S_{-}$ is the reverse.

**The index is the right index.** The two spinor spaces are the two values of the right Peirce index. The index is a label of the space, not the value of an operator: it is the idempotent that acts as the identity on the right. The diagonal coefficient $a$ or $d$ and the mixed coordinate $\digamma_{-+}$ or $b$ are read in that space.

## Right Multiplication

**Preservation of a spinor space.** Right multiplication by $\tilde Q\in\mathbb{B}$ sends $S_{+}$ into $S_{+}$ exactly when

$$
\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--}=0,
$$

which in the basis is $Q_{+-}=0$. It sends $S_{-}$ into $S_{-}$ exactly when $\tilde\Pi_{\mathrm{id},--}\tilde Q\tilde\Pi_{\mathrm{id},++}=0$, which is $Q_{-+}=0$.

**Proof.** For $\zeta=\eta\tilde\Pi_{\mathrm{id},++}\in S_{+}$, $\zeta\tilde Q=\eta\tilde\Pi_{\mathrm{id},++}\tilde Q$. This lies in $S_{+}$ exactly when $\tilde\Pi_{\mathrm{id},++}\tilde Q=\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},++}$, that is when $\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--}=0$. The basis expansion gives $\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--}=Q_{+-}\vec\Pi_{\mathrm{nil},+-}$, so the condition is $Q_{+-}=0$. The proof for $S_{-}$ is the same with the signs exchanged.

**The exchange by the mixed units.** Right multiplication by $\vec\Pi_{\mathrm{nil},+-}$ sends $S_{+}$ onto $S_{-}$ and kills $S_{-}$; right multiplication by $\vec\Pi_{\mathrm{nil},-+}$ sends $S_{-}$ onto $S_{+}$ and kills $S_{+}$:

$$
\zeta\in S_{+}\longmapsto\zeta\vec\Pi_{\mathrm{nil},+-}\in S_{-},\qquad
\eta\in S_{-}\longmapsto\eta\vec\Pi_{\mathrm{nil},-+}\in S_{+}.
$$

On the coordinates,

$$
(a\tilde\Pi_{\mathrm{id},++}+\digamma_{-+}\vec\Pi_{\mathrm{nil},-+})\vec\Pi_{\mathrm{nil},+-}=a\vec\Pi_{\mathrm{nil},+-}+\digamma_{-+}\tilde\Pi_{\mathrm{id},--},
$$

$$
(b\vec\Pi_{\mathrm{nil},+-}+d\tilde\Pi_{\mathrm{id},--})\vec\Pi_{\mathrm{nil},-+}=b\tilde\Pi_{\mathrm{id},++}+d\vec\Pi_{\mathrm{nil},-+}.
$$

Each map is an isomorphism of the two complex planes, and the two maps are inverse:

$$
(\zeta\vec\Pi_{\mathrm{nil},+-})\vec\Pi_{\mathrm{nil},-+}=\zeta\tilde\Pi_{\mathrm{id},++}=\zeta,\qquad
(\eta\vec\Pi_{\mathrm{nil},-+})\vec\Pi_{\mathrm{nil},+-}=\eta\tilde\Pi_{\mathrm{id},--}=\eta.
$$

Each map is square-zero, because the unit kills the space it maps onto:

$$
\zeta\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},+-}=0,\qquad
\eta\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},-+}=0.
$$

The exchange depends on the basis: under the frame group the first map is multiplied by $t^{-1}$ and the second by $t$.

**The star does not exchange the spaces.** If the family is Hermitian, then

$$
S_{+}^{*}=(\mathbb{B}\tilde\Pi_{\mathrm{id},++})^{*}=\tilde\Pi_{\mathrm{id},++}\mathbb{B},
$$

the right Peirce row of $\tilde\Pi_{\mathrm{id},++}$, not $S_{-}=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$. The two spaces are different subspaces: the row contains $\mathbb{B}_{++}\oplus\mathbb{B}_{+-}$ and $S_{-}$ contains $\mathbb{B}_{+-}\oplus\mathbb{B}_{--}$. They share the mixed line $\mathbb{B}_{+-}$ but are not equal. Chirality belongs to the left grouping, not to the involution.

**The row is the co-spinor space.** The row $\chi\in\tilde\Pi_{\mathrm{id},++}\mathbb{B}$ acts on the spinor $Ξ_{\mathrm{wfn}}\in S_{+}$ by the product $\chiΞ_{\mathrm{wfn}}$, which lands in $\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}$; the coefficient is a bilinear form with no conjugation, and it is the scalar part of the product in the other order. The products $Ξ_{\mathrm{wfn}}\chi$ in turn fill the null cone, and the two strata of the cone are the two positions of the line $[Ξ_{\mathrm{wfn}}]$ relative to the hyperplane $\ker\chi$. The factorization is developed in §*The Cone as a Spinor–Co-Spinor Product* below.

**Left multiplication preserves the second index.** By the corner rule in the other order, $\mathbb{B}_{uv}\mathbb{B}_{st}\subseteq\delta_{vs}\mathbb{B}_{ut}$, so a corner is carried into the two corners of its **column**,

$$
\tilde P_{uv}\,\tilde Q_{st}\in\delta_{vs}\,\mathbb{B}_{ut},
$$

and left multiplication by a general element, which carries all four corners, mixes them pairwise along the column and preserves none. In particular it preserves each $S_{\pm}$, as the proof of §*The Two Spinor Spaces* shows, so it cannot move an element from one spinor space to the other: the value-changing terms of any operator are its right multiplications. This is why the split of §*The Canonical Splitting* is read by right multiplication by the projectors and not by left multiplication by anything.

## The Cone as a Spinor–Co-Spinor Product

**The chart.** The reading uses the standard Peirce basis of the pair $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, that is the two mixed units

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac{1}{2}(i\vec e_x-\vec e_y),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac{1}{2}(i\vec e_x+\vec e_y),
$$

of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*. Both are nilpotent, each idempotent is the product of the two in one order, and every element has the unique expansion $\tilde Q=Q_{++}\tilde\Pi_{\mathrm{id},++}+Q_{+-}\vec\Pi_{\mathrm{nil},+-}+Q_{-+}\vec\Pi_{\mathrm{nil},-+}+Q_{--}\tilde\Pi_{\mathrm{id},--}$ in the **Peirce coordinates** $Q_{st}$.

**The two spaces.** Every point of the punctured cone is a product of two elements of a plane, one taken on the left and one on the right. The **spinor space** is the Peirce carrier $S_{+}=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$, with basis $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$. The **co-spinor space** is the row space

$$
S_{+}^{\vee}=\tilde\Pi_{\mathrm{id},++}\mathbb{B},
$$

with basis $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-})$ and the same complex dimension two. A spinor and a co-spinor are

$$
Ξ_{\mathrm{wfn}}=Ξ_{\mathrm{wfn},1}\tilde\Pi_{\mathrm{id},++}+Ξ_{\mathrm{wfn},2}\vec\Pi_{\mathrm{nil},-+},\qquad
\chi=\chi_{1}\tilde\Pi_{\mathrm{id},++}+\chi_{2}\vec\Pi_{\mathrm{nil},+-},
$$

with complex coefficients. The products needed below are $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},+-}=\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}=\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$, $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and the two vanishing products $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},++}=0$.

**Proposition (the cone is the product set).** The set $\{Ξ_{\mathrm{wfn}}\chi:Ξ_{\mathrm{wfn}}\in S_{+},\chi\in S_{+}^{\vee}\}$ is exactly the null cone $\mathcal N$.

*Proof.* Multiplying out, the Peirce coordinates of $Q=Ξ_{\mathrm{wfn}}\chi$ are

$$
Q_{++}=Ξ_{\mathrm{wfn},1}\chi_{1},\qquad Q_{+-}=Ξ_{\mathrm{wfn},1}\chi_{2},\qquad Q_{-+}=Ξ_{\mathrm{wfn},2}\chi_{1},\qquad Q_{--}=Ξ_{\mathrm{wfn},2}\chi_{2},
$$

so each coordinate is an entry of the outer product of the coefficient column of the spinor with the coefficient row of the co-spinor, and

$$
Q_{++}Q_{--}-Q_{+-}Q_{-+}=Ξ_{\mathrm{wfn},1}\chi_{1}Ξ_{\mathrm{wfn},2}\chi_{2}-Ξ_{\mathrm{wfn},1}\chi_{2}Ξ_{\mathrm{wfn},2}\chi_{1}=0 .
$$

The determinant of the Peirce coordinates being the norm (*The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*), the product is on the cone. Conversely a nonzero element of the cone has the rank-one model $\mathsf{M}_{2}(\tilde Q)=uv^{\mathsf{T}}$ of *The Forms, the Norms and the Singular Set of $M_4(\mathbb{C})$*, §*The Factorisation*, and the display is read backwards: the column $u$ gives the coordinates of a spinor and the row $v^{\mathsf{T}}$ those of a co-spinor, and their product is that element. The zero of the cone is the product of two zero factors.

**The contraction.** A co-spinor and a spinor multiply in the other order too, and that product is not an operator but a multiple of the idempotent:

$$
\chiΞ_{\mathrm{wfn}}=\varepsilon(\chi,Ξ_{\mathrm{wfn}})\,\tilde\Pi_{\mathrm{id},++},\qquad \varepsilon(\chi,Ξ_{\mathrm{wfn}})=\chi_{1}Ξ_{\mathrm{wfn},1}+\chi_{2}Ξ_{\mathrm{wfn},2},
$$

because $\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}$, the corner of a primitive idempotent. The form $\varepsilon$ is complex bilinear and carries **no conjugation**; it is the evaluation of the co-spinor on the spinor. Its value is the scalar part,

$$
2Q_{t}=\varepsilon(\chi,Ξ_{\mathrm{wfn}}),
$$

the same identity as $2Q_t=v^{\mathsf{T}}u$ of the rank-one model. **The trace of the matrix model is the contraction of the two factors.**

**Theorem (the pure stratum is the incidence).** For $Q=Ξ_{\mathrm{wfn}}\chi\neq0$ the spinor line $[Ξ_{\mathrm{wfn}}]$ lies in the hyperplane $\ker\chi$ exactly when $Q$ is pure.

*Proof.* The condition $[Ξ_{\mathrm{wfn}}]\subset\ker\chi$ is $\varepsilon(\chi,Ξ_{\mathrm{wfn}})=0$, that is $Q_{t}=0$, that is the purity of $Q$ in the null cone. Off the pure stratum the two are transverse: the line and the hyperplane meet only in the zero vector.

**Corollary (the quadric is a product of two projective lines).** The assignment $[Q]\mapsto([Ξ_{\mathrm{wfn}}],[\chi])$ is a bijection

$$
\mathbb{P}(\mathcal{N})\longrightarrow\mathbb{P}(S_{+})\times\mathbb{P}(S_{+}^{\vee}),
$$

because the scaling $(Ξ_{\mathrm{wfn}},\chi)\mapsto(\lambdaΞ_{\mathrm{wfn}},\lambda^{-1}\chi)$ leaves $Ξ_{\mathrm{wfn}}\chi$ fixed, and conversely the pair is recovered from the element: the line $[Ξ_{\mathrm{wfn}}]$ is the column space of the operator and the line $[\chi]$ its row space, which fixes the relative scale. Under it the projectivised pure stratum is the incidence variety

$$
\{([Ξ_{\mathrm{wfn}}],[\chi]):[Ξ_{\mathrm{wfn}}]\subset\ker\chi\}\cong\mathrm{Fl}(1,2;\mathbb{C}^{2})\cong\mathbb{P}^{1},
$$

which is the hyperplane section $\{Q_{t}=0\}$ of the quadric, a conic in the plane $\{Q_{t}=0\}$, and the projectivised non-pure stratum is its complement. In rank two a hyperplane of the plane is a line, so incidence is equality of the two lines: the pure stratum is the **diagonal** of the product and the non-pure stratum is the complement of the diagonal. An idempotent is a pair of a line and a distinct hyperplane, and the coincidence that purity forces is exactly what is removed.

**The two rulings.** Fixing the spinor line and varying the co-spinor gives the complex plane $Ξ_{\mathrm{wfn}} S_{+}^{\vee}$, whose projectivisation is a line of the quadric; fixing the co-spinor and varying the spinor gives the plane $S_{+}\chi$. The two families are the two rulings, and two members of different families meet in exactly the point $[Ξ_{\mathrm{wfn}}\chi]$: an element of $Ξ_{\mathrm{wfn}} S_{+}^{\vee}$ has column space $\mathbb{C}Ξ_{\mathrm{wfn}}$ and an element of $S_{+}\chi$ has row space $\mathbb{C}\chi$, and a rank-one element with both is a multiple of the product. **The two rulings of the Segre quadric are the spinor line and the co-spinor line.** The statements that the rulings are the images of the two factors, in *$M_2(\mathbb{C})$ Defining Representation : Operators* and in *Split-Quaternion Null Quadric and Projective Geometry*, receive here their biquaternion names.

**Caution (the two row spaces).** The superscript star is already taken. The corpus writes $S_{+}^{*}=(\mathbb{B}\tilde\Pi_{\mathrm{id},++})^{*}=\tilde\Pi_{\mathrm{id},++}^{*}\mathbb{B}$ for the Hermitian adjoint, which is the row of $\tilde\Pi_{\mathrm{id},++}^{*}$. For the standard pair $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++}$, so the two row spaces coincide and the standard chart hides the difference; for a general family they do not, and the product above uses the row of $\tilde\Pi_{\mathrm{id},++}$ and no involution at all. The symbol $\vee$ marks that difference.

## What the Spinor Is Not

**It is not a state vector in an external space.** The spinor is an element of the algebra, in one of the two Peirce spaces. Its coordinates are the Peirce coordinates in an adapted basis. There is no separate Hilbert space here; a Hermitian form, when it is used, is a form on the algebra.

**It is not a column of a matrix.** A column appears when $\mathbb{B}$ is written as $M_{2}(\mathbb{C})$ and the spinor space is read as a column of the matrix. That is one picture of the same element; the algebra element and its Peirce coordinates are the definition. The matrix picture is §*Example: The Standard Family* below.

**It is not defined by an auxiliary element.** The family defines the two spaces and their splitting. The mixed line has no canonical element, and a basis is a choice. No element outside the family is part of the definition.

## Example: The Standard Family

For the standard family

$$
\tilde\Pi_{\mathrm{id},++}=\frac{e_{t}+i\vec e_{z}}{2},\qquad
\tilde\Pi_{\mathrm{id},--}=\frac{e_{t}-i\vec e_{z}}{2},
$$

with the standard mixed units

$$
\vec\Pi_{\mathrm{nil},+-}=\frac{i\vec e_{x}-\vec e_{y}}{2},\qquad
\vec\Pi_{\mathrm{nil},-+}=\frac{i\vec e_{x}+\vec e_{y}}{2},
$$

a positive spinor is

$$
Ξ_{\mathrm{wfn},+}=a\tilde\Pi_{\mathrm{id},++}+\digamma_{-+}\vec\Pi_{\mathrm{nil},-+},
$$

and a negative spinor is

$$
Ξ_{\mathrm{wfn},-}=b\vec\Pi_{\mathrm{nil},+-}+d\tilde\Pi_{\mathrm{id},--}.
$$

The frame group acts by

$$
a'=a,\qquad \digamma_{-+}'=t^{-1}\digamma_{-+},\qquad b'=tb,\qquad d'=d.
$$

The ladder is

$$
\vec\Pi_{\mathrm{nil},+-}Ξ_{\mathrm{wfn},+}=\digamma_{-+}\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}Ξ_{\mathrm{wfn},+}=a\vec\Pi_{\mathrm{nil},-+}.
$$

The Peirce index is

$$
Ξ_{\mathrm{wfn},+}\tilde\Pi_{\mathrm{id},++}=Ξ_{\mathrm{wfn},+},\qquad
Ξ_{\mathrm{wfn},+}\tilde\Pi_{\mathrm{id},--}=0,
$$

and the reverse for $Ξ_{\mathrm{wfn},-}$. In the Hermitian standard basis the norms are

$$
\mathrm{Sc}(Ξ_{\mathrm{wfn},+}Ξ_{\mathrm{wfn},+}^{*})=\frac12\bigl(|a|^{2}+|\digamma_{-+}|^{2}\bigr),\qquad
\mathrm{Sc}(Ξ_{\mathrm{wfn},-}Ξ_{\mathrm{wfn},-}^{*})=\frac12\bigl(|b|^{2}+|d|^{2}\bigr).
$$

## Summary

The two spinor spaces $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ are the two Peirce carriers, and in this algebra they are the two minimal left ideals, of complex dimension two; the algebra is their direct sum as a left module, $\mathbb{B}=S_+\oplus S_-$. Every left ideal is a direct sum of minimal left ideals, every minimal left ideal is $\mathbb{B}\tilde Q_{\mathrm{id}}$ for a primitive idempotent, and all of them are isomorphic to the simple module $\mathbb{C}^2$, on which $i$ acts as the scalar $i$. The family of them is a projective line, so the pair of points that this article fixes is a choice and not a structure.

A spinor is an element of one of the two spaces. The family splits each space canonically into a diagonal line and a mixed line, $S_{+}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{B}_{-+}$ and $S_{-}=\mathbb{B}_{+-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}$. A Peirce basis chooses a generator of the mixed line and gives the adapted coordinates; the frame group is the reciprocal scaling of the two mixed units. The ladder is left multiplication by the mixed units, and its composites are the two projections. The intrinsic data of a single spinor are the diagonal coefficient and the element of the mixed line; the mixed coordinate is frame dependent. The Peirce index is the right index. Right multiplication preserves a spinor space under a corner condition and exchanges the two spaces by the mixed units; the star does not exchange them.

The index that the choice supplies is a copy index and not a chirality: the two halves are isomorphic, so no observation inside the algebra distinguishes them, and the pair is moved by the automorphisms of the module. Chirality is carried by the conjugate pair and by the basis operator $\mathsf{V}_{\mathrm{vol}}=-iR_{\vec e_z}$, not by this splitting.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}\tilde Q_{\mathrm{id}}$ | the minimal left ideal of the primitive idempotent $\tilde Q_{\mathrm{id}}$ |
| $S_{+}=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_{-}=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | the two Peirce carriers, the minimal left ideals, the spinor spaces |
| $Ξ_{\mathrm{wfn},\pm}$ | a spinor of the corresponding space |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | the idempotents of the family |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | the mixed units of a basis |
| $\mathcal{C}_\pm$ | the couple of Peirce vectors spanning $S_\pm$ |
| $a,\digamma_{-+}$ | the coordinates of a positive spinor |
| $b,d$ | the coordinates of a negative spinor |
| $t$ | the frame parameter, with $\lvert t\rvert=1$ in the Hermitian case |
| $\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}$ | the four Peirce lines |

## Further Reading

- [The Unpolarized Module of the Biquaternion Algebra](the-unpolarized-module-of-the-biquaternion-algebra.html), for the carrier before the choice, the projective line of all polarizations, the trace form and the conjugate pair.
- [The Pauli Module of the Biquaternion Algebra](the-pauli-module-of-the-biquaternion-algebra.html), for the one root that the Pauli display chooses silently.
- [The Regular Module in the Biquaternion Algebra](the-regular-module-in-the-biquaternion-algebra.html), for the ideals as submodules and the simplicity of the algebra.
- [The Category of Modules in the Biquaternion Algebra](the-category-of-modules-in-the-biquaternion-algebra.html), for the classification of all modules and the lattice of left ideals.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the family, the four lines and the product rule.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the basis, the frame group and the coordinates.
- [Primitive Idempotents and Minimal Left Ideals](primitive-idempotents-and-minimal-left-ideals.html), for the general criterion.
- [The Commutator Operator](the-commutator-operator.html), for the right multiplication and the exchange as operators.
- [Idempotents](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), for the classification of the idempotents and the standard pair.
