# __The Flat Kähler Structure of $\mathbb{C}^4$__

## Introduction

The complex space $\mathbb{C}^4$ carries its standard Hermitian metric
$$
g=\sum_\mu(dq_\mu^2+d{q'_\mu}^2)=\sum_\mu dQ_\mu\,d\bar Q_\mu,
$$
its standard complex structure $J$ (multiplication by $i$), and its standard symplectic form
$$
\omega=\sum_\mu dq_\mu\wedge dq'_\mu=\frac{i}{2}\sum_\mu dQ_\mu\wedge d\bar Q_\mu.
$$
The triple $(g,J,\omega)$ is a **Kähler structure**, and it is flat: the Riemann curvature, the Ricci curvature and the holonomy are all zero. The flat model is the local model of every Kähler manifold, and it is the unique complete simply connected flat Kähler manifold of complex dimension four.

This article treats the Hermitian metric, the complex structure, the Kähler form, the Kähler potential, the flatness and the holonomy, the holomorphic volume form and the comparison with the ball and the projective space. The complex structure is *Complex Structure and Complex Manifolds*; the Hermitian form on $\mathbb{C}^4$ is *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*; the ball and the projective space are *The Ball and the Bicylinder in $\mathbb{C}^4$* and *The Complex Projective Space $\mathbb{CP}^3$*; the general Kähler theory is *Kähler Manifolds*. The dimension-two analogue is *The Flat Kähler Structure of $\mathbb{C}^2$*.

**$\mathbb{C}^4$ is the flat Kähler manifold of complex dimension four: $g$, $J$ and $\omega$ are constant in the standard coordinates, the curvature vanishes, and the holonomy group is trivial.**

## The Hermitian Metric and the Complex Structure

**The Euclidean metric and the standard complex structure are compatible: $J$ is orthogonal and $g(JQ,JR)=g(Q,R)$, and the Hermitian form is $\langle Q,R\rangle=g(Q,R)+ig(Q,JR)$.**

**Definition.** In the real coordinates $Q_\mu=q_\mu+iq'_\mu$, define
$$
J\frac{\partial}{\partial q_\mu}=\frac{\partial}{\partial q'_\mu},\qquad
J\frac{\partial}{\partial q'_\mu}=-\frac{\partial}{\partial q_\mu},
\qquad J^2=-\mathrm{Id}.
$$

**Proposition (compatibility).** The metric $g$ is $J$-invariant, $g(JX,JY)=g(X,Y)$, and the **fundamental two-form** $\omega(X,Y)=g(JX,Y)$ is
$$
\omega=\sum_\mu dq_\mu\wedge dq'_\mu=\frac{i}{2}\sum_\mu dQ_\mu\wedge d\bar Q_\mu.
$$
The Hermitian form is $\langle Q,R\rangle=g(Q,R)+ig(Q,JR)=\sum_\mu Q_\mu\bar R_\mu$.

*Proof.* The $J$-invariance is immediate from $J\partial_{q_\mu}=\partial_{q'_\mu}$ and $J\partial_{q'_\mu}=-\partial_{q_\mu}$. For $\omega$, compute $\omega(\partial_{q_\mu},\partial_{q'_\mu})=g(\partial_{q'_\mu},\partial_{q'_\mu})=1$ and $\omega(\partial_{q'_\mu},\partial_{q_\mu})=-1$; all other components vanish. The complex expression follows from $dQ_\mu\wedge d\bar Q_\mu=-2i\,dq_\mu\wedge dq'_\mu$.

**Remark (the type).** The form $\omega$ is real, closed, non-degenerate and of type $(1,1)$; it is the Kähler form. **The pair $(J,\omega)$ determines $g$ by $g(X,Y)=\omega(X,JY)$; the Kähler structure is the single real datum $\omega$ with the compatible $J$.**

## The Kähler Potential

**The Kähler form is $\omega=i\partial\bar\partial\digamma_{\mathrm{map}}$ with $\digamma_{\mathrm{map}}(Q)=\frac12\lVert Q\rVert^2$; the potential is strictly plurisubharmonic and globally defined.**

**Definition.** The **Kähler potential** of the flat metric is
$$
\digamma_{\mathrm{map}}(Q)=\frac12\sum_\mu\lvert Q_\mu\rvert^2=\frac12\lVert Q\rVert^2.
$$

**Proposition (the potential).** $\omega=i\partial\bar\partial\digamma_{\mathrm{map}}$ and the Kähler metric has components $g_{\mu\bar\nu}=\partial^2\digamma_{\mathrm{map}}/\partial Q_\mu\partial\bar Q_\nu=\frac12\delta_{\mu\nu}$ in the convention of the next proof.

*Proof.* $\partial\bar\partial\lvert Q_\mu\rvert^2=dQ_\mu\wedge d\bar Q_\mu$, so $i\partial\bar\partial\digamma_{\mathrm{map}}=\frac{i}{2}\sum dQ_\mu\wedge d\bar Q_\mu=\omega$. The mixed second derivative of $\frac12\lvert Q_\mu\rvert^2$ is $\frac12$, so in the convention $g_{\mu\bar\nu}=\partial^2\digamma_{\mathrm{map}}/\partial Q_\mu\partial\bar Q_\nu$ the component is $\frac12\delta_{\mu\nu}$, and the real metric is $2\sum g_{\mu\bar\nu}\,dQ_\mu d\bar Q_\nu=\sum_\mu(dq_\mu^2+d{q'_\mu}^2)$; the metric is constant and positive definite.

**Proposition (the Kähler condition).** $d\omega=0$ and $J$ is parallel with respect to the Levi-Civita connection; $(g,J,\omega)$ is a Kähler structure.

*Proof.* $\omega$ has constant coefficients, so $d\omega=0$. The Levi-Civita connection of a constant Euclidean metric has zero Christoffel symbols in the real coordinates, so $\nabla J=0$ because $J$ is constant. A Hermitian metric whose fundamental form is closed is Kähler.

## Flatness and Holonomy

**The curvature of the flat metric is zero; the Levi-Civita connection is the trivial connection, the holonomy is trivial, and the exponential map is the identity.**

**Theorem (the curvature).** The Riemann curvature tensor of $g$, the Ricci tensor and the scalar curvature vanish identically. The Levi-Civita connection in the standard real coordinates is
$$
\nabla_{\partial/\partial x_a}\frac{\partial}{\partial x_b}=0,
$$
so parallel transport is the identity and the holonomy group is trivial.

*Proof.* The metric components are constant in the real coordinates $x_a$ ($a=1,\dots,8$); the Christoffel symbols $\Gamma^c_{ab}=\frac12g^{cd}(\partial_a g_{bd}+\partial_b g_{ad}-\partial_d g_{ab})$ vanish, hence the connection is flat and its curvature is zero. The holonomy of the trivial connection is trivial.

**Corollary (the exponential map and geodesics).** The geodesics are the real affine lines $Q(s)=Q_0+sV$ with $V\in\mathbb{C}^4$; the exponential map at $Q_0$ is $V\mapsto Q_0+V$, a diffeomorphism onto $\mathbb{C}^4$.

*Proof.* A curve with constant velocity has zero acceleration in the trivial connection; conversely the geodesic equation forces constant velocity.

**Remark (the Kähler identities).** On a Kähler manifold the operators $\partial,\bar\partial,\partial^*,\bar\partial^*$ satisfy the Kähler identities; on the flat model the operators have constant coefficients and reduce to the polynomial identities of the exterior algebra on $\mathbb{C}^4$. **The Dolbeault cohomology of $\mathbb{C}^4$ is concentrated in degree zero on holomorphic forms, and the Hodge decomposition is the ordinary Fourier decomposition; the Kähler identities are exact and involve no curvature terms.**

## The Holomorphic Volume Form

**The flat Kähler manifold has a parallel holomorphic volume form; the canonical bundle is trivial and the first Chern class vanishes.**

**Definition.** The **holomorphic volume form** is
$$
\Omega=dQ_t\wedge dQ_x\wedge dQ_y\wedge dQ_z.
$$

**Proposition (the volume form).** $\Omega$ is holomorphic, nowhere vanishing, and parallel with respect to the Levi-Civita connection; its norm is constant in the metric $g$. Its real volume form is proportional to
$$
\frac{i^4}{2^4}\Omega\wedge\bar\Omega=dq_t\wedge dq'_t\wedge\cdots\wedge dq_z\wedge dq'_z,
$$
the Lebesgue measure of $\mathbb{C}^4$.

*Proof.* $\Omega$ has constant coefficients and is therefore holomorphic and parallel; the complex volume form is related to the real volume form by the standard factor, and the factor $\frac{i^4}{2^4}=\frac1{16}$ is a normalisation. The canonical bundle is generated by $\Omega$, hence is trivial, and its Chern class $c_1=-c_1(K)=0$.

**Remark (Calabi–Yau and hyperkähler).** A flat Kähler metric has trivial Ricci curvature and holonomy contained in $\mathrm{SU}(4)$; the holonomy is in fact trivial, so $\mathbb{C}^4$ is a Calabi–Yau manifold in the weak sense (trivial canonical bundle, Ricci-flat) and, with additional structures, the flat hyperkähler model. **The holonomy of $\mathbb{C}^4$ is trivial, while a general Calabi–Yau fourfold has holonomy $\mathrm{SU}(4)$; the flat model is the degeneration in which all curvature is removed.**

## Comparison with the Ball and the Projective Space

**The flat metric is not the Bergman metric of the ball, nor the Fubini–Study metric of the projective space; the three are the model metrics of zero, negative and positive holomorphic sectional curvature.**

**Proposition (the three models).** The following three Kähler metrics on complex dimension four have constant holomorphic sectional curvature:
1. the flat metric $g$ on $\mathbb{C}^4$, with curvature $0$;
2. the Bergman metric on the unit ball $B^4$, a constant multiple of the complex hyperbolic metric, with negative curvature;
3. the Fubini–Study metric on $\mathbb{CP}^3$, with positive curvature.

*Proof.* The flat metric is constant in the standard coordinates. The Bergman metric of the ball is invariant under $\mathrm{PU}(4,1)$ and is proportional to the complex hyperbolic metric, which has negative constant holomorphic sectional curvature. The Fubini–Study metric is homogeneous under $\mathrm{PU}(4)$ and has positive constant holomorphic sectional curvature. The details are in *The Ball and the Bicylinder in $\mathbb{C}^4$* and *The Complex Projective Space $\mathbb{CP}^3$*.

**Remark (the sign of the curvature).** The three model spaces are the complex space forms of complex dimension four: $\mathbb{C}^4$ (zero), $B^4$ (negative) and $\mathbb{CP}^3$ (positive). **A complete simply connected complex space form of dimension at least two is one of these three up to holomorphic isometry**; the holomorphic isometry group of the flat model is the affine unitary group $\mathbb{C}^4\rtimes\mathrm{U}(4)$, of real dimension $8+16=24$, while the ball has $\mathrm{PU}(4,1)$ of dimension $24$ and the projective space has $\mathrm{PU}(4)$ of dimension $15$.

**Remark (the flat metric is not complete on the ball).** The flat metric of $\mathbb{C}^4$ restricts to the ball and is incomplete there; the Bergman metric is the complete metric of negative constant holomorphic sectional curvature. **The flat and hyperbolic models agree infinitesimally at the origin and differ in curvature; the flat metric is not the Bergman metric of the ball.**

## Summary

- The standard metric $g=\sum(dq_\mu^2+d{q'_\mu}^2)$, complex structure $J$ and Kähler form $\omega=\sum dq_\mu\wedge dq'_\mu$ make $\mathbb{C}^4$ a flat Kähler manifold of complex dimension four.
- The Kähler potential is $\digamma_{\mathrm{map}}=\frac12\lVert Q\rVert^2$, with $\omega=i\partial\bar\partial\digamma_{\mathrm{map}}$ and constant positive-definite metric.
- The curvature, Ricci curvature and scalar curvature vanish; the connection is trivial, geodesics are affine lines, the holonomy is trivial and the exponential map is the identity.
- The holomorphic volume form $\Omega=dQ_t\wedge dQ_x\wedge dQ_y\wedge dQ_z$ is parallel and nowhere vanishing; the canonical bundle is trivial and $c_1=0$.
- $\mathbb{C}^4$ is the zero-curvature complex space form of complex dimension four; the ball and $\mathbb{CP}^3$ are the negative and positive ones. The holomorphic isometry group of the flat model is $\mathbb{C}^4\rtimes\mathrm{U}(4)$, of real dimension $24$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $g$ | the flat Euclidean metric on $\mathbb{C}^4$ |
| $J$ | the standard complex structure |
| $\omega$ | the Kähler form, $\omega(X,Y)=g(JX,Y)$ |
| $\digamma_{\mathrm{map}}=\frac12\lVert Q\rVert^2$ | the Kähler potential |
| $\Omega=dQ_t\wedge dQ_x\wedge dQ_y\wedge dQ_z$ | the holomorphic volume form |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the forms.
- [The Ball and the Bicylinder in $\mathbb{C}^4$](the-ball-and-the-bicylinder-in-c4.html), for the negative-curvature model.
- [The Complex Projective Space $\mathbb{CP}^3$](the-complex-projective-space-cp3.html), for the positive-curvature model.
- [Kähler Manifolds](kahler-manifolds-and-the-hermitian-form.html), for the general theory.
- [The Flat Kähler Structure of $\mathbb{C}^2$](the-flat-kahler-structure-of-c2.html), for the dimension-two analogue.
