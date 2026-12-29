# __The Plane of a Chosen Axis in the Peirce Basis__

## Introduction

The plane of a chosen axis is the diagonal corner sum of the Peirce decomposition at the pair of the axis. This article writes the plane in the four Peirce coordinates, proves that the plane is
the diagonal and the two mixed corners are the vanishing part, and reads the multiplication as a componentwise product in the two diagonal coordinates.

**Question.** Where does the plane sit in the Peirce decomposition at the pair of the axis, and what is its element in the Peirce coordinates?

**Answer.** In the four Peirce coordinates $(a+b,0,0,a-b)$: the two mixed coordinates vanish identically and the plane is
$\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{B}_{++}\oplus\mathbb{B}_{--}$; multiplication is componentwise in the two diagonal coordinates, the two atoms are $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$,
and the coordinates of an element are the two numbers $a\pm b$.

## The Peirce Coordinates of the Plane

**Conventions.** The pair is $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ of the axis $\vec u_{\mathrm r}$ and the four corners are the spaces $\mathbb{B}_{\varsigma\varsigma'}$ of [The Chosen
Axis and Its Involution](the-chosen-axis-and-its-involution.html). An element is written
$$
\tilde X=Q_{++}\tilde\Pi_{\mathrm{id},++}+Q_{+-}\vec\Pi_{\mathrm{nil},+-}+Q_{-+}\vec\Pi_{\mathrm{nil},-+}+Q_{--}\tilde\Pi_{\mathrm{id},--},
$$
with the four complex coefficients the **Peirce coordinates**.

**Theorem (the coordinates of the plane).** The plane consists of the elements whose two mixed coordinates vanish:
$$
\mathbb{A}_{\vec u_{\mathrm r}}=\{\tilde X:\ Q_{+-}=Q_{-+}=0\}=\mathbb{B}_{++}\oplus\mathbb{B}_{--},
$$
and for $X=a e_t+b S$ the coordinates are
$$
(Q_{++},Q_{+-},Q_{-+},Q_{--})=(a+b,\ 0,\ 0,\ a-b).
$$
*Proof.* The plane is spanned by $e_t=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}$ and $S=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$, so its elements are the combinations
$(a+b)\tilde\Pi_{\mathrm{id},++}+(a-b)\tilde\Pi_{\mathrm{id},--}$ of the two diagonal corners. The mixed corners are complementary to the diagonal sum, so the identification is exact.

**In the vector-part conventions.** The vector part of $X$ is $\vec X=b i\vec u_{\mathrm r}=(i b)\vec u_{\mathrm r}$, so the coordinate of the axis is $q_{\mathrm r}=i b$ and the formula for the Peirce
coordinates of a vector gives $(-i q_{\mathrm r},0,0,i q_{\mathrm r})=(b,0,0,-b)$ for $\vec X$; adding $a e_t=a(\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})$ gives the displayed quadruple.

## The Multiplication in the Peirce Coordinates

**Theorem (componentwise).** For $X=a e_t+b S$ and $Y=c e_t+d S$, the Peirce coordinates multiply componentwise:
$$
Q_{\varsigma\varsigma}(XY)=Q_{\varsigma\varsigma}(X)\,Q_{\varsigma\varsigma}(Y),\qquad \varsigma\in\{+,-\},
$$
that is $(a+b)(c+d)$ in the $++$ corner and $(a-b)(c-d)$ in the $--$ corner.
*Proof.* The idempotents are orthogonal and the mixed corners vanish on the plane, so $XY=(a+b)(c+d)\tilde\Pi_{\mathrm{id},++}+(a-b)(c-d)\tilde\Pi_{\mathrm{id},--}$; expand and compare with
$(ac+bd)e_t+(ad+bc)S$.

**The two atoms.** The plane has the two atoms $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$; the coordinates $a+b$ and $a-b$ are the values of $X$ at the two atoms, and the
inverse reading is $a=\tfrac12\bigl((a+b)+(a-b)\bigr)$, $b=\tfrac12\bigl((a+b)-(a-b)\bigr)$.

**The idempotents in these coordinates.** $X$ is an idempotent exactly when each coordinate is $0$ or $1$: $(Q_{++},Q_{--})\in\{(0,0),(1,0),(0,1),(1,1)\}$, which are $0$, $\tilde\Pi_{\mathrm{id},--}$,
$\tilde\Pi_{\mathrm{id},++}$ and $e_t$ — the four idempotents of the plane.

## Comparison with the Special Decomposition

**The plane is the diagonal of the special decomposition.** For a general biquaternion the special decomposition of [The Special Decomposition of a Biquaternion under a Peirce
Basis](the-special-decomposition-of-a-biquaternion-under-a-peirce-basis.html) writes the element in the same four coordinates; the plane is the locus where the two mixed coordinates vanish,
and on it the special decomposition reduces to the componentwise form above. The coordinates of the vector part of [The Peirce Coordinates of the Vector
Part](the-peirce-coordinates-of-the-vector-part.html) agree with the display above: a pure vector has $a=0$ and lies in the plane exactly when it is parallel to the axis.

**What the basis adds.** The Peirce basis at the axis is the pair's basis; no further datum (an oriented completion of the axis) is used in this article. The basis of the four corners is
the axis's own; the nilpotent units are named only to state that the plane has zero off-diagonal content.

## Summary

- In the Peirce coordinates of the pair, the plane is $(a+b,0,0,a-b)$.
- $\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{B}_{++}\oplus\mathbb{B}_{--}$, the diagonal corner sum.
- Multiplication is componentwise in the two diagonal coordinates; the two atoms are the projectors.
- The four idempotents are the four pairs of $0$ and $1$ coordinates.
- A pure vector lies in the plane exactly when it is parallel to the axis.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Q_{\varsigma\varsigma'}$ | the four Peirce coordinates at the pair of the axis |
| $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ | the two diagonal atoms |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | the two mixed units, carrying the vanishing coordinates |
| $(a+b,a-b)$ | the two diagonal coordinates of $a e_t+b S$ |

## Further Reading

- [The Special Decomposition of a Biquaternion under a Peirce Basis](the-special-decomposition-of-a-biquaternion-under-a-peirce-basis.html), the general four-coordinate form.
- [The Peirce Coordinates of the Vector Part](the-peirce-coordinates-of-the-vector-part.html), the coordinates of a vector.
- [The Peirce Basis of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), the basis at a root of one.
- [The Plane of a Chosen Axis: The Copy of the Reduced Algebra](the-plane-of-a-chosen-axis-the-copy-of-the-reduced-algebra.html), the preceding article.
- [Radiality and the Four Strata in the Plane of a Chosen Axis](radiality-and-the-four-strata-in-the-plane-of-a-chosen-axis.html), the next article.
