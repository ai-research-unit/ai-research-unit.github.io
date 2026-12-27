# __The Flat Kähler Structure of $\mathbb{C}^{3}$__

## Introduction

This article treats the flat Kähler structure of $\mathbb{C}^{3}$: the complex structure $J$, the standard Hermitian metric, the Kähler form $\Omega=\frac{i}{2}\sum_{j=1}^{3}dQ_{j}\wedge d\bar Q_{j}$, the vanishing of the curvature, and the holomorphic isometry group $\mathbb{C}^{3}\rtimes\mathrm{U}(3)$. The space is *The Complex Three-Dimensional Space*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*; the group is *The Classical Groups of $\mathbb{C}^{3}$*. The general theory is *Kähler Manifolds* and *Flat Kähler Manifolds*.

**The Euclidean metric of $\mathbb{R}^{6}$ is Kähler for the complex structure $J$, with constant Kähler form; the holomorphic isometry group is $\mathbb{C}^{3}\rtimes\mathrm{U}(3)$, and the curvature vanishes identically.**

## Complex Structure, Metric and Kähler Form

**The complex structure $J(Q)=iQ$ is orthogonal for the Euclidean metric, and the associated $2$-form is $\Omega=\frac i2\sum_{j}dQ_{j}\wedge d\bar Q_{j}$.**

**Definition.** On $\mathbb{C}^{3}$ let $J(Q)=iQ$, so $J^{2}=-I$. The **Hermitian metric** is $h(U,V)=H(U,V)=\sum_{j=1}^{3}U_{j}\bar V_{j}$, the **Riemannian metric** is $g=\operatorname{Re}H$, and the **Kähler form** is
$$
\Omega(U,V)=g(JU,V)=\operatorname{Im}H(U,V)=\frac{i}{2}\sum_{j=1}^{3}dQ_{j}\wedge d\bar Q_{j}.
$$

**Proposition (the Kähler condition).** $\Omega$ is a nondegenerate real $2$-form of type $(1,1)$ and $d\Omega=0$, because its coefficients are constant. The triple $(J,g,\Omega)$ is a Kähler structure on $\mathbb{C}^{3}$.

*Proof.* The form is constant in the standard coordinates, hence closed; $\Omega^{3}$ is a nonzero volume form, hence $\Omega$ is nondegenerate; the compatibility $g(JU,JV)=g(U,V)$ holds by the Hermitian property of $H$.

## Curvature and Holomorphic Isometries

**The Kähler metric is flat with zero curvature; the holomorphic isometries are the maps $Q\mapsto AQ+b$ with $A\in\mathrm{U}(3)$.**

**Theorem (flatness).** $\mathbb{C}^{3}$ has Kähler potential $\digamma_{\mathrm{map}}(Q)=\frac12\sum_{j}\lvert Q_{j}\rvert^{2}$, with $\Omega=i\partial\bar\partial\digamma_{\mathrm{map}}$, and its Riemann, Ricci and scalar curvatures vanish identically.

*Proof.* The metric coefficients in the coordinates $Q_{j}$ are constant, so all derivatives of the metric vanish and the curvature tensors are zero; the potential identity follows by computing $\partial\bar\partial\lvert Q_{j}\rvert^{2}=dQ_{j}\wedge d\bar Q_{j}$.

**Theorem (the holomorphic isometry group).** Every holomorphic isometry of $\mathbb{C}^{3}$ has the form
$$
Q\longmapsto AQ+b,\qquad A\in\mathrm{U}(3),\quad b\in\mathbb{C}^{3},
$$
and conversely every such map is a holomorphic isometry. Hence
$$
\operatorname{Isom}_{\mathrm{hol}}(\mathbb{C}^{3})=\mathbb{C}^{3}\rtimes\mathrm{U}(3),
$$
of real dimension $6+9=15$.

*Proof.* Every isometry of $\mathbb{R}^{6}$ is affine, $Q\mapsto AQ+b$ with $A\in\mathrm{O}(6)$; holomorphy is the condition $TJ=JT$ with $J$ constant, which is equivalent to $A\in\mathrm{U}(3)$; the translation $b$ is arbitrary. Conversely such maps satisfy $T(JQ)=J(TQ)$ and preserve $g$.

## Summary

- $J(Q)=iQ$, $g=\operatorname{Re}H$ and $\Omega=\operatorname{Im}H=\frac i2\sum_{j}dQ_{j}\wedge d\bar Q_{j}$ define a Kähler structure on $\mathbb{C}^{3}$.
- $\Omega$ is constant, so $d\Omega=0$ and the curvature vanishes; the Kähler potential is $\digamma_{\mathrm{map}}=\frac12\lVert Q\rVert^{2}$.
- The holomorphic isometries are the maps $Q\mapsto AQ+b$ with $A\in\mathrm{U}(3)$, forming $\mathbb{C}^{3}\rtimes\mathrm{U}(3)$ of real dimension $15$.

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the coordinates and the metric.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c3.html), for $H$ and $\Omega$.
- [The Classical Groups of $\mathbb{C}^{3}$](the-classical-groups-of-c3.html), for $\mathrm{U}(3)$.
- *Kähler Manifolds*, for the general theory.
