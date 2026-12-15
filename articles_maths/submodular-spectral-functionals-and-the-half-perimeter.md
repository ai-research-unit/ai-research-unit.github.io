# __Submodular Spectral Functionals and the Half-Perimeter__

## Introduction

The geometric cost of sharing an index on a set $I$ of points is the half-perimeter $\Delta(I)$ of the convex hull of $I$. As a set function, $\Delta$ is monotone and submodular: adding a point to a larger set costs no more than adding it to a smaller one. This article develops the submodular and matroid/polymatroid reading of $\Delta$, its Gaussian mean-width formula, and its monotonicity under restriction and direct sums. The tensor-functional context is *Asymptotic Tensor Rank and the Asymptotic Spectrum*; the metric background is *Metric Geometry*.

## The half-perimeter as a submodular function

**Definition.** For a nonempty finite set $I\subset\mathbb R^2$ let

$$
\Delta(I)=\tfrac12\operatorname{perim}\bigl(\operatorname{conv}I\bigr),
$$

with $\Delta(\{x\})=0$ and $\Delta(\{x,y\})=\|x-y\|$ for two points.

**Proposition (submodularity).** The function $\Delta$ is monotone and submodular:

$$
\Delta(A)+\Delta(B)\ge\Delta(A\cup B)+\Delta(A\cap B)
$$

for finite subsets $A,B$ of the plane. It is also positively homogeneous of degree one: $\Delta(tI)=t\Delta(I)$.

*Proof.* The perimeter of the convex hull of a union of two planar sets is bounded by the sum of perimeters minus the perimeter of the intersection of the convex hulls; the planar convex geometry gives the inequality. Alternatively, write $\Delta(I)$ as the supremum over directions $u$ of the projection width, integrate over the circle, and use the submodularity of the max/min representation. Homogeneity is immediate.

Thus $\Delta$ is a **polymatroid rank function** on a finite point set, with the normalized monotonicity and submodularity axioms. For a matroid the rank function satisfies the same axioms with integer values; $\Delta$ is the continuous (polymatroid) analogue.

## Gaussian mean width and cut formula

**Theorem (Gaussian mean width).** For a finite set $I\subset\mathbb R^2$ and a standard Gaussian vector $g\in N(0,I_2)$,

$$
\Delta(I)=\sqrt{\frac{2}{\pi}}\,\mathbb E_g\max_{x\in I} g\cdot x.
$$

For two points this is the Euclidean distance, because the projection of the difference is Gaussian with standard deviation $\|x-y\|$; for three points the range of three projected values is half the sum of the pairwise absolute differences, whose expectation is half the perimeter.

**Interpretation as a cut average.** For a direction $g$ and threshold $t$, the hyperplane $\{x:g\cdot x=t\}$ cuts $I$ into two parts; the rank of the associated flattening of a shared index is the number of shared labels crossing the cut. Integrating the base-two logarithm of this rank over $t$ and averaging over $g$ gives exactly $\Delta(I)$ per shared index. Thus $\Delta$ is the Gaussian average of the cut ranks. The average is not itself multiplicative, which is why the spectral-functionals framework is needed.

## Monotonicity and direct sums

**Proposition (restriction).** If $J\subseteq I$ then $\Delta(J)\le\Delta(I)$. More generally, if $I_1,\dots,I_m$ are disjoint and placed in separated blocks with no interaction, then

$$
\Delta(I_1\cup\cdots\cup I_m)=\sum_{i=1}^m\Delta(I_i)
$$

when the convex hulls are disjoint and separated by a line; for direct sums of tensors supported on independent blocks the half-perimeters add.

**Proposition (greedy/Edmonds).** For a polymatroid function $\Delta$, the greedy algorithm maximises a linear functional over the polymatroid polytope; for $\Delta$ the polytope is the set of fractional matchings of the point configuration, and the greedy point of view identifies the supporting hyperplanes used in the dual bounds.

**Example (triangle).** For the unit equilateral triangle, $\Delta=3/2$ while each pair has distance $1$. A shared bit on all three vertices therefore costs $3/2$ bits per copy, against $1$ bit for a single wire; this is the elementary excess used in *Wire Capacity and the Two-Error Bound*.

## Summary

The half-perimeter $\Delta(I)$ is monotone, submodular and homogeneous of degree one; it is a polymatroid rank function and equals the Gaussian mean width $\sqrt{2/\pi}\,\mathbb E\max_{x\in I}g\cdot x$. It is the Gaussian average of cut ranks, and it is monotone under restriction and additive on separated direct sums.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Delta(I)$ | Half-perimeter of $\operatorname{conv}I$ |
| $g$ | Standard Gaussian vector in $\mathbb R^2$ |
| $\operatorname{conv}I$ | Convex hull |
| polymatroid | Normalised monotone submodular set function |
| $D_I(d)$ | Shared index on $I$ of size $d$ |

## Further Reading

- R. Tyrrell Rockafellar, *Convex Analysis* (Princeton University Press, 1970), for submodular and convex functions.
- Jack Edmonds, "Submodular functions, matroids, and certain polyhedra", in *Combinatorial Structures and their Applications* (1970), 69–87.
- Keith Ball, "An elementary introduction to modern convex geometry", in *Flavors of Geometry* (MSRI Publications, 1997).
- The corpus article *Spectral Points and the Restriction Order*.
