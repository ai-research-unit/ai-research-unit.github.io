# __The Derivative, Regularity and the d'Alembertian in the Material Sector__

## Introduction

The material sector of the reduced biquaternion algebra is the plane $\mathbb R^{2}$ with the idempotent coordinates $(x_+,x_-)$. This article develops the differential calculus on it: the derivative, the regularity, the differential operators compatible with the algebra, and the d'Alembertian.

**The results.**
1. **The derivative.** For $f:A^{-}\to A$: $Df(\breve Q)\in\operatorname{Hom}_{\mathbb R}(A^{-},A)$ with the coordinates $(\partial_+,\partial_-)$; the derivative is the pair of the partial derivatives in the two coordinates.
2. **The regularity.** The two notions: the **holomorphic** regularity: $\partial_-f=0$ (the function of $Q_+$ alone) or $\partial_+f=0$ (of $Q_-$ alone); the general (smooth) regularity: the $C^{1}$ smoothness of $f$.
3. **The Cauchy–Riemann equations.** In the complex coordinate $Q_+$: $\partial_{x_+}u=\partial_{y_+}v$, $\partial_{x_+}v=-\partial_{y_+}u$ for the components along $\Pi_{++}$; the same in $Q_-$.
4. **The algebra of the regular functions.** A function regular in the idempotent sense is a pair $(f_+(Q_+),f_-(Q_-))$ of one-variable holomorphic functions evaluated at the two coordinates: the algebra $\mathcal O(\mathbb C)\oplus\mathcal O(\mathbb C)$.
5. **The derivative of the algebra's multiplication.** The product rule: $\partial(fg)=\partial f\,g+f\,\partial g$ coordinatewise; the derivation is the coordinatewise partial derivative.
6. **The d'Alembertian.** $\Box=\partial_+\partial_-$ on the material plane; the d'Alembertian of the form $N=-x_+x_-$: $\Box N=-1$; the d'Alembertian of the form $E=\tfrac12(x_+^2+x_-^2)$: $\Box E=0$ (the $E$ is the sum of the one-variable functions, $x_+^2+x_-^2$ has the mixed derivative zero).
7. **The wave equation.** $\Box f=0$: the general smooth solution $f(x_+,x_-)=f_1(x_+)+f_2(x_-)$; the d'Alembert solution of the equation $\partial_+\partial_-f=0$ is the sum of the two one-variable functions.
8. **The Laplaceans.** The Laplace operator $\Delta_+=\partial_+^2$ of the first coordinate; $\Delta_-=\partial_-^2$; the total $\Delta=\partial_+^2+\partial_-^2$; the harmonic functions of the plane: the harmonic polynomials of $E$ ($\Delta E=2$).
9. **The regularity and the strata.** The regularity is defined on the open sets of the plane; the change to the idempotent coordinates is a linear isometry and has no singular set; the points $x_\pm=0$ are the zeros of the coordinate $Q_\pm$.
10. **The interpretation.** The material plane has the two idempotent coordinates; the derivative is the pair of the partial derivatives; the regularity is the coordinatewise holomorphy; the d'Alembertian is the mixed derivative $\partial_+\partial_-$; the wave equation's solutions are the sums of the one-variable functions.

**The warning.** The "d'Alembertian" on the material plane is the mixed partial $\partial_+\partial_-$, not the wave operator $\partial_+^2-\partial_-^2$ of the Lorentz plane: the two coordinates are both "time-like" in the idempotent metric (the Euclidean form).

**The boundaries.** The lead: *Material Theory on Reduced Biquaternions: The Material Sector, Forms and Strata*; the forms: *The Forms, the Polarizations and the Norms in the Material Sector*; the general theory: *The Derivative, Regularity and the d'Alembertian in the Material Sector*.

**Notation.** $\partial_\pm$; $\Box=\partial_+\partial_-$; $\Delta=\partial_+^2+\partial_-^2$; $Q_\pm=ix_\pm$.

## The Derivative and the Regularity

**Definition.** $Df(\breve Q)=(\partial_+f,\partial_-f)$; the derivative is the pair of the partial derivatives in the coordinates $x_\pm$.

**Theorem (the Cauchy–Riemann equations).** For the component along $\Pi_{++}$: the holomorphy in $Q_+$ is $\partial_{x_+}u=\partial_{y_+}v$, $\partial_{x_+}v=-\partial_{y_+}u$; the component along $\Pi_{--}$ the same in $Q_-$; the function is regular iff its two idempotent components are holomorphic in their own variables.

*Proof.* The complex structure of the coordinate $\Pi_{++}$-component; the two coordinates are independent (the algebra is $\mathbb C\oplus\mathbb C$).

**Theorem (the algebra of the regular functions).** The regular functions form $\mathcal O(\mathbb C)\oplus\mathcal O(\mathbb C)$; the evaluation is $f\mapsto(f_+(Q_+),f_-(Q_-))$.

*Proof.* The direct product of the two one-variable algebras.

## The Operators and the d'Alembertian

**Theorem (the product rule).** $\partial_\pm(fg)=\partial_\pm f\,g+f\,\partial_\pm g$; the commutativity of the derivatives $\partial_+\partial_-=\partial_-\partial_+$.

*Proof.* The coordinatewise product in $A$; the Schwarz theorem.

**Theorem (the d'Alembertian).** $\Box=\partial_+\partial_-$; $\Box N=-1$ — $N=-x_+x_-$: $\partial_+\partial_-N=-1$; $\Box E=0$; $\Box(x_+x_-)=1$.

*Proof.* The mixed partials.

**Theorem (the wave equation).** The smooth solutions of $\Box f=0$ are $f(x_+,x_-)=f_1(x_+)+f_2(x_-)$.

*Proof.* $\partial_+\partial_-f=0$ implies $\partial_-f$ depends only on $x_-$ — $\partial_+(\partial_-f)=0$ so $\partial_-f=g(x_-)$, integrating $f=\int g+f_1(x_+)$.

## The Laplaceans and the Strata

**Theorem (the Laplaceans).** $\Delta_+E=1$, $\Delta_-E=1$, $\Delta E=2$; the harmonic polynomials of the plane are $x_+^2-x_-^2$, $x_+x_-$, and the linears.

*Proof.* The second derivatives; the harmonic quadratics.

**Theorem (the coordinate change).** The coordinates $(x_+,x_-)$ are the linear coordinates of the idempotent basis; the change from the real basis $(1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r})$ restricted to $A^{-}$ is linear and invertible: no singular set.

*Proof.* The linear change of basis; the determinant $2$.

## Summary

| object | reduced |
|---|---|
| derivative | $(\partial_+,\partial_-)$ |
| regularity | $\mathcal O(\mathbb C)\oplus\mathcal O(\mathbb C)$: coordinatewise holomorphy |
| Cauchy–Riemann | the standard pair in each coordinate |
| d'Alembertian | $\Box=\partial_+\partial_-$; $\Box N=-1$, $\Box E=0$ |
| wave equation | $f=f_1(x_+)+f_2(x_-)$ |
| Laplacian | $\Delta=\partial_+^2+\partial_-^2$; $\Delta E=2$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\Box$ | $\partial_+\partial_-$ | this article |
| $\Delta$ | $\partial_+^2+\partial_-^2$ | this article |

## Further Reading

- [Material Theory on Reduced Biquaternions: The Material Sector, Forms and Strata](material-theory-on-reduced-biquaternions-the-material-sector-forms-and-strata.html), for the lead.
- [The Forms, the Polarizations and the Norms in the Material Sector](the-forms-the-polarizations-and-the-norms-in-the-material-sector.html), for the forms.
- [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html), for the general theory.
