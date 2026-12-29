# __The Chosen Axis and Its Involution__

## Introduction

The datum of the section is one real direction, declared once in $\mathbb{B}$. This article fixes its space, forms the involution that the direction names in the algebra, and
proves the two projectors and the four corners that the involution carries. Everything else in the section is built on these four objects.

**Question.** What is a chosen axis, what involution does it name, and what does the involution carry?

**Answer.** A chosen axis is a real unit pure element $\vec u_{\mathrm r}\in\mathbb{B}$ modulo sign, so the set of axes is $S^2/\{\pm\}=\mathbb{RP}^2$; the involution is $S=i\vec u_{\mathrm r}$,
Hermitian and involutive, $S^{*}=S$, $S^{2}=e_t$; it gives the two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm S)$, Hermitian, idempotent, orthogonal, complete and of rank one, and the
four Peirce corners, each a complex line. The algebra selects no axis.

## The Datum and the Space of the Axes

**Definition.** A **chosen axis** is a real unit pure element
$$
\vec u_{\mathrm r}\in\mathbb{B},\qquad \vec u_{\mathrm r}^{\natural}=-\vec u_{\mathrm r},\qquad \vec u_{\mathrm r}\cdot\vec u_{\mathrm r}=1,\qquad \vec u_{\mathrm r}^{2}=-e_t .
$$

**The space of the axes.** Write $\vec u_{\mathrm r}=u_x\vec e_x+u_y\vec e_y+u_z\vec e_z$ with real coordinates. The unit condition is $u_x^2+u_y^2+u_z^2=1$, so the axes are the sphere
$S^2$ modulo the sign, and the set of axes is the real projective plane
$$
\{\text{axes}\}=S^2/\{\vec u_{\mathrm r}\sim-\vec u_{\mathrm r}\}=\mathbb{RP}^2,
$$
of real dimension two. The sign changes neither the involution nor the projectors below, which is why the datum is a line and not an oriented vector.

**No axis is canonical.** The $*$-unitaries act on the axes by the rotations: every $\vec u\in S^2$ is reached from every other (proved in [The Normaliser of a Chosen
Plane](the-normaliser-of-a-chosen-plane.html)), and no element of $\mathbb{B}$ singles out a direction. The axis is a datum of the definition and not a property of the algebra.

## The Involution of the Axis

**Definition.** The **involution of the chosen axis** is
$$
S:=i\vec u_{\mathrm r}.
$$

**Theorem (the involution).** $S$ is Hermitian and involutive:
$$
S^{*}=S,\qquad S^{2}=e_t,\qquad \tau(S)=0 .
$$
*Proof.* $S^{*}=\overline{(i\vec u_{\mathrm r})^{\natural}}=\overline{-i\vec u_{\mathrm r}}=i\vec u_{\mathrm r}=S$, because the bar conjugates the central $i$ and the axis is real. The square is
$S^{2}=i^{2}\vec u_{\mathrm r}^{2}=(-1)(-e_t)=e_t$. The trace is $2\,\mathrm{Sc}(i\vec u_{\mathrm r})=0$ because $i\vec u_{\mathrm r}$ has no scalar part.

**The involution is the axis seen by the star.** A real direction is turned into a Hermitian element of square $+e_t$ by the central $i$; conversely every Hermitian element of
square $+e_t$ with vector part a real direction up to sign is such an $S$. This is the reason the axis is what an involution of the algebra is made of.

## The Two Projectors

**Definition.** Put
$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+S)=\tfrac12(e_t+i\vec u_{\mathrm r}),\qquad
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-S)=\tfrac12(e_t-i\vec u_{\mathrm r}).
$$

**Theorem (the projector pair).** The two elements are Hermitian, idempotent, orthogonal and complete:
$$
\tilde\Pi_{\mathrm{id},\pm}^{*}=\tilde\Pi_{\mathrm{id},\pm},\qquad
\tilde\Pi_{\mathrm{id},\pm}^{2}=\tilde\Pi_{\mathrm{id},\pm},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,
$$
and each has trace one.
*Proof.* Hermitian and idempotent: $(\tfrac12(e_t\pm S))^{*}=\tfrac12(e_t\pm S)$ and $\tfrac12(e_t\pm S)^{2}=\tfrac12(e_t\pm2S+S^{2})=\tfrac12(e_t\pm S)$ since $S^{2}=e_t$. Orthogonal: the product is
$\tfrac14(e_t+S)(e_t-S)=\tfrac14(e_t-S^{2})=0$. Completeness is the sum. The trace is $\tfrac12(2\pm0)=1$.

**Rank one.** In the model $\mathbb{B}\cong M_2(\mathbb{C})$ the two projectors are the two diagonal matrix units; each has rank one. The pair is the **spectral pair** of the involution:
$S=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$.

## The Four Corners

**Definition.** The **Peirce corners** of the pair are
$$
\mathbb{B}_{++}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad
\mathbb{B}_{+-}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},--},\quad
\mathbb{B}_{-+}=\tilde\Pi_{\mathrm{id},--}\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad
\mathbb{B}_{--}=\tilde\Pi_{\mathrm{id},--}\mathbb{B}\tilde\Pi_{\mathrm{id},--}.
$$

**Theorem (the corners are lines).** Each corner is a complex line:
$$
\mathbb{B}_{\varsigma\varsigma'}=\mathbb{C}\cdot(\text{one element}),\qquad \varsigma,\varsigma'\in\{+,-\},
$$
the two diagonal corners are $\mathbb{C}\tilde\Pi_{\mathrm{id},\pm}$ and the two mixed corners are spanned by the nilpotents $\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},-+}$, which satisfy
$\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$.
*Proof.* With $S$ conjugated to the diagonal matrix $\operatorname{diag}(1,-1)$ the pair is $\operatorname{diag}(1,0),\operatorname{diag}(0,1)$; the four spaces $\Pi_{\varsigma}\mathbb{B}\Pi_{\varsigma'}$ are
the four matrix units, each a complex line. The products of the two mixed units are computed in [The Nilpotent Pair and the Orientation
Bit](the-nilpotent-pair-and-the-orientation-bit.html).

## The Axis Is Not an Orientation

**The sign.** The sign $\vec u_{\mathrm r}\mapsto-\vec u_{\mathrm r}$ sends $S\mapsto-S$ and exchanges the two projectors; it does not change the pair $\{\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}\}$
and it does not change the four corners. What names the two members of the pair is a **labelling** of the pair, one discrete datum not supplied by the axis: the axis names the unordered
pair, and the ordered pair costs one bit, the orientation bit of [The Particular Spatial
Direction](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html).

**What the axis does not give.** The axis gives the projectors and the four corners as sets. It does not give a named non-zero element of either mixed corner, does not give an ordered
orthonormal completion of the direction, and does not select the axis among the axes.

## Summary

- A chosen axis is a real unit pure element $\vec u_{\mathrm r}$ modulo sign; the axes form $\mathbb{RP}^2$, two real dimensions.
- The involution is $S=i\vec u_{\mathrm r}$: $S^{*}=S$, $S^{2}=e_t$, $\tau(S)=0$.
- The projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm S)$ are Hermitian, idempotent, orthogonal, complete, of rank one.
- The four Peirce corners are complex lines; the mixed corners are spanned by the nilpotent pair.
- The axis names the unordered pair; the ordered pair costs the labelling bit. No axis is canonical.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec u_{\mathrm r}$ | a chosen axis: real unit pure element, $\vec u_{\mathrm r}^{2}=-e_t$ |
| $S=i\vec u_{\mathrm r}$ | the involution of the axis, Hermitian, $S^{2}=e_t$ |
| $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ | the projectors $\tfrac12(e_t\pm S)$ |
| $\mathbb{B}_{\varsigma\varsigma'}$ | the four Peirce corners, each a complex line |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | the nilpotent generators of the two mixed corners |

## Further Reading

- [One Declared Axis: The Involution, the Projectors and the Peirce Corners](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html), the same pair in the informational section.
- [The Particular Spatial Direction: From One Axis to the Oriented Orthonormal and Peirce Bases](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html), the chain axis, completion, coordinates.
- [The Peirce Basis of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), the basis built on the corners.
- [The Centraliser of a Hermitian Root: The Copy of the Reduced Algebra](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html), the involution's plane read informationally.
