# __The Strata on the Material Layer at a Declared Axis: The Four Cells in the Plane__

## Introduction

The material sector is cut into four cells by two predicates, N-regularity $N\neq0$ and radiality $B^{2}\neq0$. At a declared axis the sector contains a plane, the material layer $\mathcal M_{\vec u_{\mathrm r}}=\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$, on which both predicates become sums of squares and both cells become elementary regions of the plane. This article restricts the four cells to the layer.

**Question.** What are the four cells in the coordinates of the layer, of which dimension, and with how many components? Which layer element lies in which cell?

**Answer.** With $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$,
$$
B^{2}=b^{2},\qquad N=-a^{2}+b^{2},
$$
so radiality is $b\neq0$ and N-regularity is $\lvert a\rvert\neq\lvert b\rvert$. The four cells meet the layer in dimensions $2,1,1,0$: the open cell in the complement of a line and two bisectors, the N-null cone in four rays, the N-regular non-radial cell in the punctured imaginary scalar line — the centre, which lies in every layer — and the N-null non-radial cell in the origin alone.

## The Two Predicates in the Coordinates of the Layer

**Proposition (the predicates).** For $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ with $a,b\in\mathbb R$,
$$
B^{2}=b^{2},\qquad N=-a^{2}+b^{2},\qquad \text{radial}\iff b\neq0,\qquad N\text{-null}\iff\lvert a\rvert=\lvert b\rvert .
$$
*Proof.* $\vec Q=b\vec u_{\mathrm r}$ real, so $B^{2}=b^{2}\lvert\vec u_{\mathrm r}\rvert^{2}=b^{2}$; $Q_t=ia$ gives $N=Q_t^{2}+B^{2}=-a^{2}+b^{2}$. The two equivalences follow because $b$ and $a,b$ are real.

**Remark (a sum of squares and a difference).** On the layer radiality is a square and never a complex condition: there are no non-zero non-radial directions inside the layer except the scalar line. The four strata on the layer are therefore the four sign patterns of the pair $(b^{2},-a^{2}+b^{2})$.

## The Four Cells in the Plane

**Theorem (the layer meets the four cells).** With $\Sigma_{ij}$ the cell of N-regularity $i$ and radiality $j$,
$$
\begin{aligned}
\Sigma_{11}\cap\mathcal M_{\vec u_{\mathrm r}}&=\{(a,b):b\neq0,\ \lvert a\rvert\neq\lvert b\rvert\}, &&\dim_{\mathbb R}=2,\ 6\ \text{components},\\
\Sigma_{01}\cap\mathcal M_{\vec u_{\mathrm r}}&=\{a(ie_t\pm\vec u_{\mathrm r}):a\neq0\}, &&\dim_{\mathbb R}=1,\ 4\ \text{components},\\
\Sigma_{10}\cap\mathcal M_{\vec u_{\mathrm r}}&=\{a\,ie_t:a\neq0\}, &&\dim_{\mathbb R}=1,\ 2\ \text{components},\\
\Sigma_{00}\cap\mathcal M_{\vec u_{\mathrm r}}&=\{0\}, &&\dim_{\mathbb R}=0,\ 1\ \text{component}.
\end{aligned}
$$
*Proof.* The first: $b\neq0$ removes the line $b=0$, and $\lvert a\rvert=\lvert b\rvert$ removes the two bisectors; the complement splits into the two waists $\lvert b\rvert>\lvert a\rvert$ with $b>0$ and $b<0$ (both with $N>0$) and the four open quarters $\lvert a\rvert>\lvert b\rvert$ (two for each sign of $b$, both with $N<0$), hence six components. The second: $N=0$ gives $b=\pm a$, and $b=\pm a\neq0$ is four open rays. The third: $b=0$ and $N=-a^{2}\neq0$ gives the punctured line. The fourth: $N=0$ and $b=0$ forces $a=0$.

| cell | the condition on $(a,b)$ | the set | dim | components |
|---|---|---:|---:|
| $\Sigma_{11}$ | $b\neq0,\ \lvert a\rvert\neq\lvert b\rvert$ | the complement of the line $b=0$ and the two bisectors | $2$ | $6$ ($2$ with $N>0$, $4$ with $N<0$) |
| $\Sigma_{01}$ | $\lvert a\rvert=\lvert b\rvert\neq0$ | four rays, the null cone of the plane | $1$ | $4$ |
| $\Sigma_{10}$ | $b=0,\ a\neq0$ | the punctured imaginary scalar line | $1$ | $2$ |
| $\Sigma_{00}$ | $a=b=0$ | the origin | $0$ | $1$ |

**Remark (the four rays).** $\Sigma_{01}\cap\mathcal M_{\vec u_{\mathrm r}}$ consists of the two future rays $i\tilde\Pi_{\mathrm{id},\pm\pm}=\pm\tfrac12(ie_t\mp\vec u_{\mathrm r})$ and their negatives; each ray is $i$ times a positive multiple of a rank-one projector.

**Remark (the centre in every layer).** The punctured line $\Sigma_{10}\cap\mathcal M_{\vec u_{\mathrm r}}=i\mathbb R e_t\setminus\{0\}$ does not depend on the axis: by the intersection theorem of the previous article, $\mathcal M_{\vec u}\cap\mathcal M_{\vec v}=i\mathbb R e_t$ for $\vec v\neq\pm\vec u$, so the third cell of the layer is the same in every layer. This is the material counterpart of the scalar line $\mathbb C e_t$, which lies in every context.

## The Family Is One Unitary Orbit; the Congruence Moves the Layer

**Proposition (the unitary part acts on the family).** For a unitary $\tilde U$ with $\tilde U(i\vec u_{\mathrm r})\tilde U^{*}=i(R\vec u_{\mathrm r})$, $R\in SO(3)$, one has $\tilde U\mathcal M_{\vec u_{\mathrm r}}\tilde U^{*}=\mathcal M_{R\vec u_{\mathrm r}}$. The family $\{\mathcal M_{\vec u_{\mathrm r}}\}$ is a single orbit of the unitary group, with stabiliser $\mathbb T^{2}\rtimes\mathbb Z_{2}$.
*Proof.* A unitary conjugation preserves the star and hence both sectors; it carries $\mathbb A_{\vec u_{\mathrm r}}$ to $\mathbb A_{R\vec u_{\mathrm r}}$, so it carries the intersection with $\mathbb B_\Phi$ to the intersection; the transitivity is the transitivity of the rotations on the sphere of the axes.

**Proposition (the congruence does not preserve the family).** A congruence with $\lvert N(\tilde Q)\rvert=1$ preserves $N$ and moves radiality, and it need not carry a layer to a layer. The boost $\tilde Q=\cosh\theta\,e_t+i\sinh\theta\,\vec e_z$ at the axis $\vec u_{\mathrm r}=\vec e_x$ gives
$$
\mathrm{Sd}_{\tilde Q}(ie_t)=i\cosh 2\theta\,e_t-\sinh 2\theta\,\vec e_z,\qquad
\mathrm{Sd}_{\tilde Q}(\vec e_x)=\vec e_x,
$$
and the image plane $\operatorname{span}_{\mathbb R}\{i\cosh2\theta\,e_t-\sinh2\theta\,\vec e_z,\ \vec e_x\}$ is not a layer: it does not contain $i\mathbb R e_t$ and it is not abelian, $[\,i\cosh2\theta\,e_t-\sinh2\theta\,\vec e_z,\vec e_x\,]=-2\sinh2\theta\,\vec e_y\neq0$.
*Proof.* $\tilde Q$ is Hermitian with $\tilde Q^{2}=(\cosh^{2}\theta+\sinh^{2}\theta)e_t+2i\cosh\theta\sinh\theta\,\vec e_z$, so $\mathrm{Sd}_{\tilde Q}(ie_t)=i\tilde Q^{2}$; $\vec e_x$ anticommutes with $\vec e_z$ and the two signs cancel, giving $\mathrm{Sd}_{\tilde Q}(\vec e_x)=\vec e_x$. The last display is the bracket $[\vec e_z,\vec e_x]=2\vec e_y$.

**Remark.** The restriction of a cell to the layer is therefore a coordinate statement, not an invariant one; the invariant statement is the level set of $N$, which the layer meets in the conic $-a^{2}+b^{2}=c$, a hyperbola for $c\neq0$ and a pair of lines for $c=0$.

## Summary

- On the layer $B^{2}=b^{2}$ and $N=-a^{2}+b^{2}$; radiality is $b\neq0$, N-nullness is $\lvert a\rvert=\lvert b\rvert$.
- The four cells meet the layer in dimensions $2,1,1,0$ with $6,4,2,1$ components.
- The N-regular non-radial cell of the layer is the punctured imaginary scalar line $i\mathbb R e_t\setminus\{0\}$ and is the same in every layer; the N-null radial cell is the four rays $\pm i\tilde\Pi_{\mathrm{id},\pm\pm}$.
- The unitary group carries the family of layers transitively, with stabiliser $\mathbb T^{2}\rtimes\mathbb Z_{2}$; a general congruence preserves $N$, moves radiality and does not carry a layer to a layer. The cells are coordinate statements on the layer; the level sets of $N$ are the invariant ones.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal M_{\vec u_{\mathrm r}}$ | the material layer $\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$ |
| $\Sigma_{ij}$ | the cell of N-regularity $i$ and radiality $j$ |
| $\mathcal N_\Phi$ | the $N$-null cone of $\mathbb B_\Phi$ |
| $\mathrm{Sd}_{\tilde Q}$ | the congruence $\tilde Q_1\mapsto\tilde Q\tilde Q_1\tilde Q^{*}$ |
| $\tilde\Pi_{\mathrm{id},\pm\pm}$ | the two projectors $\tfrac12(e_t\pm i\vec u_{\mathrm r})$ |

## Further Reading

- [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html), the sector and the two predicates.
- [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html), the four cells of the sector.
- [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html), where the congruence is shown to preserve $N$ and to move radiality.
- [The Material Layer at a Declared Axis: The Plane, the Two Rays and the Cartan Subalgebra](the-material-layer-at-a-declared-axis-the-plane-the-two-rays-and-the-cartan-subalgebra.html), the layer and its two rays.
- [The Reduced Material Theory on Biquaternions: A Declared Axis and Its Material Layer](the-reduced-material-theory-on-biquaternions-a-declared-axis-and-its-material-layer.html), the section lead.
- [The Four Strata of N-Regularity and Radiality in the Material Sector](the-four-strata-of-n-regularity-and-radiality-in-the-material-sector.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
