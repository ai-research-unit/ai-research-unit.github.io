# __Material Theory on Reduced Biquaternions: The Material Sector, Forms and Strata__

## Introduction

This is the lead article of the **Material Theory on Reduced Biquaternions**. It fixes the object every later article uses: the anti-fixed plane $A^{-}=iA^{+}$ of the bar involution, its real form and its (abelian) Lie structure, the two quadratic forms that survive there, the $N$-null cone and the four strata, and the congruence action. Everything is stated inside the algebra $A=\mathbb B_{\mathrm{red}}$; no model, no statistics.

**The results.**
1. **The material sector.** $A^{-}=iA^{+}=\{i x_+\Pi_{\mathrm{id},++}+i x_-\Pi_{\mathrm{id},--}:x_\pm\in\mathbb R\}$: the anti-fixed space of the bar; real dimension $2$; the complementary fixed plane $A^{+}=\mathbb R\Pi_{++}\oplus\mathbb R\Pi_{--}$ is the informational sector.
2. **The element and the conjugations.** The bar sends $\breve Q\mapsto\bar{\breve Q}$ fixing the idempotents; the star swaps the idempotents; both preserve $A^{-}$; the four sign patterns $(+,+)$, $(+,-)$, $(-,+)$, $(-,-)$ on the coordinates.
3. **The Lie algebra.** $A^{-}$ is abelian (the algebra is commutative): $[\breve Q,\breve R]=0$; $\dim_{\mathbb R}A^{-}=2$; no non-zero idempotent, no non-zero square-zero element.
4. **The forms.** On $A^{-}$: the two quadratics $F=x_+x_-$ (the quaternionic norm $N$) and $E=x_+^2+x_-^2$ (the Euclidean form); the polarizations; the signatures $(1,1)$ and $(2,0)$.
5. **The null cone.** $\mathcal N=\{x_+x_-=0\}$: the two coordinate rays $\mathbb R_{\ge0}$-multiples of $i\Pi_{++}$ and $i\Pi_{--}$: the zero-divisor rays of the algebra.
6. **The squaring map.** $s(\breve Q)=\breve Q^2=-x_+^2\Pi_{++}-x_-^2\Pi_{--}\in A^{+}$: the map from the material plane to the informational plane; the level sets of $N$ are the hyperbolas.
7. **The four strata of $N$-regularity and radiality.** (i) $N\ne0$; (ii) $N=0$ with one non-zero coordinate (the two rays); (iii) the origin; (iv) the radial split $x_+=x_-$.
8. **The congruence.** $\breve Q\mapsto \breve A\breve Q\breve A^{*}$ with $\breve A$ invertible: the group $(\mathbb C^{\times})^{2}$; the orbits are the coordinatewise modulus classes and the two ray types.
9. **The derivative and the Fourier transform.** The plane is $\mathbb R^{2}$: the derivative is the partial derivative, the d'Alembertian is $\partial_{x_+}\partial_{x_-}$ of the form $F$, the Fourier transform is the two-variable transform with Plancherel.
10. **The absence of a cone.** $A^{-}$ carries no positive cone, no idempotent and no square-zero element: these absences make it a separate theory, not a copy of the informational one.

**The warning.** The material sector of the reduced algebra is a 2-plane, not a 4-space: the two complex coordinates are the whole of it; the "components" $x_\pm$ are the idempotent coordinates, not the $\{1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$ coordinates.

**The boundaries.** The common object: *The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone*; the sectors: *The Two Sectors and the Exchange on the Reduced Biquaternion Algebra*; the general theory: *Material Theory: The General and the Finite-Dimensional Cases*.

**Notation.** $\breve Q=i x_+\Pi_{\mathrm{id},++}+i x_-\Pi_{\mathrm{id},--}$; $N=\operatorname{Re}(Q_+Q_-)$ on $A^{+}$ and $x_+x_-$ on $A^{-}$; $E=x_+^2+x_-^2$; $C_+$ the cone of $A^{+}$; $\tau$ the trace.

## The Element and the Conjugations

**Definition.** $A^{-}=\{\breve Q:\bar{\breve Q}=-\breve Q\}$; the coordinates $x_\pm$: $\breve Q=ix_+\Pi_{++}+ix_-\Pi_{--}$.

**Theorem (the conjugations).** The bar fixes the idempotents and sends $x_\pm\mapsto-x_\pm$; the star swaps the idempotents; the ts-conjugation is the product; on $A^{-}$ the four involutions act by the sign patterns $(+,-)$, $(-,+)$ and the swap.

*Proof.* Coordinatewise conjugation in $\mathbb C^{2}$ with the bar; the swap for the star.

## The Lie Algebra and the Forms

**Theorem (abelian and non-special).** $A^{-}$ is an abelian Lie algebra of dimension $2$; no non-zero element is idempotent; no non-zero element is square-zero.

*Proof.* $\breve Q\breve R=\breve R\breve Q$; $\breve Q^2=-x_+^2\Pi_{++}-x_-^2\Pi_{--}=0$ forces $x_\pm=0$; the idempotent equation $\breve Q^2=\breve Q$ has the real solutions only in $A^{+}$.

**Theorem (the forms).** On $A^{-}$: $N(\breve Q)=x_+x_-$, $E(\breve Q)=x_+^2+x_-^2$; the polarizations $N(\breve Q,\breve R)=\tfrac12(x_+y_-+x_-y_+)$ and $E(\breve Q,\breve R)=x_+y_++x_-y_-$; the signatures $(1,1)$ and $(2,0)$.

*Proof.* The quadratic forms in the two coordinates; the signature by the diagonalization $(x_++x_-)^2-(x_+-x_-)^2=4x_+x_-$.

## The Null Cone, the Squaring and the Strata

**Theorem (the null cone).** $\mathcal N=\{N=0\}=\{x_+=0\}\cup\{x_-=0\}$: the two coordinate rays of $i\Pi_{++}$ and $i\Pi_{--}$; these are the zero-divisor rays of the algebra.

*Proof.* $x_+x_-=0$; the zero divisors of $A$ are the elements with $q_+=0$ or $q_-=0$.

**Theorem (the squaring map).** $s:A^{-}\to A^{+}$, $s(\breve Q)=-x_+^2\Pi_{++}-x_-^2\Pi_{--}$: its image is the negative orthant of $A^{+}$; the fibres are the four sign patterns $(\pm x_+,\pm x_-)$; the squaring is two-to-one on each coordinate.

*Proof.* The squares of the coordinates.

**Definition (the four strata).** (i) the $N$-regular stratum $x_+x_-\ne0$; (ii) the two rays $x_\pm=0$, $x_\mp\ne0$; (iii) the origin; (iv) the radial split $x_+=x_-$ (and $x_+=-x_-$ for the Euclidean radiality).

*Proof.* The partition by the signs of $N$ and the coordinate equalities.

## The Congruence and the Analysis

**Theorem (the congruence).** For $\breve A=\breve A_+\Pi_{++}+\breve A_-\Pi_{--}$ invertible: $\breve A\breve Q\breve A^{*}$ acts on the coordinates by $x_\pm\mapsto|\breve A_\pm|^{2}x_\pm$; the group is $(\mathbb C^{\times})^{2}$; the orbits are the pairs of the coordinate moduli.

*Proof.* The coordinatewise multiplication; the star swaps the idempotents but the product is coordinatewise in $A$.

**Theorem (the derivative and the d'Alembertian).** On the plane $\mathbb R^{2}$ with the coordinates $(x_+,x_-)$: the derivative is $(\partial_+,\partial_-)$; the d'Alembertian of the form $N=x_+x_-$ is $\partial_+\partial_-N=1$; the Laplace operator of $E$ is $\partial_+^2+\partial_-^2E=2$.

*Proof.* The partial derivatives.

**Theorem (the Fourier transform).** $\hat f(\xi)=\int_{\mathbb R^{2}}e^{-i(x_+\xi_++x_-\xi_-)}f\,dx_+dx_-$; Plancherel $\|f\|_2=\|\hat f\|_2$; the transform of the product is the convolution in the two coordinates.

*Proof.* The two-variable Fourier transform; Fubini.

## Summary

| object | reduced |
|---|---|
| material sector | $A^{-}=\{ix_+\Pi_{++}+ix_-\Pi_{--}\}\cong\mathbb R^{2}$ |
| Lie algebra | abelian, $\dim2$; no idempotent, no square-zero |
| forms | $N=x_+x_-$ (signature $(1,1)$), $E=x_+^2+x_-^2$ (signature $(2,0)$) |
| null cone | the two coordinate rays |
| squaring | $-x_+^2\Pi_{++}-x_-^2\Pi_{--}\in A^{+}$; four signs |
| congruence | $(\mathbb C^{\times})^{2}$; orbits = coordinate moduli |
| analysis | $\partial_\pm$, $\partial_+\partial_-$, two-variable Fourier |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $A^{-}$ | the material sector | this article |
| $x_\pm$ | the material coordinates | this article |
| $N,E$ | the two quadratics | this article |

## Further Reading

- [The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone](the-common-object-on-the-reduced-biquaternion-algebra-space-star-forms-trace-and-cone.html), for the conventions.
- [The Two Sectors and the Exchange on the Reduced Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-reduced-biquaternion-algebra.html), for the sectors.
- [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html), for the general theory.
