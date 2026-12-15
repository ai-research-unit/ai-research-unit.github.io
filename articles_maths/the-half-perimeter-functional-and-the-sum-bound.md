# __The Half-Perimeter Functional and the Sum Bound__

## Introduction

For a finite set $I$ of points in the Euclidean plane, let $\Delta(I)$ be half the perimeter of the convex hull of $I$, with length for a segment and zero for a point. Placing the shared index $D_I(d)$ on $I$ gives the functional $H(D_I(d))=\Delta(I)\log_2 d$. This article defines the half-perimeter functional on placements, records its dilation law and its moving-one-index estimate, and states the sum bound at the geometric scale. The general spectral points and the restriction order are in *Spectral Points and the Restriction Order*; the diversity and mean-width properties of $\Delta$ are in *Submodular Spectral Functionals and the Half-Perimeter*.

## The half-perimeter functional

Let $I\subset\mathbb R^2$ be a finite point set with $\Delta(I)>0$, and let $D_I(d)$ be the shared index on $I$ of size $d$. Define

$$
H(D_I(d))=\Delta(I)\log_2 d,
$$

and extend $H$ to placements on $I$ by multiplicativity under tensor products, additivity under direct sums on separate blocks, and invariance under adjoining or deleting a trivial factor on $I\setminus J$. On $I$ with $\Delta(I)>0$ one writes

$$
H(T)=\Delta(I)\log_2\varphi_I(T),
$$

where $\varphi_I$ is a normalised spectral point with $\varphi_I(D_I(d))=d$ and $\varphi_I(X)=1$ on each nonzero simple tensor. The **half-perimeter functional** is the pointwise supremum of such $H$ over all spectral systems on a set.

**Proposition (monotonicity and dilation).** If $J\subseteq I$ and $T$ is supported on $J$ with trivial factors on $I\setminus J$, then $H(T)\le H(T\otimes1_{I\setminus J})$, and for $t>0$ the dilated placement $tI$ satisfies $H(tI)=\Delta(tI)\log_2 d=t\Delta(I)\log_2 d$. The moving-one-index estimate is

$$
\bigl|H(T)-H(T')\bigr|\le\sum_i d(x_i,y_i)\log_2 q_i
$$

when the index of size $q_i$ is moved from $x_i$ to $y_i$.

## The sum bound

The general sum rule of *Spectral Points and the Restriction Order* with scale $a=\Delta(I)$ gives the following geometric form. For $m$ tensors with the same output placement,

$$
H\Bigl(\sum_{j=1}^mT_j\Bigr)\le\max_jH(T_j)+\Delta(I)\log_2m .
$$

The bound follows from additivity of the spectral point on the direct sum of the summands and monotonicity under the restriction that maps the blocks to the common output. It is the sum rule used by the trace argument.

## Summary

On a finite planar point set $I$, half the perimeter of $\operatorname{conv}(I)$ normalises the functional $H(D_I(d))=\Delta(I)\log_2 d$. The functional is monotone under restriction, homogeneous under dilation, satisfies the moving-one-index estimate, and obeys the geometric sum bound $H(\sum_jT_j)\le\max_jH(T_j)+\Delta(I)\log_2m$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $I$ | Finite planar point set |
| $\Delta(I)$ | Half-perimeter of $\operatorname{conv}(I)$ |
| $D_I(d)$ | Shared index on $I$ |
| $\varphi_I$ | Normalised spectral point |
| $H$ | Half-perimeter functional $\Delta(I)\log_2\varphi_I$ |

## Further Reading

- R. Tyrrell Rockafellar, *Convex Analysis* (Princeton University Press, 1970), for convex hulls and convex functions.
- Keith Ball, "An elementary introduction to modern convex geometry", in *Flavors of Geometry* (MSRI Publications, 1997).
- The corpus articles *Spectral Points and the Restriction Order* and *Submodular Spectral Functionals and the Half-Perimeter*.
