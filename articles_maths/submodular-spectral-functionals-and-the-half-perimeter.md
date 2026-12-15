# __Submodular Spectral Functionals and the Half-Perimeter__

## Introduction

The geometric cost of sharing an index on a set $I$ of points is the half-perimeter $\Delta(I)$ of the convex hull of $I$. As a set function, $\Delta$ is monotone and homogeneous of degree one, but it is not a polymatroid rank function: for distinct points $x,y$, $\Delta(\{x\})+\Delta(\{y\})=0<\Delta(\{x,y\})$. The submodular object attached to a placement is the cut-capacity function, not the half-perimeter itself. This article develops the diversity properties of $\Delta$, its Gaussian mean-width formula, and the additive cost law for products of shared indices. The tensor-functional context is *Asymptotic Tensor Rank and the Asymptotic Spectrum*; the metric background is *Metric Geometry*.

## Monotonicity, homogeneity and failure of submodularity

**Definition.** For a nonempty finite set $I\subset\mathbb R^2$ let

$$
\Delta(I)=\tfrac12\operatorname{perim}\bigl(\operatorname{conv}I\bigr),
$$

with $\Delta(\{x\})=0$ and $\Delta(\{x,y\})=\|x-y\|$ for two points.

**Proposition (diversity axioms).** The function $\Delta$ is monotone, translation invariant and positively homogeneous of degree one: $\Delta(tI+s)=t\Delta(I)$ for $t\ge0$ and translations $s$. It is not submodular as a set function.

*Proof.* Monotonicity follows from convexity of the hull, and homogeneity and translation invariance from the corresponding properties of perimeter. For non-submodularity take distinct points $x,y$ and set $A=\{x\}$, $B=\{y\}$. Then
$$
\Delta(A)+\Delta(B)=0<\Delta(A\cup B)+\Delta(A\cap B)=\|x-y\|.
$$
Thus the submodular inequality fails. The submodular function naturally attached to a finite placement is the cut capacity: for a graph with edge weights the capacity of a cut is a monotone submodular function of the cut set, and Edmonds' polymatroid theory applies to that function, not to the diversity $\Delta$.

## Gaussian mean width and cut formula

**Theorem (Gaussian mean width).** For a finite set $I\subset\mathbb R^2$ and a standard Gaussian vector $g\in N(0,I_2)$,

$$
\Delta(I)=\sqrt{2/\pi}\,\mathbb E_g\max_{x\in I} g\cdot x.
$$

For two points this is the Euclidean distance, because the projection of the difference is Gaussian with standard deviation $\|x-y\|$; for three points the range of three projected values is half the sum of the pairwise absolute differences, whose expectation is half the perimeter.

**Interpretation as a cut average.** For a direction $g$ and threshold $t$, the hyperplane $\{x:g\cdot x=t\}$ cuts $I$ into two parts; the rank of the associated flattening of a shared index is the number of shared labels crossing the cut. Integrating the base-two logarithm of this rank over $t$ and averaging over $g$ gives exactly $\Delta(I)$ per shared index. Thus $\Delta$ is the Gaussian average of the cut ranks. The average is not itself multiplicative, which is why the spectral-functionals framework is needed. Two further instances of the cut identity are the Gaussian cut formula for abelian code tensors and the spectral values of scored exterior powers.

## Monotonicity and direct sums

**Proposition (restriction and products).** If $J\subseteq I$ then $\Delta(J)\le\Delta(I)$. The half-perimeter is not additive over disjoint convex hulls: for two collinear unit segments with a gap $L>0$ between their nearest endpoints, the sum of the half-perimeters is $2$ while the half-perimeter of the convex hull of their union is $L+2$. Additivity holds instead at the level of the weighted cost of a product of shared indices:
$$
w\Bigl(\bigotimes_\kappa D_{I_\kappa}(d_\kappa)\Bigr)=\sum_\kappa\Delta(I_\kappa)\log_2 d_\kappa .
$$
This is the definition of $w$ for a product of shared indices; it is not the assertion $\Delta(\bigcup_\kappa I_\kappa)=\sum_\kappa\Delta(I_\kappa)$.

**Remark (cut capacity).** For a fixed finite graph, the cut capacity $c(S)=\sum_{e\in\partial S}w_e$ is a submodular function of $S$, and the greedy and polymatroid theorems of Edmonds apply to it. On a geometric placement the cut capacity is the quantity integrated over thresholds in the cut formula below; the half-perimeter is its Gaussian average over directions.

**Example (triangle).** For the unit equilateral triangle, $\Delta=3/2$ while each pair has distance $1$. A shared bit on all three vertices therefore costs $3/2$ bits per copy, against $1$ bit for a single wire; this is the elementary excess used in *Wire Capacity and the Two-Error Bound*.

## Summary

The half-perimeter $\Delta(I)$ is monotone, translation invariant and homogeneous of degree one; it is a diversity, not a submodular polymatroid rank function, and equals the Gaussian mean width $\sqrt{2/\pi}\,\mathbb E\max_{x\in I}g\cdot x$. It is the Gaussian average of cut ranks. The cost is additive for products of shared indices through $w(\bigotimes_\kappa D_{I_\kappa}(d_\kappa))=\sum_\kappa\Delta(I_\kappa)\log_2d_\kappa$, not through additivity of $\Delta$ on unions of convex hulls.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Delta(I)$ | Half-perimeter of $\operatorname{conv}I$ |
| $g$ | Standard Gaussian vector in $\mathbb R^2$ |
| $\operatorname{conv}I$ | Convex hull |
| cut capacity | Monotone submodular function of a cut set |
| $D_I(d)$ | Shared index on $I$ of size $d$ |

## Further Reading

- R. Tyrrell Rockafellar, *Convex Analysis* (Princeton University Press, 1970), for submodular and convex functions.
- Jack Edmonds, "Submodular functions, matroids, and certain polyhedra", in *Combinatorial Structures and their Applications* (1970), 69–87.
- Keith Ball, "An elementary introduction to modern convex geometry", in *Flavors of Geometry* (MSRI Publications, 1997).
- The corpus articles *Spectral Points and the Restriction Order* and *The Half-Perimeter Functional and the Sum Bound*.
