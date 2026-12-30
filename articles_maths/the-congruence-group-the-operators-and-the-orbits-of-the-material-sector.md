# __The Congruence Group, the Operators and the Orbits of the Material Sector__

## Introduction

This article studies the congruence $Q\mapsto AQA^{*}$ acting on the material plane $A^{-}$ of the reduced biquaternion algebra: the group, the induced operators and the orbits.

**The results.**
1. **The congruence.** For $A$ in the invertible group $G=A^{\times}=(\mathbb C^{\times})^{2}$: $A\breve Q A^{*}$ acts on $\breve Q=ix_+\Pi_{++}+ix_-\Pi_{--}$ by $x_\pm\mapsto|A_\pm|^{2}x_\pm$ (the star swaps the idempotents and conjugates the coefficients).
2. **The group.** $G=(\mathbb C^{\times})^{2}$; the normal subgroup acting trivially on $A^{-}$: the torus $U(1)^{2}$; the effective quotient $G/U(1)^{2}\cong(\mathbb R_{>0})^{2}$.
3. **The orbit of a point.** For $x_+,x_-\ne0$: the orbit is the open quadrant $\{(\mathrm{sgn}(x_+)\,u,\ \mathrm{sgn}(x_-)\,v):u,v>0\}$ (the sign of each coordinate is invariant); for the axes: the two open rays; for the origin: the point.
4. **The sign patterns.** Four open quadrants, four open rays, the origin: the orbits are the sign patterns of the coordinates (the $\mathbb Z_2^{2}$ strata).
5. **The saturation.** The saturation of a point: the whole open quadrant; the orbit is the set of the points with the same coordinate signs.
6. **The operators.** The congruence operator $\mathcal C_A:\breve Q\mapsto A\breve Q A^{*}$, linear on $A^{-}$: the matrix $\operatorname{diag}(|A_+|^{2},|A_-|^{2})$ in the basis $(i\Pi_{++},i\Pi_{--})$; the determinant $|A_+A_-|^{2}>0$; the operators form the group $(\mathbb R_{>0})^{2}$ (the positive diagonal matrices).
7. **The operator norms.** $\mathcal C_A$ stretches the coordinates by $|A_\pm|^{2}$: the operator norm $\max_\pm|A_\pm|^{2}$; the uniformizers (the scalings by $c$ symmetric) form $\mathbb R_{>0}$.
8. **The invariants.** The invariant is the unordered sign pattern $(\mathrm{sgn}\,x_+,\mathrm{sgn}\,x_-)$ up to the swap, and the vanishing/non-vanishing of the coordinates; the ratio $x_+/x_-$ is not invariant: it is scaled by $|A_+/A_-|^{2}$.
9. **The orbits and the strata.** The orbits of the congruence refine the four strata: within S2 the four quadrants; within S4 the four rays; within S1 the two half-diagonals; S3 the point.
10. **The interpretation.** The congruence group acts on the material plane by the coordinatewise positive scalings; the orbits are the sign patterns; the operators are the positive diagonal matrices; the quotient of the plane is the space of sign patterns.

**The warning.** The congruence does not change the signs of the material coordinates and does not mix them: the group is the torus of the coordinatewise scalings; the orbits are not the level sets of $N$ (the congruence is not the isometry of $N$).

**The boundaries.** The strata: *The Four Strata of N-Regularity and Radiality in the Material Sector*; the element: *The Element, the Conjugations, the Lie Algebra and the Adjoint Action in the Material Sector*; the general theory: *The Congruence Group, the Operators and the Orbits of the Material Sector*.

**Notation.** $G=A^{\times}$; $A_\pm$ the idempotent coordinates of $A$; $\mathcal C_A$ the congruence operator; the sign patterns.

## The Group and the Action

**Theorem (the action).** $A\breve Q A^{*}=i|A_+|^{2}x_+\Pi_{++}+i|A_-|^{2}x_-\Pi_{--}$; the group $G=(\mathbb C^{\times})^{2}$ acts through the effective quotient $(\mathbb R_{>0})^{2}$.

*Proof.* The coordinatewise multiplication in the idempotent basis; the star's conjugation and swap.

**Theorem (the kernel).** $U(1)^{2}$ acts trivially on $A^{-}$; the kernel of the action is $U(1)^{2}$; the effective group is $(\mathbb R_{>0})^{2}$.

*Proof.* $|A_\pm|^{2}=1$ for the unitary.

## The Orbits and the Invariants

**Theorem (the orbits).** The orbit of a point with the sign pattern $(\mathrm{sgn}\,x_+,\mathrm{sgn}\,x_-)$ is the open quadrant (or the ray, or the point) of that pattern.

*Proof.* The positive scalings act transitively on the open quadrant.

**Theorem (the invariants).** The invariants of the congruence are the sign of each coordinate and the vanishing of each coordinate: the quotient $A^{-}/G$ is the set of the nine sign patterns $\{-,0,+\}^{2}$.

*Proof.* The orbit classification.

**Theorem (the refinement of the strata).** The orbits refine S1 (two half-diagonals), S2 (four quadrants), S4 (four rays), S3 (one point); the number of the orbits is $9$.

*Proof.* The table of the sign patterns.

## The Operators

**Theorem (the operator group).** $\mathcal C_A$ is represented by $\operatorname{diag}(|A_+|^{2},|A_-|^{2})$; the operator group is $(\mathbb R_{>0})^{2}$; the determinant is $|A_+A_-|^{2}>0$; the norm is $\max_\pm|A_\pm|^{2}$.

*Proof.* The coordinatewise scaling; the matrix.

**Theorem (the uniformizer).** The symmetric scalings $\mathcal C_A$ with $|A_+|=|A_-|$ form $\mathbb R_{>0}$ and act by the homotheties of the plane; the quotients by the homotheties yield the projective ratio $x_+/x_-$.

*Proof.* The diagonal with the equal entries; the projective coordinate.

## Summary

| object | reduced |
|---|---|
| group | $G=(\mathbb C^{\times})^{2}$; kernel $U(1)^{2}$; effective $(\mathbb R_{>0})^{2}$ |
| action | $x_\pm\mapsto|A_\pm|^{2}x_\pm$ |
| orbits | sign patterns: four quadrants, four rays, the origin |
| quotient | nine sign patterns $\in\{-,0,+\}^{2}$ |
| operators | positive diagonal matrices; $\det=|A_+A_-|^{2}$ |
| uniformizer | homotheties $\mathbb R_{>0}$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\mathcal C_A$ | the congruence operator | this article |
| $A_\pm$ | the idempotent coordinates of $A$ | this article |

## Further Reading

- [The Four Strata of N-Regularity and Radiality in the Material Sector](the-four-strata-of-n-regularity-and-radiality-in-the-material-sector.html), for the strata.
- [The Element, the Conjugations, the Lie Algebra and the Adjoint Action in the Material Sector](the-element-the-conjugations-the-lie-algebra-and-the-adjoint-action-in-the-material-sector.html), for the element.
- [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html), for the general theory.
