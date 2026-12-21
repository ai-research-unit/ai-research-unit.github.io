# __Spinors as Peirce Coordinates in the Split-Complex Algebra__

## Introduction

In the split-complex algebra the Peirce coordinates are the two idempotent coordinates $Q_{\mathrm{id},+}$ and $Q_{\mathrm{id},-}$. A column of the coordinate array has one nonzero entry, because the mixed Peirce lines vanish. A spinor is therefore a single real scalar, and it carries no frame freedom, no chirality and no half-angle.

This article states the coordinates, the columns and the degenerate spinor. It assumes *The Peirce Decomposition of the Split-Complex Algebra* and *The Peirce Basis of the Split-Complex Algebra*.

## The Coordinates and the Columns

Every element is

$$
Q=Q_{\mathrm{id},+}\Pi_{+}+Q_{\mathrm{id},-}\Pi_{-},\qquad Q_{\mathrm{id},\pm}=q\pm q'.
$$

The coordinate array is diagonal, and the two columns are

$$
Ξ_{\mathrm{wfn}}^{(+)}=(Q_{\mathrm{id},+},0),\qquad Ξ_{\mathrm{wfn}}^{(-)}=(0,Q_{\mathrm{id},-}).
$$

Each column has one nonzero entry. The vanishing of the other entry is not a choice: it is the vanishing of the mixed Peirce component $\mathbb{C}_{\mathrm{spl},\mathrm{nil},+}=0$.

## The Spinor

**Definition.** A **spinor** is the tuple of the two coordinates of one column. In this algebra it is

$$
(Q_{\mathrm{id},+},0)\quad\text{or}\quad(0,Q_{\mathrm{id},-}),
$$

equivalently the single nonzero scalar $Q_{\mathrm{id},+}$ or $Q_{\mathrm{id},-}$.

**There is no frame freedom.** The basis $\{\Pi_{+},\Pi_{-}\}$ is canonical, so the coordinates are determined by the element and no rescaling is available. The overall factor of a column is not a frame parameter here; it is simply the value of the scalar. The spinor is the coordinate itself, not a projective class.

**The two columns are the two factors.** The column of index $+$ is the coordinate on $\mathbb{R}\Pi_{+}$, and the column of index $-$ is the coordinate on $\mathbb{R}\Pi_{-}$. The pair $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$ is the element $Q$; a column is one of its two coordinates.

## No Chirality

A graded split of a column requires two entries of the same column, one for each sign of a grading. Here each column has only one nonzero entry, so there is nothing to split. The two columns belong to the two factors of $\mathbb{C}_{\mathrm{spl}}\cong\mathbb{R}\times\mathbb{R}$; they are not two graded halves of one spinor.

**The element is not a two-component spinor.** The pair $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$ has two components, but it is the element of the algebra, not a column. Calling it a spinor would identify the element with one of its columns, which the decomposition does not do.

## No Half-Angle

The family is a single unordered pair, with no continuous parameter: the only nontrivial idempotents are $\Pi_{+}$ and $\Pi_{-}$, and the only symmetry is $j\mapsto-j$. There is no path of families, no torus of rescalings and no lift to a double cover. A half-angle has no place in this layer.

## What a Spinor Is Not

A spinor is not an element of $\mathbb{C}_{\mathrm{spl}}$; the element is the pair of the two coordinates. It is not a two-component object; it is a single scalar attached to one diagonal line. It is not a projective class, because there is no frame freedom. It is a coordinate in the canonical Peirce basis.

## Summary

The Peirce coordinates of the split-complex algebra are $Q_{\mathrm{id},\pm}=q\pm q'$, and the two columns are $(Q_{\mathrm{id},+},0)$ and $(0,Q_{\mathrm{id},-})$. A spinor is one of these columns, equivalently the single scalar $Q_{\mathrm{id},+}$ or $Q_{\mathrm{id},-}$. The basis is canonical, the frame group is trivial, there is no graded split and no half-angle. The pair $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$ is the element, not a spinor.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Q_{\mathrm{id},\pm}=q\pm q'$ | The Peirce coordinates |
| $Ξ_{\mathrm{wfn}}^{(\pm)}$ | The column of index $\pm$ |
| $\Pi_{\pm}$ | The idempotents, the basis units |

## Further Reading

- [The Peirce Decomposition of the Split-Complex Algebra](the-peirce-decomposition-of-the-split-complex-algebra.html), for the lines and the root of $1$.
- [The Peirce Basis of the Split-Complex Algebra](the-peirce-basis-of-the-split-complex-algebra.html), for the canonical basis.
- [Spinors as Peirce Coordinates in $n$ Dimensions](spinors-as-peirce-coordinates-in-n-dimensions.html), for the nondegenerate case.
