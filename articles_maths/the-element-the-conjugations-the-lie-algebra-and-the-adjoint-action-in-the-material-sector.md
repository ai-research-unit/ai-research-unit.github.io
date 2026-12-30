# __The Element, the Conjugations, the Lie Algebra and the Adjoint Action in the Material Sector__

## Introduction

This article develops the element of the material sector $A^{-}=iA^{+}$ of the reduced biquaternion algebra, the four conjugations acting on it, the Lie algebra structure and the adjoint action.

**The results.**
1. **The element.** $\breve Q=i x_+\Pi_{\mathrm{id},++}+i x_-\Pi_{\mathrm{id},--}$, $x_\pm\in\mathbb R$; the real basis $(i\Pi_{++},i\Pi_{--})$; $\dim_{\mathbb R}A^{-}=2$.
2. **The conjugations.** The bar fixes the idempotents and sends $x_\pm\mapsto-x_\pm$; the star swaps the idempotents ($x_+\leftrightarrow x_-$); the ts is the product $\mathrm{bar}\circ\mathrm{star}$: $(x_+,x_-)\mapsto(-x_-, -x_+)$; the four involutions of the Klein group act on the plane: identity, $\mathrm{bar}=(-,-)$ on the coefficients with the fixed idempotents, $\mathrm{star}=$ swap, $\mathrm{ts}=$ the negative swap.
3. **The Lie algebra.** The bracket is identically zero (the algebra is commutative): $A^{-}$ is the abelian Lie algebra $\mathbb R^{2}$; the centre is all of $A^{-}$; the derived algebra is $0$; $\operatorname{ad}=0$.
4. **The Jordan structure.** The Jordan product $\tfrac12(\breve Q\breve R+\breve R\breve Q)=\breve Q\breve R$ coincides with the associative product; the product of two material elements lies in $A^{+}$: $\breve Q\breve R=-x_+y_+\Pi_{++}-x_-y_-\Pi_{--}\in A^{+}$, so $A^{-}$ is not closed under it: the material plane is a Jordan pair partner to $A^{+}$.
5. **The idempotents and nilpotents.** No non-zero idempotent ($\breve Q^2=\breve Q$ forces $\breve Q\in A^{+}$); no non-zero square-zero ($\breve Q^2=0$ forces $x_\pm=0$); the minimal polynomial of $i\Pi_{++}$ is $t^2+1$.
6. **The adjoint action.** $\operatorname{ad}_{\breve Q}=0$ for all $\breve Q\in A^{-}$: the adjoint representation of the Lie algebra $A^{-}$ is trivial; the orbits of the adjoint action of $A^{-}$ are the singletons.
7. **The adjoint action of the group.** The invertible group of $A$ acting by the congruence $\breve Q\mapsto\breve A\breve Q\breve A^{*}$: the orbits of the material plane are the moduli classes; the "adjoint action" of the unitary group $\{\breve A:\breve A^{*}\breve A=1\}$: the diagonal torus $T^{2}$ acts by $x_\pm\mapsto|\breve A_\pm|^{2}x_\pm$; the orbits are the sign-quadrant classes.
8. **The Killing form.** The Killing form of the abelian Lie algebra is identically zero; the trace form $\tau(\breve Q\breve R)=-(x_+y_++x_-y_-)$ of the algebra is non-degenerate and negative definite on $A^{-}$ (the trace form's signature: the product $A^{-}\cdot A^{-}\subset A^{+}$).
9. **The exponential.** $\exp(\breve Q)=\cos x_+\Pi_{++}+\cos x_-\Pi_{--}+i\sin x_+\Pi_{++}+i\sin x_-\Pi_{--}$ (the coordinatewise exponential of the algebra $\mathbb C\oplus\mathbb C$); the exponential maps $A^{-}$ into the compact torus $U(1)^{2}$.
10. **The interpretation.** The material plane is the imaginary part of the split algebra; the Lie structure is trivial (abelian); the conjugations generate the Klein group; the adjoint action vanishes.

**The warning.** No non-commutative Lie-algebra structure lives in $A^{-}$: the bracket, the adjoint action and the Killing form are all zero; the Lie-theoretic content is in the group $U(1)^{2}$ (the exponential) and in the congruence, not in the bracket.

**The boundaries.** The lead: *Material Theory on Reduced Biquaternions: The Material Sector, Forms and Strata*; the forms: *The Forms, the Polarizations and the Norms in the Material Sector*; the general theory: *The Element, the Conjugations, the Lie Algebra and the Adjoint Action in the Material Sector*.

**Notation.** $x_\pm$; $\Pi_{\mathrm{id},\pm\pm}$; $\tau$; $\operatorname{ad}$; $\exp$.

## The Element and the Conjugations

**Theorem (the coordinates).** $\breve Q=ix_+\Pi_{++}+ix_-\Pi_{--}$; the real basis $(i\Pi_{++},i\Pi_{--})$; the bar is $-(x_+,x_-)$; the star is the swap $(x_-,x_+)$; the ts is $(-x_-, -x_+)$.

*Proof.* The coordinatewise conjugation and the swap in $\mathbb C^{2}$.

**Theorem (the orbits of the Klein group).** The four involutions generate the Klein four group; a generic point has the orbit of four points $\{\pm(x_+,x_-),\pm(x_-,x_+)\}$; the fixed points of the bar: the origin; of the star: $x_+=x_-$; of the ts: $x_+=-x_-$.

*Proof.* The sign and swap patterns.

## The Lie and Jordan Structure

**Theorem (abelian).** $[\breve Q,\breve R]=0$; $A^{-}$ is abelian; the derived algebra is $0$; the centre is $A^{-}$; the Killing form is $0$.

*Proof.* The commutativity of the algebra.

**Theorem (the Jordan product lands in $A^{+}$).** $\breve Q\breve R=-x_+y_+\Pi_{++}-x_-y_-\Pi_{--}\in A^{+}$; $A^{-}A^{-}\subset A^{+}$; $A^{+}A^{-}\subset A^{-}$; $A^{+}A^{+}\subset A^{+}$: the $\mathbb Z_2$ grading by the bar.

*Proof.* The multiplication table of the idempotents.

**Theorem (no idempotent and no nilpotent square-zero).** For $\breve Q=ix_+\Pi_{++}+ix_-\Pi_{--}\in A^{-}$: $\breve Q^2=\breve Q$, $\breve Q^2=-\breve Q$ and $\breve Q^2=0$ each force $x_\pm=0$, so $A^{-}$ contains no non-zero idempotent and no non-zero square-zero element; the minimal polynomial of the non-zero elements is $t^2+1$, $t^4+1$, …; the algebra generated by a single material element is $\mathbb R[t]/(t^2+\lambda)$.

*Proof.* $\breve Q^2=-x_+^2\Pi_{++}-x_-^2\Pi_{--}$; the real equations $-x_\pm^2=\pm x_\pm$ reduce to $x_\pm=0$.

## The Adjoint Action

**Theorem (the adjoint of the Lie algebra).** $\operatorname{ad}_{\breve Q}=0$; the adjoint action of $A^{-}$ on itself is trivial; the orbits are the points.

*Proof.* The bracket is zero.

**Theorem (the torus action).** For $\breve A$ unitary ($|\breve A_\pm|=1$): $\breve A\breve Q\breve A^{*}=ix_+\Pi_{++}+ix_-\Pi_{--}$: the unitary congruence fixes the material plane pointwise.

*Proof.* $|\breve A_\pm|^{2}=1$.

**Theorem (the congruence orbits).** For $\breve A$ invertible: $x_\pm\mapsto|\breve A_\pm|^{2}x_\pm$: the orbits are the pairs of the coordinate moduli; the sign of each coordinate is preserved; the null rays are the fixed rays.

*Proof.* The coordinatewise product.

**Theorem (the exponential).** $\exp\breve Q=(\cos x_++i\sin x_+)\Pi_{++}+(\cos x_-+i\sin x_-)\Pi_{--}$; $\exp$ is a group homomorphism $A^{-}\to U(1)^{2}$ with kernel $2\pi(\mathbb Z\Pi_{++}+\mathbb Z\Pi_{--})$.

*Proof.* The exponential of the split algebra; the Euler formula in each coordinate.

## Summary

| object | reduced |
|---|---|
| element | $ix_+\Pi_{++}+ix_-\Pi_{--}$; $\dim2$ |
| bar / star / ts | $-(x_+,x_-)$ / $(x_-,x_+)$ / $(-x_-,-x_+)$ |
| bracket | $0$; abelian; Killing $0$ |
| products | $A^{-}A^{-}\subset A^{+}$, $A^{+}A^{-}\subset A^{-}$ |
| adjoint action | trivial |
| congruence | $x_\pm\mapsto|A_\pm|^{2}x_\pm$ |
| exponential | $A^{-}\to U(1)^{2}$, kernel $2\pi\mathbb Z^{2}$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $A^{-}$ | the material plane | *Material Theory on Reduced Biquaternions: The Material Sector, Forms and Strata* |
| $\breve Q$ | the element $ix_+\Pi_{++}+ix_-\Pi_{--}$ | this article |

## Further Reading

- [Material Theory on Reduced Biquaternions: The Material Sector, Forms and Strata](material-theory-on-reduced-biquaternions-the-material-sector-forms-and-strata.html), for the lead.
- [The Forms, the Polarizations and the Norms in the Material Sector](the-forms-the-polarizations-and-the-norms-in-the-material-sector.html), for the forms.
- [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html), for the general theory.
