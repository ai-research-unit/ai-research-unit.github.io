# __The Nilpotent Pair and the Orientation Bit__

## Introduction

The mixed corners of a declared axis are canonical lines, and no element of either is canonical. This article names the units, proves the four products they satisfy, and counts the freedom exactly: a rotation of the transverse pair rescales them by a phase, and the reversal of the pair exchanges them. That exchange is the one discrete datum the axis does not fix.

**Question.** Which objects of the Peirce basis cost the axis alone, which cost one more continuous choice, and which cost a bit?

**Answer.** The two projectors and the two mixed lines cost the axis. A transverse unit vector $\vec u_2$, which is one point of the transverse circle, names the ordered pair $(\vec u_2,\vec u_3=\vec u_{\mathrm r}\times\vec u_2)$ and hence the two nilpotents; rotating $\vec u_2$ rescales the two by a phase, and the products $N_{+-}N_{-+}=\tilde\Pi_{\mathrm{id},++}$, $N_{-+}N_{+-}=\tilde\Pi_{\mathrm{id},--}$ are invariant. Reversing the ordered pair exchanges the two corners, and that is the one bit.

## The Completion and the Pair

**Definition.** A **completion** of the axis is an ordered pair $(\vec u_2,\vec u_3)$ of real unit pure elements with
$$
\vec u_{\mathrm r}\cdot\vec u_2=\vec u_{\mathrm r}\cdot\vec u_3=\vec u_2\cdot\vec u_3=0,\qquad \vec u_2\vec u_3=\vec u_{\mathrm r}.
$$
Given a completion, the two **nilpotent units** are
$$
\vec\Pi_{\mathrm{nil},+-}:=\tfrac12\bigl(\vec u_2+i\vec u_3\bigr),\qquad
\vec\Pi_{\mathrm{nil},-+}:=\tfrac12\bigl(-\vec u_2+i\vec u_3\bigr).
$$

**The completion and one transverse vector.** A completion is determined by the single unit vector $\vec u_2$ in the plane orthogonal to $\vec u_{\mathrm r}$, through $\vec u_3=\vec u_{\mathrm r}\vec u_2$; the two relations $\vec u_2\vec u_3=\vec u_{\mathrm r}$ and $\vec u_3\vec u_2=-\vec u_{\mathrm r}$ are the two orientations of the same unordered pair, and the second is the reversal. The completions of the oriented axis are therefore a circle; the axis is a line and does not fix the sign, so over the axis line there are two such circles, one for each sign of $\vec u_{\mathrm r}$, and the reversal passes from one to the other.

## The Four Products

**Theorem (corner membership and nilpotency).** With $S=i\vec u_{\mathrm r}$ and the projectors of [One Declared Axis](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html),
$$
\vec\Pi_{\mathrm{nil},+-}\in A_{+-},\qquad \vec\Pi_{\mathrm{nil},-+}\in A_{-+},\qquad
\vec\Pi_{\mathrm{nil},+-}^{2}=\vec\Pi_{\mathrm{nil},-+}^{2}=0 .
$$
*Proof.* The product law for two pure unit vectors gives $\vec u_{\mathrm r}\vec u_2=\vec u_3$ and $\vec u_{\mathrm r}\vec u_3=-\vec u_2$, using $\vec u_3=\vec u_{\mathrm r}\vec u_2$ and $\vec u_{\mathrm r}^{2}=-e_t$. Hence
$$
i\vec u_{\mathrm r}\vec\Pi_{\mathrm{nil},+-}
=\tfrac{i}{2}\bigl(\vec u_3-i\vec u_2\bigr)
=\tfrac12\bigl(\vec u_2+i\vec u_3\bigr)=\vec\Pi_{\mathrm{nil},+-},
$$
and $\vec\Pi_{\mathrm{nil},+-}i\vec u_{\mathrm r}=-\vec\Pi_{\mathrm{nil},+-}$, so $S\vec\Pi_{\mathrm{nil},+-}=+\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},+-}S=-\vec\Pi_{\mathrm{nil},+-}$. The same computation with the opposite sign gives $S\vec\Pi_{\mathrm{nil},-+}=-\vec\Pi_{\mathrm{nil},-+}$ and $\vec\Pi_{\mathrm{nil},-+}S=\vec\Pi_{\mathrm{nil},-+}$. Corner membership is the eigenvalue statement of [One Declared Axis](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html). The square is $(\vec u_2+i\vec u_3)^{2}=\vec u_2^{2}+i(\vec u_2\vec u_3+\vec u_3\vec u_2)-\vec u_3^{2}=0$, the two cross terms cancelling because $\vec u_3\vec u_2=-\vec u_2\vec u_3$.

**Theorem (the two products).** 
$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}+\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=e_t .
$$
*Proof.* Expand
$$
4\,\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}
=\bigl(\vec u_2+i\vec u_3\bigr)\bigl(-\vec u_2+i\vec u_3\bigr)
=1+i\vec u_2\vec u_3-i\vec u_3\vec u_2+1
=2+2i\vec u_{\mathrm r},
$$
using $\vec u_2^{2}=\vec u_3^{2}=-e_t$ and $\vec u_3\vec u_2=-\vec u_2\vec u_3$. The result is $2(e_t+i\vec u_{\mathrm r})=4\tilde\Pi_{\mathrm{id},++}$. The second product is the same expansion with the opposite sign of the cross term; the third is their sum.

**Corollary (the star).** $\vec\Pi_{\mathrm{nil},+-}^{*}=\vec\Pi_{\mathrm{nil},-+}$ and $\vec\Pi_{\mathrm{nil},-+}^{*}=\vec\Pi_{\mathrm{nil},+-}$.
*Proof.* $\vec u_2^{*}=-\vec u_2$ and $(i\vec u_3)^{*}=(-i)(-\vec u_3)=i\vec u_3$, so $\vec\Pi_{\mathrm{nil},+-}^{*}=\tfrac12(-\vec u_2+i\vec u_3)=\vec\Pi_{\mathrm{nil},-+}$.

**The Peirce basis.** The four elements
$$
\tilde\Pi_{\mathrm{id},++},\quad\vec\Pi_{\mathrm{nil},+-},\quad\vec\Pi_{\mathrm{nil},-+},\quad\tilde\Pi_{\mathrm{id},--}
$$
are a $\mathbb{C}$-basis of $\mathbb{B}$: they lie in the four corners, each corner being a line, and the corners sum to $\mathbb{B}$. The multiplication table of the basis is the table of [One Declared Axis](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html).

## The Ladder on the Carrier

**The action.** Left multiplication by $\vec\Pi_{\mathrm{nil},-+}$ on $S_+=\mathbb{C}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\}$ satisfies
$$
\vec\Pi_{\mathrm{nil},-+}\,\tilde\Pi_{\mathrm{id},++}=\vec\Pi_{\mathrm{nil},-+},\qquad
\vec\Pi_{\mathrm{nil},-+}\,\vec\Pi_{\mathrm{nil},-+}=0,
$$
and left multiplication by $\vec\Pi_{\mathrm{nil},+-}$ on $S_-=\mathbb{C}\{\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}\}$ satisfies the same pair with the roles exchanged. Each is a two-rung ladder with square zero on a two-dimensional carrier: the operator raises one rung and annihilates the top.

**The cap is the nilpotence.** The ladder has length two because the operator squares to zero; the obstruction to a third rung is the relation $\vec\Pi_{\mathrm{nil},-+}^{2}=0$, which is the nilpotency proved above and not an independent assumption.

**The anticommutator.** By the third product of the theorem, $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$: the pair fills and empties one mode and their sum is the identity of the algebra. The section uses the pair only through the four products; the reading of the ladder as a one-mode occupation number belongs to the physics.

## What a Rotation Does

**Theorem (the rotation of the completion).** Let $\vec u_2,\vec u_2'$ be two unit vectors of the plane orthogonal to $\vec u_{\mathrm r}$, with $\vec u_2'=\cos\theta\,\vec u_2+\sin\theta\,\vec u_{\mathrm r}\vec u_2$. Then, with the pairs at the two completions,
$$
\vec\Pi_{\mathrm{nil},+-}'=e^{-i\theta}\vec\Pi_{\mathrm{nil},+-},\qquad
\vec\Pi_{\mathrm{nil},-+}'=e^{i\theta}\vec\Pi_{\mathrm{nil},-+},\qquad -\pi<\theta\le\pi .
$$
*Proof.* By the product law, $\vec u_{\mathrm r}\vec u_2'=\cos\theta\,\vec u_{\mathrm r}\vec u_2-\sin\theta\,\vec u_2=\cos\theta\,\vec u_3-\sin\theta\,\vec u_2$, so the first nilpotent at the new completion is
$$
\tfrac12\bigl(\vec u_2'+i\vec u_{\mathrm r}\vec u_2'\bigr)
=\tfrac12\bigl(\cos\theta\,\vec u_2+\sin\theta\,\vec u_3+i\cos\theta\,\vec u_3-i\sin\theta\,\vec u_2\bigr)
=(\cos\theta-i\sin\theta)\,\tfrac12\bigl(\vec u_2+i\vec u_3\bigr).
$$
The second is the star of the first.

**Corollary (what the rotation changes and what it leaves).** The rotation rescales the two units by reciprocal phases and leaves the corners, the projectors, the two products and the anticommutator unchanged.
*Proof.* The rescaling is the display of the theorem. Each product of the theorem is bilinear in one element of each mixed corner, so it picks up the factor $e^{-i\theta}e^{i\theta}=1$; the anticommutator is their sum.

## The Reversal and the Bit

**Theorem (the reversal).** Let $(\vec u_2,\vec u_3)$ be a completion and $(\vec u_3,\vec u_2)$ the reversed pair. Then $\vec u_3\vec u_2=-\vec u_{\mathrm r}$, and the units at the reversed pair are
$$
\vec\Pi_{\mathrm{nil},+-}''=-i\,\vec\Pi_{\mathrm{nil},-+},\qquad
\vec\Pi_{\mathrm{nil},-+}''=i\,\vec\Pi_{\mathrm{nil},+-}.
$$
*Proof.* $\vec u_3\vec u_2=(\vec u_{\mathrm r}\vec u_2)\vec u_2=\vec u_{\mathrm r}\vec u_2^{2}=-\vec u_{\mathrm r}$. The first unit at the reversed pair is $\tfrac12(\vec u_3+i\vec u_2)$, and
$$
-i\,\vec\Pi_{\mathrm{nil},-+}=\tfrac12\bigl(i\vec u_2+(-i)(i\vec u_3)\bigr)=\tfrac12\bigl(\vec u_3+i\vec u_2\bigr),
$$
so the first unit is $-i$ times the second old unit. The second unit is its star.

**Corollary (the reversal is the exchange).** The reversal exchanges the two mixed corners, up to the unit phases $\mp i$, and fixes the projectors and the declared context. It is an involution of the set of the completions of the axis with both signs admitted: the reversal sends a completion of $\vec u_{\mathrm r}$ to a completion of $-\vec u_{\mathrm r}$, and applying it twice returns the pair.
*Proof.* The display is the exchange statement; the two applications give $-i\cdot i=1$ read twice, so the reversal squared is the identity; the projectors depend on the axis only.

**What the bit is.** The axis fixes the two mixed lines as sets. A point of the transverse circle names a unit in each. Two completions of the same axis therefore differ in one of two ways: by a rotation of the circle, which is a continuous phase, or by the reversal, which is one bit. Nothing else is left: over the oriented axis the completions are one circle; the reversal sends the completion $(\vec u_2,\vec u_3)$ of $\vec u_{\mathrm r}$ to the completion $(\vec u_3,\vec u_2)$ of $-\vec u_{\mathrm r}$, whose first vector is $\vec u_3$, and it exchanges the two labels. The reflection $\vec u_3\mapsto-\vec u_3$ presents the same exchange with the phases $\mp1$; it differs from the reversal by the reciprocal phases $\mp i$, which is a rotation of the circle, so the exchange is one bit in either presentation.

**The count.** The set of the declared axes is $\mathbb{RP}^{2}$, of real dimension two. Over each oriented axis the completions form a circle; over each completion the two named units are determined; the only discrete datum is the exchange between the two circles of the axis line. The price ledger of the section is therefore:

| object | price |
|---|---|
| the involution $S$, the two projectors, the four corners | the axis: a point of $\mathbb{RP}^{2}$ |
| the named nilpotents $\vec\Pi_{\mathrm{nil},\pm\mp}$, the Peirce basis | the axis and one point of the transverse circle |
| the assignment of the labels $\pm$ to the two mixed lines | one further bit |

## Summary

- A completion of the axis is an ordered transverse pair $(\vec u_2,\vec u_3)$ with $\vec u_2\vec u_3=\vec u_{\mathrm r}$; it is determined by the unit vector $\vec u_2$ in the transverse plane.
- $\vec\Pi_{\mathrm{nil},\pm\mp}=\tfrac12(\pm\vec u_2+i\vec u_3)$ lie in the mixed corners, are nilpotents, and satisfy $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$, $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, sum $e_t$, and $\vec\Pi_{\mathrm{nil},+-}^{*}=\vec\Pi_{\mathrm{nil},-+}$.
- On the two-dimensional carrier $S_+$ left multiplication by $\vec\Pi_{\mathrm{nil},-+}$ is a two-rung ladder with square zero.
- A rotation of the completion rescales the two units by reciprocal phases and changes nothing else.
- The reversal exchanges the two mixed corners up to the phases $\mp i$; that exchange is the one bit.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec u_{\mathrm r}$ | the declared axis |
| $\vec u_2,\vec u_3$ | an ordered transverse orthonormal pair with $\vec u_2\vec u_3=\vec u_{\mathrm r}$ |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | the nilpotent units $\tfrac12(\pm\vec u_2+i\vec u_3)$ |
| $S=i\vec u_{\mathrm r}$ | the involution of the axis |
| $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ | the projectors $\tfrac12(e_t\pm S)$ |
| $\theta$ | the angle of the rotation of the completion in the transverse plane |
| $S_\pm$ | the minimal left ideals |

## Further Reading

- [The Chosen Axis — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences](the-chosen-axis-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html), for the price ledger in its original form.
- [The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra](the-peirce-basis-at-a-root-of-one-in-the-biquaternion-algebra.html), for the nilpotents at an arbitrary axis.
- [Special Element and Peirce Conventions](special-element-and-peirce-conventions.html), for the frame group $t_at_b^{-1}$ of the Peirce units.
- [The Four Strata in the Informational Sector of the Reduced Biquaternions](the-four-strata-in-the-informational-sector-of-the-reduced-biquaternions.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
