# __The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone__

## Introduction

The common object of the Informational-Material Theory on the reduced biquaternions is the algebra $A=\mathbb B_{\mathrm{red}}$ equipped with its space, its involution, its four forms, its trace and its cone. This article fixes these structures and compares the cone with the coordinatewise order.

**The results.**
1. **The space.** $A=\mathbb R\{1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}\}=\mathbb C\oplus\mathbb C$: real dimension $4$, complex dimension $2$; the Euclidean norm is $\|\breve Q\|^{2}=\tfrac12(|Q_+|^{2}+|Q_-|^{2})=\langle\breve Q\rangle_{\mathrm{ts}*}$.
2. **The involution.** The bar $\bar{\breve Q}=\overline{Q_+}\Pi_{\mathrm{id},++}+\overline{Q_-}\Pi_{\mathrm{id},--}$: it fixes the idempotents, conjugates the two complex coordinates, is $\mathbb C$-antilinear, of square one, an algebra automorphism; the fixed space is $A^{+}=\mathbb R\oplus\mathbb R$, the anti-fixed space $A^{-}=i(\mathbb R\oplus\mathbb R)$.
3. **The star.** The star $\breve Q^{*}=\bar Q_-\Pi_{\mathrm{id},++}+\bar Q_+\Pi_{\mathrm{id},--}$: it swaps the two idempotents and conjugates the coefficients; it is the involution of the sesquilinear form $\langle\cdot,\cdot\rangle_{*}$; $\mathrm{star}=\mathrm{bar}\circ\mathrm{ts}$; the two involutions commute.
4. **The four forms.** $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$, $\langle\cdot,\cdot\rangle_{*}$, $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$; in the coordinates $\langle\breve Q\rangle=Q_t^{2}-Q_r^{2}$, $\langle\breve Q\rangle_{\mathrm{ts}}=Q_t^{2}+Q_r^{2}$, $\langle\breve Q\rangle_{*}=|Q_t|^{2}-|Q_r|^{2}$, $\langle\breve Q\rangle_{\mathrm{ts}*}=|Q_t|^{2}+|Q_r|^{2}=\tfrac12(|Q_+|^{2}+|Q_-|^{2})$; the inertias over $\mathbb R$ are $(2,2)$, $(2,2)$, $(2,2)$, $(4,0)$.
5. **The trace.** $\tau(\breve Q)=q_++q_-=2\,\mathrm{Sc}(\breve Q)=2\operatorname{Re}Q_t$; $\tau(\Pi_{\mathrm{id},\pm\pm})=1$; $\tau(\bar{\breve Q}\breve Q)=|Q_+|^{2}+|Q_-|^{2}$.
6. **The cone.** $C_+=\{\breve Q:q_+\ge0,\ q_-\ge0\}=\{\bar a a\}$; pointed, closed, convex, with $1$ interior; the state set $\Delta=\{\rho\in C_+:\tau(\rho)=1\}$ is the segment.
7. **The cone against the coordinatewise order.** In the idempotent coordinates the cone **is** the coordinatewise non-negative orthant (the case $A=\mathbb C\oplus\mathbb C$ is classical); in the real basis $\{1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$ the coordinatewise orthant is strictly smaller, and $C_+=\{q_t\ge|q'_r|\}$ with $q_t,q'_r$ the real parts of the $1$- and $i\vec u_{\mathrm r}$-coefficients: the light cone of the plane $\mathbb R\{1,i\vec u_{\mathrm r}\}$.
8. **The isomorphism.** $A\cong\mathbb C\oplus\mathbb C$; $A^{+}\cong\mathbb R^{2}$; the cone maps to the orthant; the state set to the segment; the trace to the sum of the coordinates.
9. **The duality.** Under the trace pairing $\tau(\breve Q\breve R)$ the cone is self-dual; the dual of the state set is the set of effects.

**The warning.** The involution of the informational side is the **bar**; the star of the corpus swaps the idempotents and does **not** preserve the cone: $\tau(\breve Q\breve Q^{*})=2\operatorname{Re}(Q_+\overline{Q_-})$ has either sign. The four forms are listed for completeness; the informational cone is the cone of the bar.

**The boundaries.** The algebra and planes: *Reduced Biquaternion Space*, *Introduction to the Remarkable Subspaces*; the forms: *The Forms of the Algebra of the Reduced Biquaternions*; the lead: *Informational-Material Theory on Reduced Biquaternions: The Common Setting*; the sectors: *The Two Sectors and the Exchange on the Reduced Biquaternion Algebra*.

**Notation.** $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$, $Q_\pm=q_\pm+ip_\pm$, $Q_t=q_t+ip'_t$, $Q_r=q_r+iq'_r$; $\tau=q_++q_-$; $C_+=\{q_\pm\ge0\}$; $\langle\breve Q,\breve R\rangle_{\tau}=\tau(\breve Q\breve R)$.

## The Space

**Theorem (the space and the norm).** $A=\mathbb R^{4}$ with the Euclidean norm $\|\breve Q\|^{2}=\langle\breve Q\rangle_{\mathrm{ts}*}=\tfrac12(|Q_+|^{2}+|Q_-|^{2})=\tfrac12\tau(\bar{\breve Q}\breve Q)$; $\|\breve Q\breve R\|\le\|\breve Q\|\,\|\breve R\|$.

*Proof.* $\langle\breve Q\rangle_{\mathrm{ts}*}=|Q_t|^{2}+|Q_r|^{2}$, positive definite; $\bar{\breve Q}\breve Q$ has the coordinates $|Q_\pm|^{2}$, whose sum is $2\|\breve Q\|^{2}$; the multiplicative inequality is the coordinatewise Cauchy–Schwarz inequality.

## The Involution and the Star

**Theorem (the bar).** The bar is a $\mathbb C$-antilinear involution and an algebra automorphism; its fixed space is $A^{+}=\{\breve Q:Q_\pm\in\mathbb R\}=\mathbb R\{1,i\vec u_{\mathrm r}\}$; its anti-fixed space is $A^{-}=iA^{+}$.

*Proof.* Coordinatewise conjugation in $\mathbb C^{2}$; the fixed space has real coordinates and the anti-fixed has purely imaginary coordinates.

**Theorem (the star).** The star, $\breve Q^{*}=\bar Q_-\Pi_{\mathrm{id},++}+\bar Q_+\Pi_{\mathrm{id},--}$, is a $\mathbb C$-antilinear involution and an algebra automorphism which **swaps** the two idempotents; $\breve Q\breve Q^{*}$ has the coordinates $Q_+\overline{Q_-}$ and $Q_-\overline{Q_+}$, and $\tau(\breve Q\breve Q^{*})=2\operatorname{Re}(Q_+\overline{Q_-})$ can have either sign; $\breve Q\breve Q^{*}$ is positive iff $Q_+=\lambda Q_-$ with $\lambda\in\mathbb R$.

*Proof.* From the coordinates of the star (*The Forms of the Algebra of the Reduced Biquaternions*); the product has the coordinates $Q_+\overline{Q_-}$ and $Q_-\overline{Q_+}$; the sum of the real parts is $2\operatorname{Re}(Q_+\overline{Q_-})$, positive iff $Q_+$ and $Q_-$ are positive real multiples.

**Corollary (the involution group).** $\mathrm{bar}\circ\mathrm{star}=\mathrm{star}\circ\mathrm{bar}=\mathrm{ts}$; the involution group is the Klein four group; the bar fixes the idempotents and the star swaps them.

*Proof.* The actions on the coordinates and on the idempotents.

## The Four Forms

**Theorem (the four forms in the coordinates).**
$$
\langle\breve Q\rangle=Q_t^{2}-Q_r^{2},\qquad \langle\breve Q\rangle_{\mathrm{ts}}=Q_t^{2}+Q_r^{2},\qquad \langle\breve Q\rangle_{*}=|Q_t|^{2}-|Q_r|^{2},\qquad \langle\breve Q\rangle_{\mathrm{ts}*}=|Q_t|^{2}+|Q_r|^{2}.
$$
The Hermitian form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ is $\tfrac12(Q_{1+}\bar Q_{2+}+Q_{1-}\bar Q_{2-})$; over $\mathbb R$ the inertias are $(2,2)$, $(2,2)$, $(2,2)$, $(4,0)$; the only definite form is $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$.

*Proof.* The formulas of *The Forms of the Algebra of the Reduced Biquaternions*; $Q_t\mp iQ_r=Q_\pm$ gives $\tfrac12(Q_{1+}\bar Q_{2+}+Q_{1-}\bar Q_{2-})=Q_{1t}\bar Q_{2t}+Q_{1r}\bar Q_{2r}$.

**Theorem (the trace pairing).** $\tau(\breve Q\breve R)=q_+r_++q_-r_-+p_+s_++p_-s_-$ (with $R_\pm=r_\pm+is_\pm$) is a symmetric bilinear form of signature $(2,2)$; it is not positive.

*Proof.* The coordinates multiply coordinatewise and $\tau$ sums the real parts.

## The Trace and the Cone

**Theorem (the trace).** $\tau(\breve Q)=q_++q_-=2q_t$ is positive linear, $\tau(1)=2$, $\tau(\bar{\breve Q}\breve Q)=|Q_+|^{2}+|Q_-|^{2}$.

*Proof.* $Q_t=\tfrac12(Q_++Q_-)$ gives $2\operatorname{Re}Q_t=q_++q_-$.

**Theorem (the cone).** $C_+=\{\breve Q:q_\pm\ge0\}=\{\bar a a\}$; it is pointed, closed, convex, with $\operatorname{int}C_+=\{q_\pm>0\}$ and $1$ interior; $C_+=\mathbb R_{\ge0}\Pi_{\mathrm{id},++}\oplus\mathbb R_{\ge0}\Pi_{\mathrm{id},--}$.

*Proof.* $\bar a a=|a_+|^{2}\Pi_{\mathrm{id},++}+|a_-|^{2}\Pi_{\mathrm{id},--}$; conversely the square roots; the generation by the two idempotent rays.

**Theorem (the cone against the coordinatewise order).** In the idempotent coordinates the cone **is** the coordinatewise non-negative orthant; in the real basis $\{1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$ the coordinatewise orthant is the strictly smaller cone $\{q_t,p'_t,q_r,q'_r\ge0\}$, while $C_+=\{q_t\ge|q'_r|\}=\{q_t+q'_r\ge0,\ q_t-q'_r\ge0\}$: the light cone of the bar-fixed plane $\mathbb R\{1,i\vec u_{\mathrm r}\}$.

*Proof.* $Q_+=\tfrac12(1-i\vec u_{\mathrm r})$ substitution: $Q_\pm=q_t\pm q'_r+i(p'_t\mp q_r)$; hence $q_\pm=q_t\pm q'_r$ and $q_\pm\ge0$ is $q_t\ge|q'_r|$.

**Corollary (the dual cone).** Under the trace pairing the dual cone of $C_+$ is $C_+$: $C_+^{*}=\{\breve R:\tau(\breve Q\breve R)\ge0\ \forall\,\breve Q\in C_+\}=C_+$.

*Proof.* $\tau(\breve Q\breve R)=q_+r_++q_-r_-$ on the real coordinates; the dual of an orthant is itself.

## The State Set and the Effects

**Theorem (the state set).** $\Delta=\{\rho\in C_+:\tau(\rho)=1\}$ is the segment with endpoints $\Pi_{\mathrm{id},++}$, $\Pi_{\mathrm{id},--}$; its affine hull is the line $\tau=1$ in $A^{+}$; the relative interior corresponds to $p_\pm>0$.

*Proof.* The slice of the orthant at sum one; the affine hull is the intersection of the hyperplane $\tau=1$ with $A^{+}$.

**Theorem (the effects).** An **effect** is $e\in C_+$ with $1-e\in C_+$: in coordinates $0\le e_\pm\le1$; the Born weight of the state $\rho$ is $\tau(\rho e)$; a two-outcome measurement is a pair $(e_1,e_2)$ of effects with $e_1+e_2=1$.

*Proof.* The inequalities are coordinatewise; $e_1+e_2=1$ makes the weights sum to $\tau(\rho)=1$.

## Summary

| structure | reduced | biquaternion |
|---|---|---|
| space | $\mathbb R^{4}$, $\|\breve Q\|^{2}=\tfrac12(|Q_+|^{2}+|Q_-|^{2})$ | $\mathbb R^{8}$ |
| informational involution | bar; fixed plane $\mathbb R\oplus\mathbb R$ | quaternion conjugation |
| forms | four; the definite one $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ | four forms |
| trace | $\tau=q_++q_-=2\,\mathrm{Sc}$ | $\tau=2\,\mathrm{Sc}$ |
| cone | orthant in $(q_+,q_-)$ = light cone $\{q_t\ge|q'_r|\}$ | positive cone, strictly larger than the orthant |
| states | segment | convex set of pairs of density matrices |
| dual cone | $C_+$ | the cone itself |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\tau$ | the trace $q_++q_-$ | this article |
| $C_+$ | the positive cone | this article |
| $\bar{\breve Q}$, $\breve Q^{*}$ | the bar, the star | *The Forms of the Algebra of the Reduced Biquaternions* |
| $\langle\cdot,\cdot\rangle_{\tau}$ | the trace pairing | this article |

## Further Reading

- [Reduced Biquaternion Space](reduced-biquaternion-space.html), for the algebra.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the four forms, the bar and the star.
- [Introduction to the Remarkable Subspaces](introduction-to-the-remarkable-subspaces.html), for the planes and the light cone.
- [Informational-Material Theory on Reduced Biquaternions: The Common Setting](informational-material-theory-on-reduced-biquaternions.html), for the lead of the series.
