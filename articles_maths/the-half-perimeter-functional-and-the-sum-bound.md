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
H(T)=\Delta(I)\log_2\sigma_I(T),
$$

where $\sigma_I$ is a normalised spectral point with $\sigma_I(D_I(d))=d$ and $\sigma_I(X)=1$ on each nonzero simple tensor. The **half-perimeter functional** is the pointwise supremum of such $H$ over all spectral systems on a set.

**Proposition (monotonicity and dilation).** If $J\subseteq I$ and $T$ is supported on $J$ with trivial factors on $I\setminus J$, then $H(T)\le H(T\otimes1_{I\setminus J})$, and for $t>0$ the dilated placement $tI$ satisfies $H(tI)=\Delta(tI)\log_2 d=t\Delta(I)\log_2 d$. The moving-one-index estimate is

$$
\bigl|H(T)-H(T')\bigr|\le\sum_{\imath} d(x_{\imath},y_{\imath})\log_2 q_{\imath}
$$

when the index of size $q_{\imath}$ is moved from $x_{\imath}$ to $y_{\imath}$.

## Readable labels and copying

A tensor on $A\cup B$ has a **readable label** on $A$ if the local spaces at each point of $A$ split into blocks indexed by $\jmath=1,\dots,q$ and the tensor has support only where block indices agree. Copying a readable label from $A$ to $A\cup B$ increases $H$ by at most
$$
(\Delta(A\cup B)-\Delta(A))\log_2q .
$$
For the blocks of a readable label, with weights $p_{\jmath}$ and conditional tensors $T_{\jmath}$,
$$
H(T)\ge\Delta(A)h(p)+\sum_{\jmath}p_{\jmath} H(T_{\jmath}),
\qquad
h(p)=-\sum_{\jmath}p_{\jmath}\log_2p_{\jmath} .
$$
Translations leave $H$ unchanged on a flat and dilations give homogeneity; the flat diagonal law identifies the diagonal value with the Gaussian mean width $\Delta$ (the Bryant–Tupper diversity).

## The sum bound

The general sum rule of *Spectral Points and the Restriction Order* with scale $a=\Delta(I)$ gives the following geometric form. For $m$ tensors with the same output placement,

$$
H\Bigl(\sum_{\jmath=1}^mT_{\jmath}\Bigr)\le\max_{\jmath}H(T_{\jmath})+\Delta(I)\log_2m .
$$

The bound follows from additivity of the spectral point on the direct sum of the summands and monotonicity under the restriction that maps the blocks to the common output. It is the sum rule used by the trace argument.

## Summary

On a finite planar point set $I$, half the perimeter of $\operatorname{conv}(I)$ normalises the functional $H(D_I(d))=\Delta(I)\log_2 d$. The functional is monotone under restriction, homogeneous under dilation, satisfies the moving-one-index estimate, and obeys the geometric sum bound $H(\sum_{\jmath}T_{\jmath})\le\max_{\jmath}H(T_{\jmath})+\Delta(I)\log_2m$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $I$ | Finite planar point set |
| $\Delta(I)$ | Half-perimeter of $\operatorname{conv}(I)$ |
| $D_I(d)$ | Shared index on $I$ |
| $\sigma_I$ | Normalised spectral point |
| $H$ | Half-perimeter functional $\Delta(I)\log_2\sigma_I$ |

## Further Reading

- R. Tyrrell Rockafellar, *Convex Analysis* (Princeton University Press, 1970), for convex hulls and convex functions.
- Keith Ball, "An elementary introduction to modern convex geometry", in *Flavors of Geometry* (MSRI Publications, 1997).
- The corpus articles *Spectral Points and the Restriction Order* and *Submodular Spectral Functionals and the Half-Perimeter*.
